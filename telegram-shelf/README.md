# Service Note — သင်တန်း Channel စာကြည့်တိုက်

ဖုန်းမှာ **Service Note** app အဖြစ် install လုပ်လို့ရတယ် (Chrome → ⋮ → Add to Home screen / Install app)။
Speaking Notes app နဲ့ သီးသန့်ပါ — ကိုယ်ပိုင် manifest, icon, service worker ရှိတယ်။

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

Join ထားတဲ့ channel / group တွေထဲက post တွေ (ဗီဒီယို၊ PDF၊ ဖိုင်၊ စာရှည်) ကို ဖတ်ပြီး **စာသားထဲမှာ တကယ်ပါတဲ့ စကားလုံးတွေနဲ့** category ခွဲပေးတယ်။
ကြိုတင်သတ်မှတ်ထားတဲ့ စာရင်း မသုံးဘူး — post အများကြီးမှာ ထပ်ခါထပ်ခါ ပါတဲ့ စကားလုံး (ဥပမာ "အားသွင်းမဝင်"၊ "flash"၊ "bypass") တွေက category ဖြစ်လာတယ်။
ဘယ် category နဲ့မှ မကိုက်တဲ့ post ကို အတင်းမခွဲဘဲ **မခွဲရသေး** ထဲ ထားတယ်။

1. Channel စာရင်း page မှာ QR login အရင်ဝင်ပါ
2. **သင်ခန်းစာများ →** → **Channel ရွေးမယ်** (ဒါမှမဟုတ် **Channel အကုန် ဖတ်ပြီး ခွဲမယ်**) — channel တစ်ခုကို နောက်ဆုံး post ၁၀၀၀
3. **Auto sync** — မှတ်ထားတဲ့ channel တွေကို page ဖွင့်တိုင်း အသစ်တင်တာ ဆွဲတယ်။ Page ဖွင့်ထားတုန်း post အသစ်တက်ရင် ချက်ချင်း ထည့်ပြီး category ခွဲတယ် (● Live)။ ၃ မိနစ်တစ်ခါလည်း ပြန်စစ်တယ်။ Page ပိတ်ထားတုန်း တင်တာတွေကို နောက်တစ်ခါ ဖွင့်တာနဲ့ ဆွဲတယ်
4. **Category ပြင်ရန်** — နာမည်ပြောင်း (နာမည်တူပေးရင် ပေါင်း)၊ ✕ နဲ့ မလိုတဲ့ စကားလုံးကို ဖယ်ပြီး ပြန်ခွဲ
5. သင်ခန်းစာ တစ်ခုချင်းကို dropdown နဲ့ ကိုယ်တိုင် ရွှေ့လို့ရတယ်
6. **ပြင်မယ်** — ခေါင်းစဉ်၊ မှတ်စု၊ category (အသစ်လည်း လုပ်လို့ရ) ပြင်။ **ဖျက်မယ်** — ဖျက်ပြီး "ပြန်ယူမယ်" နဲ့ ပြန်ယူလို့ရ၊ ဖျက်ထားတာကို sync က ပြန်မထည့်ဘူး
7. Channel filter မှာ channel ရွေးပြီး **ဒီ channel ကို ဖယ်မယ်** — သင်ခန်းစာတွေ ဖျက်ပြီး auto sync ရပ် (Telegram ထဲက channel ကို မထိဘူး)

ဖုန်းအမှတ်တံဆိပ် (iPhone, Samsung, Oppo…) ကို category မလုပ်ဘဲ filter အဖြစ် သီးသန့်ပြတယ်။
Album တွေ ပေါင်းတယ်၊ channel အများကြီးမှာ ထပ်တင်ထားတဲ့ ဖိုင်ကို တစ်ခါပဲ ပြတယ်။ Browser ရဲ့ IndexedDB ထဲ သိမ်းတယ်။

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
