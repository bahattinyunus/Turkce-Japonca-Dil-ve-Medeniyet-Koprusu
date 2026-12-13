# 🇹🇷🇯🇵 Türkçe-Japonca Dil ve Medeniyet Köprüsü (`Turkce-Japonca-Dil-ve-Medeniyet-Koprusu`)

![Türkçe-Japonca Dil ve Medeniyet Köprüsü Kapak Görseli](assets/kopru-banner.jpg)

[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-blue.svg)](LICENSE)
[![Müfredat: JLPT N5-N1](https://img.shields.io/badge/JLPT-N5%20%E2%86%92%20N1-red.svg)](#adım-adım-japonca-öğrenme-mimarisi-jlpt-n5--n1)
[![Kanji: N5 + N4 + 214 Radikal](https://img.shields.io/badge/Kanji-N5%20%2B%20N4%20%2B%20214%20Radikal-purple.svg)](03-kanji-mimarisi/README.md)
[![Anki CSV: 650+ Kart](https://img.shields.io/badge/Anki%20CSV-650%2B%20Kart-brightgreen.svg)](04-kelime-ve-anki-desteleri/anki-desteleri/)
[![Rehber: 40+ Belge](https://img.shields.io/badge/%C4%B0%C3%A7erik-40%2B%20Kapsaml%C4%B1%20Rehber-teal.svg)](#depo-mimarisi-ve-genişletilmiş-modül-haritası)
[![Python CLI](https://img.shields.io/badge/Python%20CLI-%C3%87al%C4%B1%C5%9Fma%20Arac%C4%B1-yellow.svg)](scripts/calisma_araci.py)
[![Katkı](https://img.shields.io/badge/Katk%C4%B1ya-A%C3%A7%C4%B1k-orange.svg)](CONTRIBUTING.md)

> *"Bir dili öğrenmek, o dili konuşanların ruhuna açılan bir pencereyi aralamaktır; kültürü ve tarihi anlamadan öğrenilen kelimeler sadece boş birer kabuktur."* — **Japon Atasözü**

> *"Japonlar gibi ahlâk-ı İslâmiyeyi kendilerine hasiyet edinen bir millet, elbette bir gün hakikat-i İslâmiyeyi de kabul edecektir."* — **Bediüzzaman Said Nursî (Münazarat & Hutbe-i Şamiye Çizgisi)**

> *"Güzellik nesnelerin kendisinde değil, nesneler arasındaki gölge ve ışık oyunlarında gizlidir."* — **Jun'ichirō Tanizaki, Gölgeye Övgü**

Bu depo; ana dili Türkçe olan bireyler için sıfırdan ileri seviyeye (JLPT N5'ten N1'e) uzanan **yapılandırılmış bir Japonca dil öğrenme müfredatını**, Japonya'nın bin yıllık **kültürel/felsefi kodlarını** (Kaizen, Wabi-Sabi, Bushido, Ikigai, Omotenashi), **214 Kangxi radikalini + 270'ten fazla N5/N4 Kanjisini**, **650+ kartlık hazır Anki CSV destelerini** ve 19. yüzyıl sonundan günümüze uzanan **Türk-Japon medeniyet temaslarını** (Ertuğrul Fırkateyni, Abdürreşid İbrahim'in seyahatleri ve Bediüzzaman Said Nursî'nin Risale-i Nur külliyatındaki sosyolojik Japonya tahlilleri) bir araya getiren açık kaynaklı bir başucu kaynağıdır.

> [!TIP]
> **Hızlı Başlangıç:** İlk haftanızda [01 - Alfabe Rehberi](01-alfabe-hiragana-katakana/README.md) ile başlayın, ardından [04 - Anki Desteleri](04-kelime-ve-anki-desteleri/README.md) üzerinden aralıklı tekrar kartlarını içe aktarın veya terminalden `python scripts/calisma_araci.py --list` ile hemen pratik yapın.

---

## 📑 İçindekiler
1. [Vizyon: Neden Dil, Kültür ve Medeniyeti Birlikte İnşa Ediyoruz?](#-vizyon-neden-dil-kültür-ve-medeniyeti-birlikte-i̇nşa-ediyoruz)
2. [Türkçe Konuşanların Dilbilimsel ve Yapısal Avantajları](#-türkçe-konuşanların-dilbilimsel-ve-yapısal-avantajları)
3. [Adım Adım Japonca Öğrenme Mimarisi (JLPT N5 → N1)](#-adım-adım-japonca-öğrenme-mimarisi-jlpt-n5--n1)
4. [12 Aylık Kaizen Çalışma Takvimi (Sıfırdan JLPT N3'e)](#-12-aylık-kaizen-çalışma-takvimi-sıfırdan-jlpt-n3e)
5. [Türkçe - Japonca Karşılaştırmalı Gramer ve Edat Mantığı](#-türkçe---japonca-karşılaştırmalı-gramer-ve-edat-mantığı)
6. [Japonca Sayaçlar (Josūshi) ve Pitch Accent Hızlı Özeti](#-japonca-sayaçlar-josūshi-ve-pitch-accent-hızlı-özeti)
7. [Yojijukugo (Dört Kanjili Deyimler) ve Ortak Atasözleri Vitrini](#-yojijukugo-dört-kanjili-deyimler-ve-ortak-atasözleri-vitrini)
8. [Japon Kültürünün Felsefi Sütunları](#-japon-kültürünün-felsefi-sütunları)
9. [Tarihsel Köprü ve Risale-i Nur Perspektifinden Japonya Tahlili](#-tarihsel-köprü-ve-risale-i-nur-perspektifinden-japonya-tahlili)
10. [Türk-Japon Tarihsel Kronoloji Özeti (1887 – Günümüz)](#-türk-japon-tarihsel-kronoloji-özeti-1887--günümüz)
11. [Japon Edebiyatı, Düşüncesi ve Tarihinden Seçme Alıntılar](#-japon-edebiyatı-düşüncesi-ve-tarihinden-seçme-alıntılar)
12. [Japonya'da Toplumsal Uyum (Wa), Yaşam ve Gıda Etiketi Rehberi](#-japonyada-toplumsal-uyum-wa-yaşam-ve-gıda-etiketi-rehberi)
13. [Depo Mimarisi ve Genişletilmiş Modül Haritası](#-depo-mimarisi-ve-genişletilmiş-modül-haritası)
14. [Terminal Çalışma Aracı (CLI Quiz & Arama)](#-terminal-çalışma-aracı-cli-quiz--arama)
15. [Önerilen Araçlar, Sözlükler ve Okuma Listesi](#-önerilen-araçlar-sözlükler-ve-okuma-listesi)
16. [Sık Sorulan Sorular (SSS)](#-sık-sorulan-sorular-sss)
17. [Katkıda Bulunma ve Lisans](#-katkıda-bulunma-ve-lisans)

---

## 🧭 Vizyon: Neden Dil, Kültür ve Medeniyeti Birlikte İnşa Ediyoruz?

Japoncada dil; yalnızca bilgi aktarım aracı değil, toplumsal hiyerarşinin, nezaketin, sabrın ve estetik algının doğrudan bir yansımasıdır. Bir Japon'un *"Evet"* (`はい - Hai`) demesi her zaman onay anlamına gelmez; çoğu zaman *"Seni dikkatle dinliyorum ve anlıyorum"* demektir. Bir teklifi reddederken doğrudan *"Hayır"* (`いいえ - Iie`) yerine *"Biraz zor görünüyor..."* (`ちょっと難しいですね - Chotto muzukashii desu ne`) denmesi, karşısındakini incitmeme nezaketinden kaynaklanır.

Bu nedenle Japonca öğrenmek, kelime ezberlemekten öte bir **bağlam okuma** ve **medeniyet tasavvuru** sanatıdır.

> *"Söylenmeyen sözlerin çiçeği, söylenenlerden daha güzel kokar."* — **Zeami Motokiyo (Noh Tiyatrosu Kurucusu)**

---

## 💡 Türkçe Konuşanların Dilbilimsel ve Yapısal Avantajları

İngilizce veya Hint-Avrupa dillerini konuşanların aksine, ana dili Türkçe olanlar Japonca gramerine **1-0 önde** başlar. Ural-Altay dil ailesi teorisi modern dilbilimde tartışmalı olsa da tipolojik ve sözdizimsel benzerlikler olağanüstüdür:

| Özellik | Türkçe Yapı | Japonca Yapı | Öğrenme Avantajı |
| :--- | :--- | :--- | :--- |
| **Cümle Dizilimi** | **Özne + Nesne + Yüklem (SOV)** | **Özne + Nesne + Yüklem (SOV)** | İngilizcedeki gibi cümleyi zihinde ters çevirmeye gerek kalmaz; düşünce akışı aynıdır. |
| **Morfoloji** | Sondan eklemeli | Sondan eklemeli | Kök korunur; zaman, kip, olumsuzluk, edilgenlik (`-il/-られる`) ve ettirgenlik (`-dir/-させる`) ekleri sırayla sona eklenir. |
| **Hal Ekleri / Edatlar** | `-e`, `-de`, `-den`, `-i`, `-in` | `に (ni)`, `で (de)`, `から (kara)`, `を (o)`, `の (no)` | İsimlerin sonuna gelen ek mantığı birebir örtüşür. |
| **Tamlamalar & Yan Cümle** | Tamlayan + Tamlanan (`Dün okuduğum kitap`) | Tamlayan + Tamlanan (`昨日読んだ本`) | Sıfat, isim tamlaması ve sıfat-fiillerin sırası Türkçeyle %100 aynıdır. |
| **Ses Sistemi** | Okunduğu gibi yazılır | Okunduğu gibi yazılır (Kana) | İngilizcedeki düzensiz telaffuz kuralları Japoncada yoktur; 5 temel ünlü nettir. |
| **Cinsiyet Ayrımı** | Yok (`O` hem kadın hem erkek) | Yok (`Kare / Kanojo` hariç fiillerde cinsiyet çekimi yok) | Arapça veya Fransızcadaki eril-dişil ezberi gerektirmez. |

👉 Detaylı karşılaştırma için: [Türkçe-Japonca Karşılaştırmalı Gramer ve Edatlar Modülü](02-temel-gramer-ve-edatlar/README.md)

---

## 🗺️ Adım Adım Japonca Öğrenme Mimarisi (JLPT N5 → N1)

Dil edinimi bir mühendislik süreci gibi katmanlı ilerlemelidir. Her aşama bir sonrakinin temelini oluşturur:

```mermaid
flowchart LR
    A["1. Aşama: Kana & Telaffuz (1-3 Hafta)"] --> B["2. Aşama: JLPT N5-N4 Temel Gramer (3-6 Ay)"]
    B --> C["3. Aşama: Kanji & Anlaşılır Girdi N3-N2 (6-18 Ay)"]
    C --> D["4. Aşama: Keigo, Edebiyat & N1 Akıcılık (18+ Ay)"]
    E["Anki SRS (650+ Kart) & CLI Pratik"] -.-> A
    E -.-> B
    E -.-> C
```

### 1. Aşama: Ses ve Yazı Sistemleri (1 – 3 Hafta)
Romaji (Latin harfleriyle okunuş) kullanımını ilk haftadan itibaren tamamen terk edin.
* **Hiragana (ひらがな):** Japonca kökenli kelimelerin ve gramer eklerinin temel hece alfabesi (46 temel karakter + dakuten/handakuten sesleri).
* **Katakana (カタカナ):** Yabancı kökenli kelimeler, teknik terimler, ülke isimleri ve metin içi vurgular için kullanılan köşeli hece alfabesi (46 temel karakter).
* **Pitch Accent (高低アクセント):** Perde vurgusunun 4 ana deseni ve sessizleşen ünlüler (*Museika*).
* 📄 Rehber: [Hiragana Rehberi](01-alfabe-hiragana-katakana/hiragana-rehberi.md) • [Katakana Rehberi](01-alfabe-hiragana-katakana/katakana-rehberi.md) • [Telaffuz ve Pitch Accent](01-alfabe-hiragana-katakana/telaffuz-ve-vurgu-pitch-accent.md) • [Alıştırmalar](01-alfabe-hiragana-katakana/alistirmalar-ve-yazim-calismasi.md)

### 2. Aşama: Temel Gramer ve Cümle İnşası (JLPT N5 – N4 | 3 – 6 Ay)
* **Edatlar (Joshi - 助詞) ve Sayaçlar (Josūshi - 助数詞):** Cümledeki ögelerin görevlerini belirleyen yapı taşları, saat/takvim ve 12 temel nesne sayacı.
* **Fiil Grupları ve Çekimler:** `U-fiilleri` (Godan), `Ru-fiilleri` (Ichidan) ve düzensiz fiiller (`する`, `来る`). Kibar form (`〜ます`) ile günlük sözlük formunun (`Jisho-kei`) eşzamanlı öğrenilmesi.
* **Hedef:** 1.500 temel kelime ve ilk ~275–300 temel Kanji.
* 📄 Rehber: [Edatlar (Joshi)](02-temel-gramer-ve-edatlar/edatlar-joshi-karsilastirmali.md) • [Fiil Grupları](02-temel-gramer-ve-edatlar/fiil-gruplari-ve-cekimler.md) • [Sıfatlar](02-temel-gramer-ve-edatlar/sifatlar-ve-cumle-yapilari.md) • [Sayaçlar ve Zaman](02-temel-gramer-ve-edatlar/sayaclar-josushi-ve-zaman.md) • [N4–N3 Gramer Kalıpları](02-temel-gramer-ve-edatlar/jlpt-n4-n3-gramer-kaliplari.md)

### 3. Aşama: Kanji Mimarisi ve Anlaşılır Girdi (JLPT N3 – N2 | 6 – 18 Ay)
* **Kanji (漢字):** Çince kökenli anlam karakterleri. Tek tek çizgi ezberlemek yerine **214 temel radikal (kök parça)** ve **sesbilimsel aileler (Keisei)** üzerinden mantıksal ayrıştırma yapın.
* **On'yomi ve Kun'yomi:** Çince kökenli okunuş (bileşik kelimelerde) ile öz Japonca okunuş (tekil kelimelerde) ayrımını kelime dağarcığı içinde kavrayın.
* **Anlaşılır Girdi (Comprehensible Input):** Basitleştirilmiş haberler ([NHK News Web Easy](https://www3.nhk.or.jp/news/easy/)), seviyeli hikayeler (Tadoku) ve Japonca altyazılı dinlemeler.
* **Hedef:** 6.000 kelime ve 1.000 Kanji.
* 📄 Rehber: [214 Radikal Rehberi](03-kanji-mimarisi/radikaller-rehberi.md) • [N5 Kanji (108)](03-kanji-mimarisi/jlpt-n5-kanji-listesi.md) • [N4 Kanji (166)](03-kanji-mimarisi/jlpt-n4-kanji-listesi.md) • [N4–N1 Yol Haritası](03-kanji-mimarisi/jlpt-n4-n1-yol-haritasi.md) • [Seviyeli Okuma (N5–N3)](05-dinleme-ve-okuma/seviyeli-okuma-metinleri.md) • [İleri Okuma (N3–N2)](05-dinleme-ve-okuma/ileri-okuma-metinleri-n3-n2.md)

### 4. Aşama: Akıcılık, Keigo ve İleri Okuma (JLPT N1 | 18+ Ay)
* **Keigo (敬語):** Japon iş dünyası ve sosyal hayatındaki üç katmanlı saygı dili:
  * *Teineigo (丁寧語):* Genel kibar dil (`〜です / 〜ます`).
  * *Sonkeigo (尊敬語):* Karşı tarafı yücelten saygı dili.
  * *Kenjōgo (謙譲語):* Kendi eylemini alçaltarak karşı tarafa hürmet gösteren tevazu dili.
* **Hedef:** 10.000+ kelime ve 2.136 **Jōyō Kanji** (günlük kullanımdaki resmi Kanji listesi).
* 📄 Rehber: [Keigo Saygı Dili Rehberi](02-temel-gramer-ve-edatlar/keigo-saygi-dili.md) • [Yojijukugo & Atasözleri](04-kelime-ve-anki-desteleri/yojijukugo-ve-atasozleri.md) • [Klasik ve Modern Edebiyat](08-edebiyat-ve-sinema/klasik-ve-modern-edebiyat.md)

---

## 🗓️ 12 Aylık Kaizen Çalışma Takvimi (Sıfırdan JLPT N3'e)

Günde ortalama **45–60 dakika** düzenli (*Kaizen*) çalışmayla bir yılın sonunda JLPT N3 seviyesine ulaşmak için uygulanabilir yol haritası:

| Dönem | Hedef Seviye | Dil Bilgisi & Yazı Odağı | Kanji & Kelime Hedefi | Okuma & Dinleme Pratiği |
| :--- | :---: | :--- | :--- | :--- |
| **1. Ay** | Hazırlık | Hiragana + Katakana tam hâkimiyet, IME klavye, temel telaffuz | 92 Kana kartı + 100 temel selamlaşma | Alıştırmalar + CLI `--deck hiragana` |
| **2–3. Ay** | **JLPT N5** | Edatlar (`は/が/を/に/で`), `〜ます`, sıfatlar, temel sayaçlar | 108 N5 Kanji + ~800 kelime | Metin 1–2 (`seviyeli-okuma-metinleri.md`), *Nihongo con Teppei Beginners* |
| **4–6. Ay** | **JLPT N4** | Te-formu, sözlük/kısa form, edilgen/ettirgen, şart kipleri, `そうだ/ようだ` | +166 N4 Kanji (Toplam ~275) + ~1.500 kelime | Metin 3 (`N4`), *Tadoku Level 0–2*, günlük 10 dk *Shadowing* |
| **7–9. Ay** | **N4 → N3** | N3 bağlaçları (`ために/ように/のに`), Keigo temelleri, yansıma kelimeler | +200 N3 Kanji (Toplam ~475) + ~2.800 kelime | [NHK News Web Easy](https://www3.nhk.or.jp/news/easy/) günlük 1 haber + Yomitan ile *Sentence Mining* |
| **10–12. Ay** | **JLPT N3** | İleri N3 kalıpları, Keigo iş yazışmaları, Yojijukugo deyimleri | +175 N3 Kanji (Toplam ~650) + ~3.750 kelime | Metin 4–7 (`N3–N2`), *YUYU Podcast*, deneme sınavları |

---

## 🔤 Türkçe - Japonca Karşılaştırmalı Gramer ve Edat Mantığı

Türkçedeki hal eklerinin Japonca edatlardaki doğrudan karşılıkları:

| Japonca Edat | Okunuş | Türkçe Karşılığı | Örnek Cümle (Japonca) | Türkçe Çevirisi |
| :--- | :--- | :--- | :--- | :--- |
| **は** | `wa` | Konu belirteci (`...ise / ...gelince`) | 私は学生です。*(Watashi wa gakusei desu.)* | Ben öğrenciyim. |
| **が** | `ga` | Özne belirteci (Vurgulu / yeni özne) | 雨が降っています。*(Ame ga futte imasu.)* | Yağmur yağıyor. |
| **を** | `o` | Belirtme hali (`-i / -ı / -u / -ü`) | 本を読みます。*(Hon o yomimasu.)* | Kitabı okuyorum. |
| **に** | `ni` | Yönelme / Statik bulunma (`-e / -de`) | 東京に行きます。*(Tōkyō ni ikimasu.)* | Tokyo'ya gidiyorum. |
| **で** | `de` | Eylem yeri / Vasıta (`-de / ile`) | 図書館で勉強します。*(Toshokan de benkyō shimasu.)* | Kütüphanede ders çalışıyorum. |
| **から** | `kara` | Ayrılma hali (`-den / -dan`) | アンカラから来ました。*(Ankara kara kimashita.)* | Ankara'dan geldim. |
| **の** | `no` | İlgi / Tamlayan eki (`-in / -ın`) | 日本の文化 *(Nihon no bunka)* | Japonya'nın kültürü |

👉 Tüm edatlar ve fiil çekimleri: [edatlar-joshi-karsilastirmali.md](02-temel-gramer-ve-edatlar/edatlar-joshi-karsilastirmali.md) • [fiil-gruplari-ve-cekimler.md](02-temel-gramer-ve-edatlar/fiil-gruplari-ve-cekimler.md)

---

## 🔢 Japonca Sayaçlar (Josūshi) ve Pitch Accent Hızlı Özeti

### Sık Kullanılan Sayaçlar (Ses Değişimlerine Dikkat!)
Japoncada sayılan nesnenin biçimine göre son ek değişir ve `1, 3, 6, 8, 10` sayılarında ses kaynaşması görülür:

| Sayaç | Kullanım | 1 | 2 | 3 | 4 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **人** | İnsanlar | **ひとり** *(hitori)* | **ふたり** *(futari)* | さんにん *(sannin)* | **よにん** *(yonin)* |
| **本** | Uzun nesneler (kalem, şişe) | **いっぽん** *(ippon)* | にほん *(nihon)* | **さんぼん** *(sanbon)* | よんほん *(yonhon)* |
| **枚** | İnce düz nesneler (kâğıt, bilet) | いちまい *(ichimai)* | にまい *(nimai)* | さんまい *(sanmai)* | よんまい *(yonmai)* |
| **匹** | Küçük hayvanlar (kedi, balık) | **いっぴき** *(ippiki)* | にひき *(nihiki)* | **さんびき** *(sanbiki)* | よんひき *(yonhiki)* |
| **杯** | Fincan, bardak, kâse | **いっぱい** *(ippai)* | にはい *(nihai)* | **さんばい** *(sanbai)* | よんはい *(yonhai)* |
| **つ** | Genel nesne (1–10) | **ひとつ** *(hitotsu)* | **ふたつ** *(futatsu)* | **みっつ** *(mittsu)* | **よっつ** *(yottsu)* |

### Pitch Accent (Perde Vurgusu) Örnekleri
Aynı yazılan kelimeler perde düşüşüyle (`H` = yüksek, `L` = alçak) ayrılır:
* **雨** (*ame* = yağmur) → **H-L** *(Atamadaka)* ↔ **飴** (*ame* = şeker) → **L-H** *(Heiban)*
* **箸** (*hashi* = yemek çubuğu) → **H-L** ↔ **橋** (*hashi* = köprü) → **L-H↘** *(Odaka)*

👉 Tam tablolar: [Sayaçlar ve Takvim Rehberi](02-temel-gramer-ve-edatlar/sayaclar-josushi-ve-zaman.md) • [Telaffuz ve Pitch Accent Rehberi](01-alfabe-hiragana-katakana/telaffuz-ve-vurgu-pitch-accent.md)

---

## 🏮 Yojijukugo (Dört Kanjili Deyimler) ve Ortak Atasözleri Vitrini

Dört Kanjinin yoğun anlamıyla örülmüş **Yojijukugo** deyimleri ve Türkçeyle birebir buluşan **Kotowaza** atasözleri:

| İfade | Okunuş | Tür | Anlamı ve Türkçe Karşılığı |
| :--- | :--- | :---: | :--- |
| **一期一会** | *Ichigo ichie* | Yojijukugo | "Ömürde bir kez yaşanacak buluşma" — her anın kıymetini bilmek |
| **温故知新** | *Onko chishin* | Yojijukugo | "Eskiyi inceleyip yeniyi keşfetmek" — geleneğin ışığında yenilenmek |
| **以心伝心** | *Ishin denshin* | Yojijukugo | "Kalpten kalbe aktarım" — sözsüz anlaşma, gönül dili |
| **切磋琢磨** | *Sessa takuma* | Yojijukugo | Dostça rekabet ve gayretle birbirini yontup geliştirmek |
| **継続は力なり** | *Keizoku wa chikara nari* | Atasözü | "Süreklilik güçtür" — *İşleyen demir ışıldar* |
| **塵も積もれば山となる** | *Chiri mo tsumoreba yama to naru* | Atasözü | "Tozlar bile birikirse dağ olur" — *Damlaya damlaya göl olur* |
| **言わぬが花** | *Iwanu ga hana* | Atasözü | "Söylememek çiçektir" — *Söz gümüşse sükût altındır* |
| **情けは人の為ならず** | *Nasake wa hito no tame narazu* | Atasözü | *İyilik yap denize at, döner dolaşır yine seni bulur* |

👉 Tüm liste: [Yojijukugo ve Atasözleri](04-kelime-ve-anki-desteleri/yojijukugo-ve-atasozleri.md) • [Yansıma Kelimeler (Onomatopoeia)](04-kelime-ve-anki-desteleri/onomatopoeia-yansima-kelimeler.md)

---

## 🌸 Japon Kültürünün Felsefi Sütunları

Japon dilini ve insanını derinlemesine anlamak için kültürün merkezindeki şu temel kavramları bilmek gerekir:

### 1. Kaizen (改善) — Sürekli ve Küçük Adımlarla İyileştirme
Büyük ve sürdürülemez sıçramalar yerine her gün %1 daha iyi olmayı hedefleyen yaşam ve mühendislik felsefesidir. Dil öğreniminde her gün aksatmadan 5 Kanji ve 10 kelime öğrenmek, Kaizen'in doğrudan uygulamasıdır.
> *"Bin millik bir yolculuk tek bir adımla başlar."* — **Lao Tzu (Japon düşüncesini derinden etkileyen ilke)**

### 2. Wabi-Sabi (侘寂) — Kusurluluğun ve Geçiciliğin Estetiği
Eksikliği, yaşanmışlığı ve doğallığı kabul etme anlayışıdır. Kırılan bir porselenin çatlaklarının altın tozuyla birleştirilerek eskisinden daha kıymetli hale getirildiği **Kintsugi (金継ぎ)** sanatı bu felsefenin somut halidir. Kintsugi, kusurları gizlemek yerine onları tarihin ve direncin bir nişanesi olarak onurlandırır.
> *"Kusursuz olan hiçbir şey büyümez; eksiklik, gelişimin ve güzelliğin başladığı yerdir."* — **Japon Estetik Anlayışı**

### 3. Ikigai (生き甲斐) — Varoluş Sebebi
Sabah yataktan kalkma nedeninizdir. **Sevdiğiniz şey**, **iyi olduğunuz şey**, **dünyanın ihtiyacı olan şey** ve **size kazanç sağlayan şeyin** kesişim kümesidir.

### 4. Bushido (武士道) — Savaşçının Yolu
Samurayların yedi temel erdem üzerine kurulu ahlak yasasıdır: **Gi** (Dürüstlük ve Adalet), **Yū** (Cesaret), **Jin** (Merhamet), **Rei** (Nezaket), **Makoto** (Sözünde Durma / Hakikat), **Meiyo** (Onur) ve **Chūgi** (Sadakat). Modern Japon iş ahlakının ve kriz anlarındaki sarsılmaz soğukkanlılığın temelini oluşturur.
> *"Kılıcını kınında tutabilen savaşçı, onu en iyi kullanandır."* — **Miyamoto Musashi, Beş Çember Kitabı**

### 5. Omotenashi (おもてなし) — Karşılıksız Misafirperverlik
Misafirin ihtiyacını henüz o dile getirmeden sezmek ve hiçbir karşılık beklemeden en kusursuz hizmeti sunma kültürüdür. Çay seremonisi (**Sadō - 茶道**) bu anlayışın zirvesidir.

### 6. Honne ve Tatemae (本音 ve 建前)
* **Honne (本音):** Kişinin iç dünyasındaki gerçek duyguları, arzuları ve düşünceleri.
* **Tatemae (建前):** Toplumsal uyumu (**Wa - 和**) ve huzuru korumak için dışarıya sergilenen kibar ve ölçülü tutum.

👉 Genişletilmiş inceleme: [Felsefi Kavramlar](06-japon-kulturu-ve-felsefesi/felsefi-kavramlar.md) • [Türk ve Japon Kültür Ortaklıkları](06-japon-kulturu-ve-felsefesi/turk-ve-japon-kultur-ortakliklari.md) • [Japon Geleneksel Sanatları](08-edebiyat-ve-sinema/japon-geleneksel-sanatlari.md)

---

## 🕌 Tarihsel Köprü ve Risale-i Nur Perspektifinden Japonya Tahlili

![Türk-Japon Kültür ve Tarih Köprüsü — Çay, Kalem, Kintsugi ve Ertuğrul Fırkateyni](assets/medeniyet-koprusu.jpg)

19. yüzyılın sonunda **Ertuğrul Fırkateyni**'nin (1890) Kushimoto açıklarında batmasının ardından Japon halkının gösterdiği eşsiz vefa ve **Abdürreşid İbrahim**'in Japonya seyahatleriyle (1909) derinleşen Türk-Japon dostluğu, Osmanlı ve İslam düşünce dünyasında büyük yankı uyandırmıştır.

Bediüzzaman Said Nursî, **Münazarat**, **Hutbe-i Şamiye**, **Mektubat**, **Lem'alar**, **Tarihçe-i Hayat** ve **Emirdağ Lahikası** gibi eserlerinde Japonya'yı sıradan bir Uzak Doğu ülkesi olarak değil; İslam dünyasının modernleşme krizine ışık tutan sosyolojik bir model ve manevi bir potansiyel olarak tahlil eder.

### 1. Batı'nın Tekniğini Alıp Milli Kültürünü Koruma Modeli
Said Nursî, Osmanlı ve İslam dünyasının geri kalmışlıktan kurtulması için Avrupa ile kurulacak ilişkinin sınırlarını çizerken Japonya'yı somut bir başarı örneği olarak gösterir. Ona göre Batı'nın sadece ilim, fen ve sanayisini almak gerekir; ahlakını ve yaşam tarzını taklit etmek medeniyet intiharıdır. Japonlar, kendi örf ve adetlerini koruyarak Avrupa'nın tekniğini almış ve kısa sürede devleşmiştir.

> *"Avrupa iki kısımdır: Birisi, İseviyet'in hakiki dininden aldığı feyiz ile hayat-ı içtimaiye-i beşeriyeye nâfi san'atları ve adalet ve hakkaniyete hizmet eden fünunları takip eden bu birinci Avrupa'ya ittiba etmiyoruz; belki onlardan istifade ediyoruz... Japonlar gibi, kendi milliyetlerini muhafaza etmek şartıyla medeniyetin mehasinini (güzelliklerini) aldılar, terakki ettiler."*
> — **Bediüzzaman Said Nursî, Lem'alar (On Yedinci Lem'a) & Tarihçe-i Hayat Meali**

### 2. Yüksek Ahlaki Seciyeler ve "İslamiyet'e Yatkınlık"
Said Nursî, Japonların fıtratındaki dürüstlük, çalışkanlık, vazife sadakati, fedakarlık ve temizlik gibi vasıfların doğrudan "İslam ahlakının gerekleri" olduğunu vurgular. Ona göre Japonlar kendi mevcut inanç sistemlerinin (Şintoizm/Budizm) modern akıl karşısında yetersiz kaldığını görmekte ve hakiki bir din arayışı içinde bulunmaktadırlar. Eğer İslamiyet'in hakikatleri onlara bozulmamış ve güzel bir şekilde sunulursa, Japonya'nın İslamiyet'i kabul edebileceğine dair kuvvetli bir ümit besler.

> *"İslâmiyet'in hakikati ve kemâlâtı, Japonlar gibi ahlâk-ı hamîde sahibi bir millete gösterilse, fevc fevc (kitleler halinde) İslâmiyet'e gireceklerine kat'î emareler vardır. Çünkü onların fıtratları ve yüksek ahlâkları İslâmiyet'e pek yakındır."*
> — **Bediüzzaman Said Nursî, Münazarat & Hutbe-i Şamiye Çizgisi**

### 3. General Nogi Örneği: Vazife Sadakati ve "Fenâ fi'l-İhvan"
**Mektubat** (Yirmi Dokuzuncu Mektup) ve **Tarihçe-i Hayat**'ta, 1904-1905 Rus-Japon Savaşı'nın ünlü Japon başkumandanı **General Maresuke Nogi**'nin ibretlik hayatına atıf yapılır. Port Arthur kuşatmasında iki oğlunu kaybetmesine rağmen gözyaşlarını içine akıtıp vatan vazifesini her şeyin üstünde tutması, zaferden sonra gururlanmak yerine binlerce şehit ailesinin acısını paylaşması ve İmparator Meiji'nin vefatından sonra sergilediği mutlak sadakat; Said Nursî tarafından yüksek bir seciye ve fedakarlık numunesi olarak değerlendirilir.

> *"Japon başkumandanı gibi, milletinin menfaati ve vazife-i vataniyesi uğrunda en kıymettar evlatlarını feda edip şahsi hissiyatını susturan bir haslet; İslâm ahlâkındaki 'fenâ fi'l-ihvan' (kardeşlerinin ve milletinin şahs-ı manevisinde erimek) düsturunun beşerî bir yansımasıdır."*
> — **Mektubat & Tarihçe-i Hayat Değerlendirmeleri Özeti**

### 4. II. Dünya Savaşı Sonrası Japonya ve Manevi Uyanış
**Emirdağ Lahikası**'nda yer alan mektuplarda, II. Dünya Savaşı'nın yıkımından çıkan Japonya'da materyalist felsefenin iflas ettiği ve Japon aydınları arasında İslamiyet'e karşı ciddi bir alakanın başladığı belirtilir. Tokyo'da kurulan İslam cemiyetleri ve Risale-i Nur külliyatının Japonya'ya gönderilme teşebbüsleri, Said Nursî tarafından *"Asya'nın ve âlem-i İslâm'ın istikbali adına büyük bir müjde"* olarak karşılanmıştır.

> *"Japonya'da İslâmiyet'in intişarına (yayılmasına) ve Risale-i Nur'un oraya gitmesine dair haberler, bu memleketin ve Asya'nın manevi fethinin yaklaştığına bir işarettir."*
> — **Bediüzzaman Said Nursî, Emirdağ Lahikası**

👉 Ayrıntılı tarihsel incelemeler: [Ertuğrul Fırkateyni ve Tarihsel Dostluk](07-turk-japon-tarihi-ve-risale/ertugrul-firkateyni-ve-tarihsel-dostluk.md) • [Abdürreşid İbrahim ve Tokyo Camii](07-turk-japon-tarihi-ve-risale/abdurresid-ibrahim-ve-tokyo-camii.md) • [Risale-i Nur Perspektifinden Japonya](07-turk-japon-tarihi-ve-risale/risale-i-nur-perspektifinden-japonya.md)

---

## 🕰️ Türk-Japon Tarihsel Kronoloji Özeti (1887 – Günümüz)

| Yıl | Dönüm Noktası | Önemi |
| :---: | :--- | :--- |
| **1887** | Prens Komatsu'nun İstanbul Ziyareti | İlk resmi Osmanlı–Japon hanedan teması |
| **1890** | Ertuğrul Fırkateyni Faciası (16 Eylül) | Kushimoto halkının kurtarma destanı; dostluğun doğuşu |
| **1892** | Yamada Torajirō'nun İstanbul'a Gelişi | İlk sivil kültür/ticaret elçiliği (~20 yıllık İstanbul ikameti) |
| **1909** | Abdürreşid İbrahim & Ömer Yamaoka | *Âlem-i İslâm* seyahati ve bilinen ilk Japon hacı |
| **1935–1938** | Kobe Camii & İlk Tokyo Camii | Japonya'da kalıcı İslam ve Türk-Tatar kültür kurumları |
| **1985** | Tahran Tahliyesi (19 Mart) | THY uçağının **215 Japon vatandaşını** kurtararak Ertuğrul vefasını ödemesi |
| **2000** | Yeni Tokyo Camii ve Kültür Merkezi | Klasik Osmanlı mimarisinde yeniden inşa ve kültür buluşma noktası |
| **1999–2024** | Deprem Dayanışmaları ve 100. Yıl | Marmara, Tōhoku ve Kahramanmaraş afetlerinde karşılıklı yardım; diplomatik 100. yıl |

👉 Kilit şahsiyetlerin biyografileri: [Kronoloji ve Biyografiler](07-turk-japon-tarihi-ve-risale/kronoloji-ve-biyografiler.md)

---

## 📜 Japon Edebiyatı, Düşüncesi ve Tarihinden Seçme Alıntılar

> *"Eski bir gölet / Bir kurbağa atlar / Suyun sesi."*
> — **Matsuo Bashō** *(Haiku şiirinin zirvesi; doğadaki anlık sessizliği ve farkındalığı anlatır.)*

> *"Bir insanın gerçek karakteri, kimse bakmadığında ne yaptığıyla değil; bir kriz anında başkalarına nasıl davrandığıyla ölçülür."*
> — **Nitobe Inazō, Bushido: Japonya'nın Ruhu**

> *"Tek bir vuruşta ustalaşmak için on bin kez pratik yapmaktan korkmayın."*
> — **Japon Atasözü**

> *"Düşmek ayıp değildir; ayağa kalkmamak ayıptır. Yedi kez düş, sekiz kez kalk (Nanakorobi yaoki - 七転び八起き)."*
> — **Japon Atasözü**

> *"Japonlar söz verdiklerinde yazılı senede ihtiyaç duymazlar; verdikleri söz onların onurudur."*
> — **Abdürreşid İbrahim, Âlem-i İslâm ve Japonya'da İntişar-ı İslâmiyet (1910)**

---

## 🙇‍♂️ Japonya'da Toplumsal Uyum (Wa), Yaşam ve Gıda Etiketi Rehberi

* **Selamlaşma (Ojigi - お辞儀):** Tokalaşmak yerine eğilerek selam verilir. Eğilme açısı (15° Eshaku, 30° Keirei, 45° Saikeirei) karşınızdaki kişinin statüsüne ve durumun ciddiyetine göre artar.
* **Ayakkabı Çıkarma:** Evlere, tapınaklara, geleneksel restoranlara ve bazı okullara girerken ayakkabılar mutlaka girişteki **Genkan (玄関)** bölümünde çıkarılır ve burnu kapıya bakacak şekilde düzgünce yerleştirilir.
* **Yemek Kültürü:** Yemek çubuklarını (**Hashi - 箸**) pirinç kasesine dik olarak saplamak (Tsukitate-bashi) cenaze ritüellerini çağrıştırdığı için kesinlikle yapılmaz. Yemekten önce *"Itadakimasu"*, sonra *"Gochisōsama deshita"* denir.
* **Toplu Taşıma ve Sessizlik:** Tren ve metrolarda telefonla konuşulmaz, sesli müzik dinlenmez ve sıraya girme kurallarına mutlak riayet edilir.
* **Gıda Etiketi Okuma (Helal / Vejetaryen Dikkat Kanjileri):** Paketlerde **豚肉 / 豚脂** (domuz eti/yağı), **ラード** (domuz iç yağı), **動物性油脂** (hayvansal yağ), **ゼラチン** (jelatin), **みりん** (tatlı pirinç şarabı) ve **酒精** (alkol) ibarelerini kontrol edin; **植物性** (bitkisel kaynaklı) güvenli işarettir.

👉 Kapsamlı yaşam rehberleri: [Toplumsal Uyum ve Görgü Kuralları](06-japon-kulturu-ve-felsefesi/gorgu-kurallari-ve-wa.md) • [Japonya'da Yaşam, Seyahat ve Gıda Etiketi](06-japon-kulturu-ve-felsefesi/japonyada-yasam-ve-seyahat-rehberi.md)

---

## 📂 Depo Mimarisi ve Genişletilmiş Modül Haritası

```text
Turkce-Japonca-Dil-ve-Medeniyet-Koprusu/
├── 01-alfabe-hiragana-katakana/        # Hiragana, Katakana, Pitch Accent ve çözümlü alıştırmalar
├── 02-temel-gramer-ve-edatlar/         # Edatlar, fiiller, sıfatlar, sayaçlar, N4-N3 kalıplar, Keigo
├── 03-kanji-mimarisi/                  # 214 Kangxi radikali, N5 (108) & N4 (166) Kanji, N4→N1 yol haritası
├── 04-kelime-ve-anki-desteleri/        # N5 kelimeler, kalıplar, Yojijukugo, yansıma kelimeler ve 6 Anki CSV
├── 05-dinleme-ve-okuma/                # N5→N2 seviyeli 7 okuma metni, NHK Easy ve podcast rehberi
├── 06-japon-kulturu-ve-felsefesi/      # Felsefi kavramlar, Wa, kültür ortaklıkları ve yaşam/seyahat rehberi
├── 07-turk-japon-tarihi-ve-risale/     # Ertuğrul, Abdürreşid İbrahim, Risale-i Nur, kronoloji & biyografiler
├── 08-edebiyat-ve-sinema/              # Haiku antolojisi, edebiyat, sinema/anime ve geleneksel sanatlar
├── assets/                             # README kapak ve medeniyet köprüsü görselleri
├── scripts/                            # Sıfır bağımlılıklı Python CLI çalışma ve doğrulama araçları
├── CONTRIBUTING.md                     # Açık kaynak katkı rehberi ve standartlar
├── KAYNAKLAR.md                        # Ücretsiz araçlar, sözlükler, JLPT Türkiye bilgisi ve kitap listesi
├── LICENSE                             # MIT Lisansı
└── README.md                           # Ana proje dokümantasyonu
```

| Modül | Alt Belgeler ve İçerik Odağı | Başlangıç |
| :--- | :--- | :--- |
| **01. Alfabe & Telaffuz** | [Hiragana](01-alfabe-hiragana-katakana/hiragana-rehberi.md) • [Katakana](01-alfabe-hiragana-katakana/katakana-rehberi.md) • [Pitch Accent](01-alfabe-hiragana-katakana/telaffuz-ve-vurgu-pitch-accent.md) • [Alıştırmalar](01-alfabe-hiragana-katakana/alistirmalar-ve-yazim-calismasi.md) | [Modül 01](01-alfabe-hiragana-katakana/README.md) |
| **02. Gramer & Sayaçlar** | [Edatlar](02-temel-gramer-ve-edatlar/edatlar-joshi-karsilastirmali.md) • [Fiiller](02-temel-gramer-ve-edatlar/fiil-gruplari-ve-cekimler.md) • [Sıfatlar](02-temel-gramer-ve-edatlar/sifatlar-ve-cumle-yapilari.md) • [Sayaçlar](02-temel-gramer-ve-edatlar/sayaclar-josushi-ve-zaman.md) • [N4–N3 Kalıplar](02-temel-gramer-ve-edatlar/jlpt-n4-n3-gramer-kaliplari.md) • [Keigo](02-temel-gramer-ve-edatlar/keigo-saygi-dili.md) | [Modül 02](02-temel-gramer-ve-edatlar/README.md) |
| **03. Kanji Mimarisi** | [214 Radikal](03-kanji-mimarisi/radikaller-rehberi.md) • [N5 Kanji (108)](03-kanji-mimarisi/jlpt-n5-kanji-listesi.md) • [N4 Kanji (166)](03-kanji-mimarisi/jlpt-n4-kanji-listesi.md) • [N4→N1 Strateji](03-kanji-mimarisi/jlpt-n4-n1-yol-haritasi.md) | [Modül 03](03-kanji-mimarisi/README.md) |
| **04. Kelime & Anki** | [N5 Kelimeler](04-kelime-ve-anki-desteleri/temel-kelimeler-n5.md) • [Günlük Kalıplar](04-kelime-ve-anki-desteleri/gunluk-konusma-kaliplari.md) • [Yojijukugo & Atasözleri](04-kelime-ve-anki-desteleri/yojijukugo-ve-atasozleri.md) • [Yansıma Kelimeler](04-kelime-ve-anki-desteleri/onomatopoeia-yansima-kelimeler.md) • [6 CSV Deste](04-kelime-ve-anki-desteleri/anki-desteleri/) | [Modül 04](04-kelime-ve-anki-desteleri/README.md) |
| **05. Dinleme & Okuma** | [N5–N3 Okuma Metinleri](05-dinleme-ve-okuma/seviyeli-okuma-metinleri.md) • [N3–N2 İleri Metinler](05-dinleme-ve-okuma/ileri-okuma-metinleri-n3-n2.md) • [Podcast & NHK Rehberi](05-dinleme-ve-okuma/dinleme-podcast-ve-nhk-rehberi.md) | [Modül 05](05-dinleme-ve-okuma/README.md) |
| **06. Kültür & Yaşam** | [Felsefi Kavramlar](06-japon-kulturu-ve-felsefesi/felsefi-kavramlar.md) • [Görgü & Wa](06-japon-kulturu-ve-felsefesi/gorgu-kurallari-ve-wa.md) • [Kültür Ortaklıkları](06-japon-kulturu-ve-felsefesi/turk-ve-japon-kultur-ortakliklari.md) • [Yaşam & Seyahat](06-japon-kulturu-ve-felsefesi/japonyada-yasam-ve-seyahat-rehberi.md) | [Modül 06](06-japon-kulturu-ve-felsefesi/README.md) |
| **07. Tarih & Risale** | [Ertuğrul Fırkateyni](07-turk-japon-tarihi-ve-risale/ertugrul-firkateyni-ve-tarihsel-dostluk.md) • [Abdürreşid İbrahim & Tokyo Camii](07-turk-japon-tarihi-ve-risale/abdurresid-ibrahim-ve-tokyo-camii.md) • [Risale-i Nur Tahlili](07-turk-japon-tarihi-ve-risale/risale-i-nur-perspektifinden-japonya.md) • [Kronoloji & Biyografiler](07-turk-japon-tarihi-ve-risale/kronoloji-ve-biyografiler.md) | [Modül 07](07-turk-japon-tarihi-ve-risale/README.md) |
| **08. Edebiyat & Sanat** | [Haiku Antolojisi](08-edebiyat-ve-sinema/haiku-antolojisi-ve-siir.md) • [Klasik & Modern Edebiyat](08-edebiyat-ve-sinema/klasik-ve-modern-edebiyat.md) • [Sinema & Anime](08-edebiyat-ve-sinema/sinema-ve-anime-okumalari.md) • [Geleneksel Sanatlar](08-edebiyat-ve-sinema/japon-geleneksel-sanatlari.md) | [Modül 08](08-edebiyat-ve-sinema/README.md) |

---

## 💻 Terminal Çalışma Aracı (CLI Quiz & Arama)

Harici hiçbir paket kurmadan (`Python 3.8+` standart kütüphanesiyle) doğrudan terminal üzerinden **6 Anki CSV destesiyle** test, flashcard ve kelime araması yapabilirsiniz:

```bash
# Mevcut desteleri ve kart sayılarını listele
python scripts/calisma_araci.py --list

# Tüm depo, modül, belge ve kart istatistiklerini görüntüle
python scripts/calisma_araci.py --stats

# N4 Kanji veya Yojijukugo destesiyle 10 soruluk çoktan seçmeli test başlat
python scripts/calisma_araci.py --deck n4kanji --count 10 --mode quiz
python scripts/calisma_araci.py --deck deyimler --count 10 --mode quiz

# Tüm 6 destede anlık Japonca / Romaji / Türkçe arama yap
python scripts/calisma_araci.py --search 茶
python scripts/calisma_araci.py --search sabir

# Günlük kalıplar destesiyle flashcard çalış (Türkçeden Japoncaya)
python scripts/calisma_araci.py --deck kaliplar --mode flashcard --direction tr-jp

# Örnek 5 kartı etkileşimsiz yazdır
python scripts/calisma_araci.py --deck kelimeler --sample 5
```

---

## 🛠️ Önerilen Araçlar, Sözlükler ve Okuma Listesi

| Kategori | Araç / Kaynak | Kullanım Amacı |
| :--- | :--- | :--- |
| **Kelime & Kanji** | [Anki](https://apps.ankiweb.net/) | Aralıklı tekrar sistemi (SRS / FSRS) ile kalıcı hafıza |
| **Sözlük** | [Jisho.org](https://jisho.org/) | Radikal, çizim ve JLPT seviyesine göre Kanji/kelime arama |
| **Vurgu (Pitch)** | [OJAD](https://www.gavo.t.u-tokyo.ac.jp/ojad/) / [Forvo](https://forvo.com/languages/ja/) | Kelime ve fiil çekimlerinde doğal Tokyo perde vurgusu |
| **Gramer** | [Tae Kim's Guide](https://guidetojapanese.org/learn/) / [IMABI](https://imabi.org/) | Yapısal ve mantık temelli dil bilgisi |
| **Okuma** | [NHK News Web Easy](https://www3.nhk.or.jp/news/easy/) / [Tadoku](https://tadoku.org/japanese/free-books/) | Furigana destekli güncel haberler ve ücretsiz seviyeli kitaplar |
| **Tarayıcı Eklentisi** | [Yomitan](https://yomitan.wiki/) & [ASBPlayer](https://github.com/killergerbah/asbplayer) | Web ve videolarda tek tıkla sözlük + Anki kartı üretimi |
| **Kültür & Felsefe** | *Bushido* (Nitobe Inazō) / *Gölgeye Övgü* (Tanizaki) | Japon ruhunu ve estetiğini anlamak için temel eserler |
| **Tarih & Medeniyet** | *Âlem-i İslâm* (Abdürreşid İbrahim) / *Risale-i Nur Külliyatı* | Türk-Japon manevi temasını ve sosyolojik analizleri okumak için |

👉 Kapsamlı araç, kitap ve **Türkiye'de JLPT sınav merkezleri** rehberi için: [KAYNAKLAR.md](KAYNAKLAR.md)

---

## ❓ Sık Sorulan Sorular (SSS)

<details>
<summary>1. Türkçe bilmek gerçekten Japonca öğrenmeyi kolaylaştırır mı?</summary>

Evet. Cümle dizilimi (**Özne + Nesne + Yüklem**), sondan eklemeli morfoloji, hal eklerinin karşılığı olan edatlar ve tamlayan-tamlanan sırası Türkçeyle neredeyse birebir örtüşür. Hint-Avrupa dili konuşanların yıllarca zorlandığı sıfat-fiil (relative clause) sıralaması bir Türk için tamamen doğaldır.

</details>

<details>
<summary>2. Romaji'yi ne zaman bırakmalıyım?</summary>

İlk 1–2 hafta içinde [Hiragana](01-alfabe-hiragana-katakana/hiragana-rehberi.md) ve [Katakana](01-alfabe-hiragana-katakana/katakana-rehberi.md) karakterlerini öğrendikten hemen sonra bırakmalısınız. Romaji ile devam etmek uzun ünlüleri (`お / おう`), ikiz ünsüzleri (`っ`) ve Japonca ritmi doğru algılamanızı engeller.

</details>

<details>
<summary>3. 2.136 Kanjiyi tek tek resim gibi mi ezberlemeliyim?</summary>

Hayır. Önce [214 Kangxi Radikali](03-kanji-mimarisi/radikaller-rehberi.md) ile yapı taşlarını tanıyın, ardından kelimeler içinde (*N5 108 → N4 166* şeklinde) ilerleyin. Jōyō Kanjilerin yaklaşık %80'i bir anlam radikali + bir ses bileşeninden oluştuğu için bir süre sonra yeni Kanjilerin okunuşunu ve anlamını tahmin etmeye başlarsınız.

</details>

<details>
<summary>4. Anki CSV destelerini programa nasıl yüklerim?</summary>

[Anki](https://apps.ankiweb.net/) uygulamasında **Dosya → İçe Aktar** diyerek `04-kelime-ve-anki-desteleri/anki-desteleri/` klasöründeki istediğiniz `.csv` dosyasını seçin, ayırıcıyı **Virgül (Comma)** yapın ve 6 sütunu (`Japonca, Okunus, Romaji, Turkce, Ornek, Etiket`) eşleştirin. Detaylı adımlar [Modül 04 README](04-kelime-ve-anki-desteleri/README.md) içindedir.

</details>

<details>
<summary>5. Sadece anime izleyerek Japonca öğrenilir mi?</summary>

Anime dinleme kulağını ve kelime aşinalığını geliştirir; ancak günlük hayatta kullanılmayan abartılı zamirler (`お前`, `てめえ`, `俺`) ve kurgusal son ekler içerir. Doğal konuşma için mutlaka *Slice of Life* yapımları, podcastler ([Modül 05](05-dinleme-ve-okuma/dinleme-podcast-ve-nhk-rehberi.md)) ve standart gramerle dengelenmelidir.

</details>

<details>
<summary>6. Türkiye'de JLPT sınavına nerede ve ne zaman girilir?</summary>

JLPT sınavları Türkiye'de genellikle yılda iki kez (**Temmuz** ve **Aralık** aylarında) **Ankara** ve **İstanbul** merkezlerinde yapılmaktadır. Güncel başvuru tarihleri ve ücretler için [KAYNAKLAR.md](KAYNAKLAR.md) içindeki resmi JLPT ve Türk-Japon Vakfı bağlantılarını takip edebilirsiniz.

</details>

<details>
<summary>7. Japonya'da helal veya vejetaryen gıda bulmak zor mu?</summary>

Büyük şehirlerde (Tokyo, Osaka, Kyoto) helal ve vegan seçenekler hızla artmıştır; ayrıca marketlerdeki paketli gıdalarda `豚肉` (domuz), `動物性油脂` (hayvansal yağ), `ゼラチン` (jelatin) ve `酒精` (alkol) Kanjilerini tanıyarak güvenle alışveriş yapabilirsiniz. Ayrıntılar [Yaşam ve Seyahat Rehberi](06-japon-kulturu-ve-felsefesi/japonyada-yasam-ve-seyahat-rehberi.md) dosyasındadır.

</details>

<details>
<summary>8. Bu depoya nasıl katkıda bulunabilirim?</summary>

Yeni okuma metinleri, N3–N2 Kanji listeleri, Anki kartları veya tarihsel/kültürel incelemeler ekleyebilirsiniz. Katkı kuralları ve otomatik doğrulama (`python scripts/validate_repo.py`) adımları için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına göz atın.

</details>

---

## 🤝 Katkıda Bulunma ve Lisans

Bu depo, Türkçe konuşan topluluk için açık kaynaklı bir bilgi ve kültür köprüsü olarak tasarlanmıştır. Yeni gramer notları eklemek, Kanji tabloları oluşturmak, tarihsel/kültürel incelemeler yazmak veya kaynak önermek için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasını inceleyebilirsiniz:

1. Depoyu **Fork** edin.
2. Yeni bir dal (Branch) oluşturun (`git checkout -b feat/yeni-icerik-ekleme`).
3. Değişikliklerinizi `python scripts/validate_repo.py` ile doğrulayın ve açıklayıcı mesajlarla işleyin (`git commit -m "feat: edatlar tablosu genisletildi"`).
4. **Pull Request (PR)** gönderin.

### 📄 Lisans
Bu proje [MIT Lisansı](LICENSE) altında lisanslanmıştır. Eğitim, araştırma ve kişisel gelişim amacıyla özgürce kullanabilir, dağıtabilir ve geliştirebilirsiniz.

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>🇹🇷🇯🇵 Türkçe-Japonca Dil ve Medeniyet Köprüsü (Turkce-Japonca-Dil-ve-Medeniyet-Koprusu) — KÜLTÜR &amp; ARAŞTIRMA</h3>

<p>
  <i>Kültür, tarih ve düşünce mirasını teknolojiyle buluşturan araştırma projesi.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/Turkce-Japonca-Dil-ve-Medeniyet-Koprusu#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-K%C3%9CLT%C3%9CR%20%26%20ARA%C5%9ETIRMA-C8102E?style=for-the-badge" alt="PROJECT FOCUS: KÜLTÜR & ARAŞTIRMA" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/Turkce-Japonca-Dil-ve-Medeniyet-Koprusu#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
