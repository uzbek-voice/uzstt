# O'qitish

Hozircha reja. Konfiguratsiyalar 1-bosqichda qo'shiladi.

## v0.1: GigaAM-Multilingual-v2 ni qayta o'qitish

1. **Ma'lumot:** Common Voice `train` + USC `train` + FLEURS `train` manifestlari (`uzstt.data`).
   Audio 16 kHz mono WAV/FLAC'ga o'tkaziladi. Matn `uznorm.normalize` dan o'tgan.
2. **Asos:** `ai-sage/GigaAM-Multilingual-v2`, `revision` commit hash'ga mahkamlangan.
   GigaAM repo'sidagi `train_utils/` (PyTorch Lightning) ishlatiladi.
3. **Ikki chiqish:** raw (kichik harf, sonlar so'z bilan) va formatlangan (tinish belgilari, raqamlar).
   Formatlangan matn uchun `uznorm.words_to_digits` dan foydalaniladi.
4. **Baholash:** har bir checkpoint `uzbench` bilan UzBench'da, domenlar bo'yicha.
5. **Natija:** `uzbek-voice/uzstt-large` (Hugging Face) va `uzbench` leaderboard'ida yozuv.

## Keyingi bosqichlar

* Audio xilma-xilligi: tezlik 0.9–1.1x, shovqin (MUSAN), aks-sado, telefon kanali (8 kHz, GSM/Opus kodeklari), SpecAugment
* Ruscha nutqni aralashmaga qo'shish (o'zbekcha gap ichidagi ruscha so'zlarni unutmaslik uchun)
* Avval odam tekshirgan ma'lumot, keyin avtomatik belgilangan (`accept`) ma'lumot
* Kichik model: GigaAM multilingual 220M (CTC) yoki katta modeldan distillyatsiya
* KenLM til modeli, maxsus so'zlar ro'yxati

## Taxminiy resurs

* Jami ~800–1500 A100-soat (barcha tajribalar bilan)
* Bitta RTX 4090 (24 GB) bilan ham bo'ladi, sekinroq: bf16 va gradient checkpointing
