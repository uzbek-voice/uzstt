# uzstt

O'zbek tili uchun **ochiq va mutlaqo bepul** nutqni tanish (speech-to-text) modeli. Tijoriy foydalanish ham bepul (MIT).

> **Holat:** boshlang'ich bosqich. Model hali tayyor emas — [yo'l xaritasi](docs/ROADMAP.md).

## Loyiha tarkibi

| Repo | Nima |
|---|---|
| **uzstt** (shu repo) | Ma'lumot tayyorlash, avtomatik belgilash, o'qitish, server |
| [uznorm](https://github.com/uzbek-voice/uznorm) | O'zbek matnini normalizatsiya qilish: apostroflar, kirill → lotin, raqamlar |
| [uzbench](https://github.com/uzbek-voice/uzbench) | Modellarni bir xil test to'plamida solishtirish (UzBench) |
| [ovoz-bot](https://github.com/uzbek-voice/ovoz-bot) | Telegram bot: ovozli xabar → matn. Hech narsa saqlamaydi |

## Yondashuv

1. **Noldan emas:** asos — [GigaAM-Multilingual-v2](https://huggingface.co/ai-sage/GigaAM-Multilingual-v2) (MIT). Batafsil: [docs/MODELS.md](docs/MODELS.md).
2. **Avval o'lchov:** har bir qaror [UzBench](https://github.com/uzbek-voice/uzbench) natijasiga asoslanadi.
3. **Asosiy kamchilik — erkin nutq:** ochiq ma'lumotning deyarli hammasi o'qib aytilgan nutq. Erkin nutq ochiq litsenziyali manbalardan va media hamkorlardan (yozma ruxsat bilan) olinadi, telefon va shovqin augmentatsiya bilan simulyatsiya qilinadi.
4. **Faqat huquqi aniq ma'lumot:** [docs/DATA_POLICY.md](docs/DATA_POLICY.md), manbalar — [data/cards/](data/cards).
5. **Foydalanuvchilar ovozi saqlanmaydi:** xizmatlarimiz (ovoz-bot, server) audioni faqat matnga o'girish uchun ishlatadi va darhol o'chiradi.

## Tuzilma

```
uzstt/
├── data/cards/          # har bir ma'lumot manbai: litsenziya, hajm, holat
├── docs/                # yo'l xaritasi, ma'lumot qoidalari, modellar
├── src/uzstt/
│   ├── data/            # manbalarni manifest (JSONL) ga o'tkazish
│   └── pseudolabel/     # bir nechta model natijalarini solishtirish
├── train/               # o'qitish (1-bosqichda)
└── tests/
```

Keyingi bosqichlarda `export/` (ONNX, int8), `server/` (REST + WebSocket) va `docker/` qo'shiladi.

## Manifest formati

`uzbench` bilan bir xil JSONL, qo'shimcha maydonlar ixtiyoriy:

```json
{"id": "cv-123", "audio": "clips/123.wav", "text": "Oʻzbekiston", "domain": "read", "duration": 2.4, "source": "commonvoice", "license": "CC0-1.0", "speaker": "..."}
```

## Foydalanish

```bash
pip install -e '.[dev]'
```

### Common Voice → manifest

```bash
python -m uzstt.data.commonvoice --cv-dir /data/cv-corpus-25.0/uz --split train --out data/manifests/cv25_train.jsonl
```

`dev` va `test` gaplari avtomatik chiqarib tashlanadi.

### Avtomatik belgilash

Belgilanmagan audio bo'laklarini 2–3 ta model bilan matnga o'giring (`uzbench run ...`), keyin solishtiring:

```bash
python -m uzstt.pseudolabel.agreement --manifest segments.jsonl \
  --teacher gigaam=teachers/gigaam.hyp.jsonl \
  --teacher omni=teachers/omni.hyp.jsonl \
  --teacher piyola=teachers/piyola.hyp.jsonl \
  --out labeled.jsonl --labelstudio review.json
```

Har bir bo'lak `accept` (avtomatik qabul), `review` (odam tekshiradi) yoki `reject` bo'ladi.
`review.json` ni Label Studio'ga import qiling; belgilash interfeysi `agreement.py` dagi `labelstudio_tasks` izohida.

## Qanday yordam berish mumkin

* **Common Voice:** [commonvoice.mozilla.org](https://commonvoice.mozilla.org/uz) da o'zbekcha gaplarni o'qing va boshqalarning yozuvlarini tasdiqlang — hamma uchun ochiq ma'lumot ko'payadi.
* **Matnlarni tuzating:** Label Studio'da avtomatik matnlarni tekshirish.
* **GPU yoki hamkorlik:** universitetlar, media, call-markazlar — issue oching.

## Litsenziya

Kod va modellar: MIT. Ma'lumotlar: har bir manbaning o'z litsenziyasi ([data/cards/](data/cards)).

---

## English

`uzstt` is an open, MIT-licensed speech-to-text project for Uzbek, built on GigaAM-Multilingual-v2
and evaluated on the shared UzBench test set. The main gap it targets is spontaneous, telephone,
noisy and dialectal speech. This repo holds data preparation, multi-teacher pseudo-labeling,
training recipes and (later) the inference server. See [docs/ROADMAP.md](docs/ROADMAP.md).
