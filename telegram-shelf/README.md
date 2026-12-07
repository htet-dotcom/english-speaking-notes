# သင်တန်း Channel စာကြည့်တိုက်

Telegram က သင်တန်း group / channel တွေကို category ခွဲပြီး စုထားဖို့။

- **GitHub Pages (အကြံပြု)** — https://htet-dotcom.github.io/english-speaking-notes/telegram-shelf/
  Browser ထဲမှာပဲ QR နဲ့ Telegram login ဝင်ပြီး အလိုလို ခွဲပေးတယ်။ ဘာမှ install မလုပ်ရဘူး။
- **Claude artifact** — https://claude.ai/artifact/NYSGViDaFrtTJjGrGAyvrE (Telegram login မပါ၊ စာရင်းကြည့်/ပြင်ဖို့ပဲ)
- **Python script** — `tg_sort.py` : ကွန်ပျူတာကနေ run ချင်ရင်

## GitHub Pages မှာ သုံးနည်း

1. https://my.telegram.org → **API development tools** → App တစ်ခုလုပ်ပြီး `api_id`, `api_hash` ယူပါ (တစ်ခါပဲ)
2. Page ကိုဖွင့် → **Telegram နဲ့ ချိတ်ပြီး ခွဲမယ်** → api_id / api_hash ထည့်
3. QR ပေါ်လာရင် ဖုန်းက Telegram → **Settings → Devices → Link Desktop Device** နဲ့ scan
4. Link တွေ paste လုပ်ပြီး **ဒီ link တွေ ခွဲမယ်** (ဒါမှမဟုတ် **Join ထားသမျှ အကုန်ယူမယ်**)

Data နဲ့ login က ဖွင့်ထားတဲ့ browser ထဲမှာပဲ သိမ်းထားတယ်။ ဖုန်းနဲ့ ကွန်ပျူတာကြား ရွှေ့ချင်ရင် **Backup** သုံးပါ။
မြန်မာမှာ Telegram ပိတ်ထားရင် VPN ဖွင့်ထားမှ ချိတ်လို့ရမယ်။

`gramjs.js` က [GramJS](https://github.com/gram-js/gramjs) (MIT) `telegram@2.26.22` + `qrcode-generator` ကို browser အတွက် bundle လုပ်ထားတာပါ။

## သင်ခန်းစာများ page (`lessons.html`)

Channel ထဲက post တွေ (ဗီဒီယို၊ PDF၊ ဖိုင်၊ စာရှည်) ကို ဆွဲပြီး **အကြောင်းအရာတူရာ** စုပေးတယ် —
အားသွင်း၊ ပါဝါ/မတက်၊ Display၊ ဘက်ထရီ၊ လိုင်း၊ Software/Flash၊ FRP/iCloud၊ အသံ၊ Camera၊ Board/IC၊ ရေဝင်၊ Tools။
ဖုန်းအမျိုးအစား (iPhone, Samsung, Oppo…) နဲ့လည်း စစ်လို့ရတယ်။

1. Channel စာရင်း page မှာ QR login အရင်ဝင်ပါ
2. **သင်ခန်းစာများ →** → **Channel ရွေးပြီး သင်ခန်းစာ ဆွဲမယ်** → channel တွေ အမှန်ခြစ် → **ဆွဲမယ်**
3. နောက်ပိုင်း **အသစ်တွေပဲ ထပ်ဆွဲမယ်** နဲ့ post အသစ်တွေပဲ ထပ်ယူ
4. မှားခွဲထားရင် သင်ခန်းစာဘေးက dropdown နဲ့ ရွှေ့ပါ။ **အကြောင်းအရာ ပြင်ရန်** မှာ စကားလုံး/အကြောင်းအရာ အသစ် ထည့်လို့ရတယ်

"Good morning" လို စာတိုတွေ၊ sticker တွေ ကျော်တယ်။ Album တွေ တစ်ခုထဲ ပေါင်းတယ်။ Channel အများကြီးမှာ ထပ်တင်ထားတဲ့ ဖိုင်ကို တစ်ခါပဲ ပြတယ်။
သင်ခန်းစာတွေကို browser ရဲ့ IndexedDB ထဲ သိမ်းတယ် (ဖိုင်ကိုယ်တိုင် download မလုပ်ဘူး၊ "Telegram မှာ ကြည့်မယ်" နဲ့ မူရင်း post ကို ဖွင့်တယ်)။

## Script သုံးနည်း (ကွန်ပျူတာမှာ တစ်ခါပဲ setup)

1. Python 3 ထည့်ထားပါ (https://www.python.org)
2. ဒီ folder ထဲမှာ:
   ```
   pip install -r requirements.txt
   ```
3. API key ယူပါ — https://my.telegram.org မှာ ဖုန်းနံပါတ်နဲ့ ဝင်ပြီး
   **API development tools** → App တစ်ခုလုပ် (နာမည် ကြိုက်တာ) → `api_id` နဲ့ `api_hash` ကို မှတ်ထားပါ
4. `links.txt` ထဲမှာ link တွေကို တစ်ကြောင်းကို တစ်ခု ထည့်ပါ
5. Run ပါ:
   ```
   python tg_sort.py
   ```
   - ပထမဆုံးအကြိမ်မှာ `api_id`, `api_hash` မေးမယ်
   - QR code ပေါ်လာမယ် → ဖုန်းက Telegram → **Settings → Devices → Link Desktop Device** နဲ့ scan ဖတ်ပါ
   - Two-step password ထားရင် password မေးမယ်
6. ပြီးရင် `tgshelf.json` ထွက်လာမယ်။ Web page → **Backup** → ဖိုင်ရွေး (ဒါမှမဟုတ် paste) → **ပြန်ထည့်မယ်**

Link မပေးဘဲ join ထားသမျှ အကုန်ခွဲချင်ရင်:
```
python tg_sort.py --all
```

## ဘယ်လို ခွဲလဲ

Group/channel ရဲ့ နာမည်၊ description၊ နောက်ဆုံး post ၂၀ ကိုဖတ်ပြီး category တစ်ခုချင်းရဲ့ စကားလုံးတွေ
ဘယ်လောက်ပါလဲ အမှတ်ပေးတယ် (နာမည်ထဲမှာပါရင် ၃ ဆ)။ အမှတ်အများဆုံး category ထဲ ထည့်တယ်။
ဘာမှမတွေ့ရင် "အခြား"။

ကိုယ်ပိုင် category တွေသုံးချင်ရင် `categories.json` ဖိုင်လုပ်ပါ:
```json
[
  {"n": "iPhone ပြင်", "k": "iphone,icloud,board"},
  {"n": "Android ပြင်", "k": "android,frp,flash,samsung"},
  {"n": "အခြား", "k": ""}
]
```

## လုံခြုံရေး

- `tg_session.session` ဖိုင်က သင့် Telegram account login ပါ — **ဘယ်သူ့ကိုမှ မပေးပါနဲ့၊ git ထဲ မထည့်ပါနဲ့** (`.gitignore` ထဲ ထည့်ထားပြီး)
- Script က ဖတ်ရုံပဲ ဖတ်တယ်။ message မပို့ဘူး၊ group မ join ဘူး၊ ဘာမှ မဖျက်ဘူး
- သုံးပြီးရင် Telegram → Settings → Devices မှာ "Course Shelf" ကို Terminate လုပ်လို့ရတယ်
