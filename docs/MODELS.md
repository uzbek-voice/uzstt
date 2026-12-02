# Asos va "o'qituvchi" modellar

Ochiq model faqat litsenziyasi ruxsat bergan modellardan o'qitiladi. Avtomatik belgilashda ham
faqat natijasidan foydalanishga ruxsat beradigan modellar ishlatiladi.

Raqamlar mualliflarning o'z e'loni (har xil test to'plamlarida). Haqiqiy solishtirish — UzBench'da.

| Model | Litsenziya | Tur | Ishlatish | Izoh |
|---|---|---|---|---|
| [GigaAM-Multilingual-v2](https://huggingface.co/ai-sage/GigaAM-Multilingual-v2) | MIT | RNN-T, 774M, streaming | **asos** + o'qituvchi | O'zbekcha WER 3.7% (o'qib aytilgan nutq aralashmasida), raw va formatlangan chiqish |
| GigaAM multilingual (2026/06) | MIT | CTC, 220M / 600M | kichik model uchun asos | |
| [Omnilingual ASR](https://github.com/facebookresearch/omnilingual-asr) | Apache 2.0 | CTC / LLM, 300M–7B | o'qituvchi | `uzb_Latn`, `uzn_Latn`; audio < 40 s |
| [idrock/piyola-v2](https://huggingface.co/idrock/piyola-v2) | CC BY 4.0 | FastConformer-TDT, 600M | o'qituvchi | Manba ko'rsatish shart |
| [BuzzASR/uzbek](https://huggingface.co/BuzzASR/uzbek) | MIT | Whisper large-v3 fine-tune | o'qituvchi | |
| [Tynda-ASR-uz](https://huggingface.co/baisalovar/Tynda-ASR-uz) | OpenMDW-1.1 | 34B | — | Juda katta |
| Whisper large-v3 | MIT | | — | O'zbekchada deyarli ishlamaydi (~100% WER) |
| [rustam1221/uzbek-asr-gigaam](https://huggingface.co/rustam1221/uzbek-asr-gigaam) | cheklangan tijoriy litsenziya | | ❌ **ishlatilmaydi** | Tijoriy foydalanish faqat muallif ruxsati bilan |
| Aisha, Muxlisa va boshqa tijoriy API'lar | foydalanish shartlari | | ❌ o'qituvchi emas | Faqat UzBench'da solishtirish uchun |

`trust_remote_code=True` bilan yuklanadigan modellarda `revision` ni aniq commit hash'ga mahkamlang.

Tekshirilgan sana: 2026-12-02.
