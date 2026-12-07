# သင်တန်း Channel စာကြည့်တိုက်

Telegram က သင်တန်း group / channel တွေကို category ခွဲပြီး စုထားဖို့။

- **Web page** — https://claude.ai/artifact/NYSGViDaFrtTJjGrGAyvrE (`index.html`)
- **Script** — `tg_sort.py` : QR နဲ့ login ဝင်ပြီး link တွေကို အလိုလို ခွဲပေးတယ်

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
