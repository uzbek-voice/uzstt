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

## 3. Foydalanuvchilar ovozi saqlanmaydi

* Xizmatlarimiz (ovoz-bot, keyinchalik server) audio va matnni faqat javob qaytarish uchun ishlatadi va darhol o'chiradi. Ma'lumotlar bazasi yo'q, loglarda matn va foydalanuvchi ID'lari yozilmaydi.
* Odamlarning shaxsiy yozuvlari (xizmatga yuborilgan audio, telefon qo'ng'iroqlari) o'qitish uchun yig'ilmaydi.
* Telefon sifatidagi va shovqinli nutq augmentatsiya bilan simulyatsiya qilinadi (8 kHz, kodeklar, shovqin).

## 4. Litsenziyalar

* Kod va modellar — **MIT**.
* Biz e'lon qiladigan to'plamlar (masalan, UzBench ochiq qismi) — **CC BY 4.0**, agar manbalarning litsenziyasi bunga ruxsat bersa.

## 5. Git

* Audio, manifestlar va model og'irliklari git'ga qo'shilmaydi (`.gitignore`). Ular Hugging Face yoki ichki saqlash joyida turadi.
* API kalitlari faqat `.env` da.

## 6. Model kartochkasi

Har bir reliz bilan: qaysi ma'lumot qancha soat ishlatilgani, manba ko'rsatish talab qilinganlar ro'yxati (masalan USC), ma'lum cheklovlar va UzBench natijalari.
