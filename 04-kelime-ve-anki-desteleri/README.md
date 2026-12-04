# 🧠 Modül 04: Kelime Hazinesi, Günlük Kalıplar ve Anki Desteleri

> *"Tekrar, hafızanın anasıdır; ama **aralıklı tekrar (SRS)**, unutma eğrisini yenmenin mühendisliğidir."*

Bu modül; JLPT N5 temel kelime hazinesini, günlük yaşam ve iş hayatı konuşma kalıplarını ve doğrudan **Anki** programına aktarabileceğiniz veya terminal üzerinden çalışabileceğiniz **400+ kartlık hazır CSV destelerini** içerir.

---

## 📂 Modül İçeriği

| Dosya | Açıklama |
| :--- | :--- |
| [temel-kelimeler-n5.md](temel-kelimeler-n5.md) | Kategorize edilmiş 180+ temel N5 kelimesi (Kanji, Kana, Romaji, Türkçe ve örnekler) |
| [gunluk-konusma-kaliplari.md](gunluk-konusma-kaliplari.md) | Selamlaşma, nezaket, restoran, alışveriş, ulaşım, acil durum ve kültürel kalıplar |
| [anki-desteleri/01-hiragana-katakana.csv](anki-desteleri/01-hiragana-katakana.csv) | 92 kartlık temel Hiragana & Katakana destesi |
| [anki-desteleri/02-n5-temel-kanji.csv](anki-desteleri/02-n5-temel-kanji.csv) | 106 kartlık JLPT N5 Kanji destesi |
| [anki-desteleri/03-n5-temel-kelimeler.csv](anki-desteleri/03-n5-temel-kelimeler.csv) | 150+ kartlık örnek cümleli N5 temel kelime destesi |
| [anki-desteleri/04-gunluk-kaliplar-ve-edatlar.csv](anki-desteleri/04-gunluk-kaliplar-ve-edatlar.csv) | 60+ kartlık temel edatlar ve günlük konuşma kalıpları destesi |

---

## 📥 Anki'ye CSV İçe Aktarma Rehberi

1. [Anki](https://apps.ankiweb.net/) masaüstü uygulamasını açın ve yeni bir deste oluşturun (örneğin `Turkce-Japonca::N5 Kelimeler`).
2. Üst menüden **Dosya → İçe Aktar (`File → Import`)** seçeneğini tıklayın ve `anki-desteleri/` klasöründen istediğiniz `.csv` dosyasını seçin.
3. İçe aktarma ayarlarında:
   * **Alan Ayırıcısı (Field separator):** Virgül (`Comma`)
   * **İlk satırı başlık olarak atla / İçe aktarırken kontrol et:** Başlık satırını (`Japonca,Okunus,Romaji,Turkce,Ornek,Etiket`) içe aktarmamak için dosya ilk satırını kart olarak almayın veya sildikten sonra devam edin.
   * **HTML'ye izin ver:** İsteğe bağlı.
4. Alan eşleştirmesi yapın (yeni bir "Not Türü" oluşturarak 6 alan ekleyebilirsiniz: `Japonca`, `Okunus`, `Romaji`, `Turkce`, `Ornek`, `Etiket` — 6. sütunu doğrudan **Etiketler / Tags** alanına bağlayabilirsiniz).
5. **FSRS Algoritmasını Açın:** Anki **Deste Ayarları → FSRS → Etkinleştir** seçeneğini açmanız önerilir; FSRS klasik SM-2 algoritmasına göre %20–30 daha az tekrarla aynı kalıcılığı sağlar.

---

## 🔍 Sentence Mining (Cümle Madenciliği) Nedir?

Kelimeleri tek başına ezberlemek yerine **gerçek bir cümlenin içinde** (`i+1`: sadece 1 bilinmeyen kelime içeren cümle) kart haline getirmeye *Sentence Mining* denir:
* **Ön Yüz (Front):** `昨日、図書館で日本語の本を読みました。` (Bilinmeyen kelime: `図書館`)
* **Arka Yüz (Back):** `としょかん (toshokan) — Kütüphane`

Bu yöntem kelimenin hangi edatla (`で`) ve hangi fiille (`読む`) kullanıldığını otomatik olarak öğretir.

---

## 💻 Terminalden Hızlı Çalışma

Anki kurmadan hemen pratik yapmak isterseniz depo kök dizininden:

```bash
python scripts/calisma_araci.py --list
python scripts/calisma_araci.py --deck kelimeler --mode quiz --count 15
```
