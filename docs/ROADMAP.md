# Yo'l xaritasi

Maqsad: ~6 oyda **v1.0** — o'zbek tili uchun MIT litsenziyali, tijoriy foydalanish ham bepul STT:
katta model (GPU server) va kichik model (CPU, telefon, internetsiz).

## Mezonlar (v1.0)

- [ ] UzBench'ning **har bir domenida** Aisha va Muxlisadan yaxshi yoki teng WER
- [ ] Erkin nutq WER ≤ 10%, telefon WER ≤ 15% (birinchi o'lchovlardan keyin aniqlashtiriladi)
- [ ] Kichik model CPU'da real vaqtdan kamida 5 baravar tez, internetsiz ishlaydi

## 0-bosqich (1–2 hafta): o'lchov

- [x] [uznorm](https://github.com/uzbek-voice/uznorm): matnni yagona shaklga keltirish
- [x] [uzbench](https://github.com/uzbek-voice/uzbench): baholash vositasi
- [ ] UzBench v0.1: 10–15 soat, 100% odam tekshirgan (erkin, telefon, shovqin, rus aralash, sheva, raqamlar)
- [ ] Mavjud modellarni solishtirish: GigaAM-v2, Omnilingual, piyola-v2, BuzzASR, Aisha, Muxlisa
- [ ] Qaror: GigaAM-v2 Aisha/Muxlisadan yaxshimi?

## 1-bosqich (3–4 hafta): v0.1

- [ ] Common Voice, USC, FLEURS manifestlari (`uzstt.data`)
- [ ] GigaAM-Multilingual-v2 ni ochiq ma'lumotda qayta o'qitish (`train/`)
- [ ] Oddiy Docker server: REST, `/v1/audio/transcriptions`
- [ ] Hugging Face'da `uzbek-voice/uzstt-large` v0.1 va demo

## 2-bosqich (2–3 oy): ma'lumot

- [ ] Ochiq litsenziyali erkin nutq: YouTube'dagi Creative Commons videolar, ochiq podkastlar
- [ ] Hamkorlar: podkasterlar, radio/TV, universitetlar (e'lon qilingan materiallar, yozma ruxsat bilan)
- [ ] Avtomatik belgilash: 3 ta model kelishuvi (`uzstt.pseudolabel`) + Label Studio'da tekshiruv
- [ ] Maqsad: 2000+ soat jami, 300+ soat odam tekshirgan erkin nutq

## 3-bosqich (3–4 oy): v0.5

- [ ] Katta va kichik model
- [ ] Audio xilma-xilligi: tezlik, shovqin (MUSAN), aks-sado, telefon kanali (8 kHz, GSM/Opus)
- [ ] O'qitish aralashmasida ruscha nutq (aralash gaplar uchun)
- [ ] KenLM til modeli va maxsus so'zlar ro'yxati
- [ ] Real vaqt (streaming) rejimi

## 4-bosqich (5-oy): ishga tushirish

- [ ] ONNX eksport, int8, sherpa-onnx
- [ ] Docker server: REST + WebSocket streaming
- [x] [ovoz-bot](https://github.com/uzbek-voice/ovoz-bot) kodi: Telegram'da ovozli xabar → matn, hech narsa saqlamaydi (hozircha GigaAM-v2)
- [ ] ovoz-bot'ni serverga joylash va uzstt modeliga ulash
- [ ] Android namunasi
- [ ] Uzun audio: bo'laklash, SRT/VTT subtitr

## 5-bosqich (6-oy): v1.0

- [ ] Ochiq reliz: modellar (MIT), UzBench ochiq qismi (CC BY 4.0), retseptlar
- [ ] arXiv maqola
- [ ] Yaxshilanishlarni GigaAM mualliflariga ham qaytarish

## Keyin: TTS

Matn qoidalari (`uznorm`) ikki tomonlama yozilgan, TTS uchun ham ishlatiladi.
TTS uchun studiya sifatidagi, bitta diktordan 10–30 soat yozuv va ovoz sintezi uchun alohida rozilik kerak.
