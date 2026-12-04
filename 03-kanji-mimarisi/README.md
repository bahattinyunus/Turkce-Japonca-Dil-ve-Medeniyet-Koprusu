# 漢字 Modül 03: Kanji Mimarisi ve Öğrenme Sistemi

> *"Kanjiyi rastgele çizgiler yığını gibi ezberlemek, kelimeleri harf harf değil piksel piksel ezberlemeye benzer. Radikalleri öğrendiğiniz gün, her Kanji anlamlı bir hikâyeye dönüşür."*

Bu modül; Kanji karakterlerinin yapısal mantığını, **214 temel Kangxi radikalini**, JLPT N5 için ilk **103 temel Kanjiyi** ve N4'ten N1'e (2.136 Jōyō Kanji) uzanan mühendislik yaklaşımını içerir.

---

## 📂 Modül İçeriği

| Dosya | Kapsam |
| :--- | :--- |
| [radikaller-rehberi.md](radikaller-rehberi.md) | 7 radikal pozisyonu, varyantlar ve **1'den 214'e tam Kangxi Radikal Tablosu** |
| [jlpt-n5-kanji-listesi.md](jlpt-n5-kanji-listesi.md) | Tematik gruplanmış 108 temel N5 Kanji (On'yomi, Kun'yomi, radikal ipucu, örnek kelimeler) |
| [jlpt-n4-kanji-listesi.md](jlpt-n4-kanji-listesi.md) | Tematik gruplanmış 166 temel N4 Kanji (seyahat, iletişim, toplum, doğa, düşünce) |
| [jlpt-n4-n1-yol-haritasi.md](jlpt-n4-n1-yol-haritasi.md) | N4→N1 sayısal hedefler, sesbilimsel aileler (Keisei) ve sık karıştırılan Kanjiler |

---

## 1. Rikusho (六書): Kanjilerin 6 Oluşum Kategorisi

Kanji karakterleri tarihi olarak 6 ana yolla oluşmuştur. Bunu bilmek yeni gördüğünüz bir Kanjinin anlamını ve hatta okunuşunu tahmin etmenizi sağlar:

| Kategori | Japonca | Açıklama | Örnekler |
| :--- | :--- | :--- | :--- |
| **1. Piktogram (Resim)** | 象形文字 (*Shōkei*) | Somut nesnelerin stilize çizimleri. | 山 *(dağ)*, 川 *(nehir)*, 日 *(güneş)*, 木 *(ağaç)* |
| **2. İdeogram (İşaret)** | 指事文字 (*Shiji*) | Soyut yön ve sayı kavramları. | 一・二・三 *(1,2,3)*, 上 *(yukarı)*, 下 *(aşağı)*, 本 *(kök)* |
| **3. Bileşik Anlam** | 会意文字 (*Kaii*) | İki anlamlı parçanın birleşip yeni anlam üretmesi. | **休** = 亻*(insan)* + 木*(ağaç)* → *dinlenmek*<br>**明** = 日*(güneş)* + 月*(ay)* → *aydınlık* |
| **4. Ses-Anlam Bileşiği** | 形声文字 (*Keisei*) | **Jōyō Kanjilerin ~%80'ini oluşturur!** Bir parça **anlamı**, diğer parça **On'yomi sesini** verir. | **青** *(sei)* kökünden:<br>**晴** (*sei* = açık hava, 日 anlam)<br>**清** (*sei* = temiz, 氵 su)<br>**静** (*sei* = sessiz) |
| **5. Anlam Genişlemesi** | 転注文字 (*Tenchū*) | Mevcut bir Kanjinin ilişkili başka bir anlama genişlemesi. | 楽 *(müzik → keyif/rahat)* |
| **6. Ses Ödünçleme** | 仮借文字 (*Kasha*) | Sadece ses benzerliğiyle başka kelimeler için ödünç alınan Kanjiler (ateji dahil). | 亜米利加 *(Amerika)*, 珈琲 *(kahve)* |

---

## 2. On'yomi (音読み) vs Kun'yomi (訓読み) Mantığı

Her Kanjinin genelde iki tür okunuşu vardır (sözlüklerde On'yomi **Katakana**, Kun'yomi **Hiragana** yazılır):

* **On'yomi (Çin Kökenli Okunuş):** M.S. 5–9. yüzyıllarda Çin hanedanlıklarından alınan okunuşlardır.
  * **Ne zaman kullanılır?** Genellikle **iki veya daha fazla Kanjinin yan yana geldiği bileşik kelimelerde (Jukugo - 熟語)**:
    * 日 (`ニチ / ジツ`) + 本 (`ホン`) = **日本** (*Nihon / Nippon* — Japonya)
    * 学 (`ガク`) + 生 (`セイ`) = **学生** (*gakusei* — öğrenci)
* **Kun'yomi (Öz Japonca Okunuş):** Japonların kendi yerli kelimelerini bu karakterlere eşleştirmesiyle doğmuştur.
  * **Ne zaman kullanılır?** Genellikle **tek başına duran Kanjilerde** veya **arkasında Hiragana çekim eki (Okurigana)** bulunan fiil/sıfatlarda:
    * 山 (`やま`) = **山** (*yama* — dağ)
    * 食 (`た.べる`) = **食べる** (*taberu* — yemek yemek)

> [!TIP]
> **İstisnalar da vardır!** Örneğin `手紙` (*tegami* = mektup) veya `場所` (*basho* = yer) gibi bazı sık kullanılan bileşik kelimeler Kun+Kun okunur. Bu yüzden **izole Kanji ezberlemek yerine, Kanjileri gerçek kelimeler (örnek bileşikler) içinde öğrenmek** en verimli yöntemdir.

---

👉 İlk olarak Kanjilerin yapı taşlarını inceleyin: [214 Radikal Rehberi](radikaller-rehberi.md)
