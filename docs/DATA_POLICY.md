# Ma'lumotlardan foydalanish qoidalari

Bu loyiha ochiq va bepul bo'lgani uchun, har bir ma'lumotning huquqiy holati aniq bo'lishi shart.

## 1. Faqat huquqi aniq manbalar

* Har bir manba uchun [`data/cards/`](../data/cards) da kartochka bo'lishi kerak: litsenziya, hajm, holat, manba ko'rsatish talabi.
* `status` qiymatlari:
  * `approved` — o'qitishda ishlatish mumkin
  * `needs-permission` — egasining yozma ruxsatisiz ishlatilmaydi
  * `research-only` — ochiq modelga qo'shilmaydi
* Litsenziyasi noma'lum ma'lumot ishlatilmaydi.
* YouTube va boshqa saytlardan faqat ochiq litsenziyali (Creative Commons) yoki egasi yozma ruxsat bergan kontent olinadi.

## 2. Test to'plami o'qitishga aralashmaydi

* UzBench (ochiq va yopiq qismi), FLEURS test, USC test, Common Voice dev/test — **hech qachon** o'qitishga qo'shilmaydi.
* Bir xil gap o'qitishda ham, testda ham bo'lmasligi kerak (`uzstt.data.commonvoice --exclude dev test`).

## 3. Rozilik

* O'zimiz yig'adigan har bir ovoz yozuvi uchun yozuvchining aniq roziligi olinadi: qaysi litsenziyada e'lon qilinishi, kim ishlatishi mumkinligi. Namuna: [ovoz-bot rozilik matni](https://github.com/uzbek-voice/ovoz-bot/blob/main/consent/rozilik.md).
* Litsenziyalar: kod va modellar — **MIT**; o'zimiz yig'gan yozuvlar va matnlar — **CC BY 4.0**.
* Ochiq ovoz to'plamlari Hugging Face'da cheklangan kirish (gated) bilan e'lon qilinadi: yuklab oluvchi ovoz egasini aniqlashga urinmaslik va ovozni klonlamaslik shartiga rozi bo'ladi.
* Ovoz sintezi (TTS, ovoz klonlash) uchun **alohida** rozilik kerak.
* 18 yoshdan kichiklardan yozuv olinmaydi.
* Yozuvchi istalgan vaqtda o'z yozuvlarini o'chirishni so'rashi mumkin.

## 4. Shaxsiy ma'lumotlar

* Ovoz — shaxsiy ma'lumot. O'zbekistonda fuqarolarning shaxsiy ma'lumotlarini mamlakat ichida saqlash talabi bor; batafsil yurist bilan tekshiring.
* Telefon qo'ng'iroqlari va hamkorlardan olingan yozuvlar:
  * anonimlashtiriladi (ism, telefon raqami, manzil, karta raqami)
  * O'zbekistondagi serverda saqlanadi
  * tashqi API'larga yuborilmaydi va ommaga chiqarilmaydi

## 5. Git

* Audio, manifestlar va model og'irliklari git'ga qo'shilmaydi (`.gitignore`). Ular Hugging Face yoki ichki saqlash joyida turadi.
* API kalitlari faqat `.env` da.

## 6. Model kartochkasi

Har bir reliz bilan: qaysi ma'lumot qancha soat ishlatilgani, manba ko'rsatish talab qilinganlar ro'yxati (masalan USC), ma'lum cheklovlar va UzBench natijalari.
