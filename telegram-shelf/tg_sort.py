#!/usr/bin/env python3
"""
Telegram သင်တန်း Channel/Group အလိုလို ခွဲပေးတဲ့ script

1. Telegram account ကို QR code နဲ့ login ဝင်မယ်
2. links.txt ထဲက link တွေ (ဒါမှမဟုတ် --all နဲ့ join ထားသမျှ) ကို ဖတ်မယ်
3. နာမည်၊ description၊ နောက်ဆုံး post တွေကိုကြည့်ပြီး category ခွဲမယ်
4. tgshelf.json ထုတ်ပေးမယ် -> web page ရဲ့ "Backup" မှာ ပြန်ထည့်ရုံပဲ

သုံးနည်း:
    python tg_sort.py                 # links.txt ထဲက link တွေ
    python tg_sort.py --all           # join ထားတဲ့ group/channel အားလုံး
    python tg_sort.py --links my.txt  # တခြား ဖိုင်
"""
import argparse
import asyncio
import getpass
import json
import os
import re
import sys
import time

try:
    from telethon import TelegramClient, functions, types, errors
except ImportError:
    sys.exit("telethon မရှိသေးဘူး:  pip install -r requirements.txt")

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(HERE, "config.json")
SESSION = os.path.join(HERE, "tg_session")  # tg_session.session ဖိုင် — ဘယ်သူ့ကိုမှ မပေးပါနဲ့
OTHER = "အခြား"

# စကားလုံး တစ်ခုတွေ့ရင် အမှတ် ၁ မှတ်။ နာမည်ထဲမှာတွေ့ရင် ၃ မှတ်။
CATS = [
    {"n": "ဖုန်းပြင်", "k": "ဖုန်း,phone,repair,ပြင်,iphone,android,board,flash,software,unlock,frp,mobile,samsung,oppo,vivo,redmi,xiaomi,huawei,emmc,ufs,schematic,multimeter,ic,လိုင်း,ဆော်ဒါ,solder,jtag,imei,icloud,gsm"},
    {"n": "English", "k": "english,အင်္ဂလိပ်,ielts,speaking,grammar,vocab,toefl,pte,spoken"},
    {"n": "Computer / IT", "k": "computer,ကွန်ပျူတာ,laptop,network,coding,programming,python,javascript,web,excel,office,windows,linux,ccna,it course"},
    {"n": "Design", "k": "design,photoshop,illustrator,canva,graphic,premiere,capcut,video edit,ဒီဇိုင်း,figma"},
    {"n": "စီးပွားရေး", "k": "business,marketing,online shop,ရောင်း,စီးပွား,sale,facebook ads,tiktok shop,digital marketing"},
    {"n": OTHER, "k": ""},
]

LINK_RE = re.compile(r"(?:https?://)?(?:t\.me|telegram\.me)/(\+|joinchat/)?([A-Za-z0-9_\-]+)", re.I)


def load_config():
    if os.path.exists(CONFIG):
        with open(CONFIG, encoding="utf-8") as f:
            return json.load(f)
    print("\nTelegram API key တစ်ခါပဲ ထည့်ရမယ် (https://my.telegram.org -> API development tools)")
    api_id = input("api_id: ").strip()
    api_hash = input("api_hash: ").strip()
    cfg = {"api_id": int(api_id), "api_hash": api_hash}
    with open(CONFIG, "w", encoding="utf-8") as f:
        json.dump(cfg, f)
    return cfg


def show_qr(url):
    png = os.path.join(HERE, "login_qr.png")
    try:
        import qrcode
        qr = qrcode.QRCode(border=1)
        qr.add_data(url)
        qr.make()
        qr.print_ascii(invert=True)
        qrcode.make(url).save(png)
        print(f"(Terminal မှာ မမြင်ရရင် {png} ကိုဖွင့်ပြီး scan ဖတ်ပါ)")
    except Exception:
        print("QR link:", url)


async def qr_login(client):
    await client.connect()
    if await client.is_user_authorized():
        return
    print("\nဖုန်းက Telegram -> Settings -> Devices -> Link Desktop Device နဲ့ ဒီ QR ကို scan ဖတ်ပါ\n")
    while True:
        qr = await client.qr_login()
        show_qr(qr.url)
        try:
            await qr.wait(timeout=60)
            break
        except asyncio.TimeoutError:
            print("\nQR သက်တမ်းကုန်သွားလို့ အသစ်ထုတ်ပေးမယ်...\n")
        except errors.SessionPasswordNeededError:
            pw = getpass.getpass("Two-step verification password: ")
            await client.sign_in(password=pw)
            break
    try:
        os.remove(os.path.join(HERE, "login_qr.png"))
    except OSError:
        pass
    me = await client.get_me()
    print(f"\nLogin ဝင်ပြီးပြီ: {me.first_name or ''}\n")


def categorize(cats, title, about, posts):
    title_l, rest = (title or "").lower(), ((about or "") + " " + " ".join(posts)).lower()
    best, score = OTHER, 0
    for c in cats:
        s = 0
        for k in [x.strip().lower() for x in (c.get("k") or "").split(",") if x.strip()]:
            if len(k) <= 3 and k.isascii():  # "ic", "it" လို တိုတဲ့ စကားလုံး — သီးသန့် word ဖြစ်မှ
                pat = re.compile(r"\b" + re.escape(k) + r"\b")
                s += 3 * len(pat.findall(title_l)) + min(len(pat.findall(rest)), 5)
            else:
                s += 3 * title_l.count(k) + min(rest.count(k), 5)
        if s > score:
            best, score = c["n"], s
    return best


async def recent_posts(client, entity, n):
    out = []
    try:
        async for m in client.iter_messages(entity, limit=n):
            if m.message:
                out.append(m.message[:300])
    except Exception:
        pass
    return out


async def describe(client, entity, link, cats, n_posts):
    about = ""
    if isinstance(entity, types.Channel):
        try:
            full = await client(functions.channels.GetFullChannelRequest(entity))
            about = full.full_chat.about or ""
        except Exception:
            pass
        kind = "channel" if entity.broadcast else "group"
    elif isinstance(entity, types.Chat):
        kind = "group"
    else:
        return None  # လူ/bot ဆိုရင် ကျော်
    if not link:
        link = f"https://t.me/{entity.username}" if getattr(entity, "username", None) else ""
    posts = await recent_posts(client, entity, n_posts)
    title = entity.title or link
    return {"n": title, "l": link, "t": kind, "c": categorize(cats, title, about, posts),
            "o": about.replace("\n", " ")[:140]}


async def from_link(client, raw, cats, n_posts):
    m = LINK_RE.search(raw)
    if not m:
        if raw.startswith("@"):
            m = LINK_RE.search("t.me/" + raw[1:])
        if not m:
            return None, "link မဟုတ်ဘူး"
    private, key = bool(m.group(1)), m.group(2)
    link = f"https://t.me/{'+' if private else ''}{key}"
    if private:
        inv = await client(functions.messages.CheckChatInviteRequest(hash=key))
        if isinstance(inv, (types.ChatInviteAlready, types.ChatInvitePeek)):
            return await describe(client, inv.chat, link, cats, n_posts), None
        # join မထားရသေးတဲ့ private link — invite preview ကပဲ ဖတ်လို့ရတယ်
        about = getattr(inv, "about", "") or ""
        kind = "channel" if inv.broadcast else "group"
        return {"n": inv.title, "l": link, "t": kind, "c": categorize(cats, inv.title, about, []),
                "o": ("(join မရသေး) " + about.replace("\n", " "))[:140]}, None
    entity = await client.get_entity(key)
    return await describe(client, entity, link, cats, n_posts), None


async def call(fn, *a):
    """FloodWait ဖြစ်ရင် စောင့်ပြီး ပြန်ကြိုးစားမယ်"""
    for _ in range(3):
        try:
            return await fn(*a)
        except errors.FloodWaitError as e:
            print(f"   Telegram က ခဏစောင့်ခိုင်းတယ် ({e.seconds}s)...")
            await asyncio.sleep(e.seconds + 1)
    return None, "FloodWait"


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--links", default=os.path.join(HERE, "links.txt"))
    ap.add_argument("--all", action="store_true", help="join ထားတဲ့ group/channel အားလုံး")
    ap.add_argument("--out", default=os.path.join(HERE, "tgshelf.json"))
    ap.add_argument("--posts", type=int, default=20, help="category ခွဲဖို့ ဖတ်မယ့် နောက်ဆုံး post အရေအတွက်")
    args = ap.parse_args()

    cats = CATS
    cats_file = os.path.join(HERE, "categories.json")
    if os.path.exists(cats_file):
        with open(cats_file, encoding="utf-8") as f:
            cats = json.load(f)
        if not any(c["n"] == OTHER for c in cats):
            cats.append({"n": OTHER, "k": ""})

    cfg = load_config()
    client = TelegramClient(SESSION, cfg["api_id"], cfg["api_hash"], device_model="Course Shelf", system_version="script")
    await qr_login(client)

    items, failed, seen = [], [], set()
    if args.all:
        print("Join ထားတဲ့ group/channel တွေ ဖတ်နေတယ်...")
        async for d in client.iter_dialogs():
            if not (d.is_group or d.is_channel):
                continue
            it = await call(describe, client, d.entity, "", cats, args.posts)
            if isinstance(it, tuple):
                it = None
            if it:
                if not it["l"]:
                    it["l"] = f"https://t.me/c/{d.entity.id}"  # private — သင့် account နဲ့ပဲ ပွင့်မယ်
                items.append(it)
                print(f" ✓ [{it['c']}] {it['n']}")
    else:
        if not os.path.exists(args.links):
            sys.exit(f"{args.links} မရှိဘူး — link တွေကို တစ်ကြောင်းတစ်ခု ထည့်ပြီး ဖိုင်လုပ်ပါ")
        with open(args.links, encoding="utf-8") as f:
            lines = [l.strip() for l in f if l.strip() and not l.strip().startswith("#")]
        print(f"Link {len(lines)} ခု စစ်နေတယ်...")
        for i, raw in enumerate(lines, 1):
            try:
                it, err = await call(from_link, client, raw, cats, args.posts)
            except Exception as e:
                it, err = None, type(e).__name__
            if it:
                if it["l"].lower() in seen:
                    continue
                seen.add(it["l"].lower())
                items.append(it)
                print(f" {i:>3}. ✓ [{it['c']}] {it['n']}")
            else:
                failed.append((raw, err))
                print(f" {i:>3}. ✗ {raw} — {err}")
            await asyncio.sleep(1.2)  # Telegram limit မထိအောင်

    now = int(time.time() * 1000)
    out = {"cats": cats, "items": [dict(id=f"tg{now}{i}", a=now - i, p=0, **it) for i, it in enumerate(items)]}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)

    counts = {}
    for it in items:
        counts[it["c"]] = counts.get(it["c"], 0) + 1
    print("\n==== ပြီးပြီ ====")
    for c in cats:
        if counts.get(c["n"]):
            print(f"  {c['n']}: {counts[c['n']]}")
    if failed:
        print(f"  မရတာ: {len(failed)} ခု (link ပျက် / ဖျက်ထား / private ဖြစ်နိုင်)")
    print(f"\n{args.out} ကိုဖွင့်ပြီး စာသားအားလုံး copy ကူး -> web page မှာ Backup -> paste -> 'ပြန်ထည့်မယ်'")
    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
