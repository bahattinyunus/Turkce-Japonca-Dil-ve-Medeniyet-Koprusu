# 🈷️ Modül 01: Ses ve Yazı Sistemleri (Hiragana & Katakana)

> *"Bir evin temeli ne kadar sağlamsa, üstüne çıkılacak katlar o kadar yüksek olur. Japoncada bu temel, Romaji koltuk değneklerini ilk haftadan bırakıp Kana dünyasına adım atmaktır."*

Bu modül, **JLPT N5'ten önceki ilk 1–3 haftalık** hazırlık aşamasını kapsar. Amacınız, Japoncadaki tüm sesleri **Hiragana** ve **Katakana** ile pürüzsüz okuyup yazabilmektir.

---

## 📂 Modül İçeriği

| Dosya | Konu | Önerilen Süre |
| :--- | :--- | :--- |
| [hiragana-rehberi.md](hiragana-rehberi.md) | 46 temel Hiragana, Dakuten/Handakuten, Yōon, Sokuon, Chōon, vuruş kuralları ve mnemonikler | 4–7 Gün |
| [katakana-rehberi.md](katakana-rehberi.md) | 46 temel Katakana, yabancı ses kombinasyonları, uzatma çizgisi, Türkçe örnekler ve Wasei-eigo | 4–7 Gün |
| [telaffuz-ve-vurgu-pitch-accent.md](telaffuz-ve-vurgu-pitch-accent.md) | Pitch Accent (4 perde deseni), eşsesli kelime ayrımları, `ん` telaffuzları ve ünlü sessizleşmesi | 2–3 Gün |
| [alistirmalar-ve-yazim-calismasi.md](alistirmalar-ve-yazim-calismasi.md) | Okuma, ses ayrımı, Katakana çözümleme ve çözümlü pratikler | Sürekli Tekrar |

---

## 🗓️ 3 Haftalık Öğrenme Planı

1. **1. Hafta — Hiragana'nın Fethi:**
   * Günde 1–2 satır (`あ`, `か`, `さ`, `た`, `な`...) ezberleyin.
   * Her karakteri vuruş sırasına (stroke order) göre en az 15–20 kez yazın.
   * 5. günde Dakuten (`が・ざ・だ・ば`), Handakuten (`ぱ`), Sokuon (`っ`) ve Yōon (`きゃ・しゃ...`) kurallarını tamamlayın.
2. **2. Hafta — Katakana ve Romaji'ye Veda:**
   * Günde 2 satır Katakana çalışın (`ア`, `カ`, `サ`...).
   * Sokak tabelası, menü ve ülke adlarını Katakana ile okumaya çalışın.
   * Telefon ve bilgisayarınıza **Japonca klavye** (Windows/macOS IME veya Gboard) ekleyin.
3. **3. Hafta — Hızlanma ve Otomatikleştirme:**
   * Anki CSV destemizdeki [`01-hiragana-katakana.csv`](../04-kelime-ve-anki-desteleri/anki-desteleri/01-hiragana-katakana.csv) ile günlük tekrar yapın veya terminalden çalıştırın:
     ```bash
     python scripts/calisma_araci.py --deck hiragana --count 20
     ```
   * Artık kelimeleri **Romaji ile değil**, doğrudan Kana olarak not alın.

---

## 🎙️ Türkçe Konuşanlar İçin Telaffuz Notları

Türkçe ve Japonca ses sistemi birbirine oldukça yakındır (her ikisinde de açık ve kısa ünlüler vardır), ancak şu **5 kritik farka** dikkat etmelisiniz:

1. **Mora (拍 - Haku) Zamanlaması:**
   Japonca hece değil **mora** (eşit süreli vuruş) temelli bir dildir.
   * `きょ` (kyo) = 1 mora
   * `きょう` (kyō) = 2 mora (`きょ` + `う` iki eşit vuruş sürer!)
   * `きって` (kitte) = 3 mora (`き` + `っ` [duraklama] + `て`)
   * `にほん` (ni-ho-n) = 3 mora (`ん` tek başına tam bir vuruş süresine sahiptir).
2. **Uzun Ünlüler (`長音 - Chōon`) Anlam Değiştirir:**
   Türkçede "aa" demek genelde vurgu katarken Japoncada bambaşka kelime yaratır:
   * `おばさん` (*obasan* = teyze) ↔ `おばあさん` (*obāsan* = büyükanne)
   * `おじさん` (*ojisan* = amca) ↔ `おじいさん` (*ojīsan* = büyükbaba)
   * `ここ` (*koko* = burası) ↔ `こうこう` (*kōkō* = lise)
   * `ビル` (*biru* = bina) ↔ `ビール` (*bīru* = bira)
3. **İkiz Ünsüz / Duraklama (`促音 - Sokuon: っ / ッ`):**
   Küçük `っ` kendisinden sonraki ünsüzü iki kat uzatır (küçük bir nefes duraklaması verir):
   * `きて` (*kite* = gel!) ↔ `きって` (*kitte* = posta pulu)
   * `おと` (*oto* = ses) ↔ `おっと` (*otto* = koca/eş)
4. **Sessizleşen Ünlüler (`無声化 - Museika`):**
   Sert ünsüzler (`k, s, t, p, h`) arasında kalan veya cümle sonundaki **`i`** ve **`u`** ünlüleri fısıltı gibi yutulur:
   * `です` (*desu*) → **"des"** gibi okunur.
   * `ます` (*masu*) → **"mas"** gibi okunur.
   * `すき` (*suki*) → **"ski"** gibi okunur.
   * `がくせい` (*gakusei*) → **"gaksey"** gibi duyulur.
5. **Japonca `r` Sesi (`ら・り・る・れ・ろ`):**
   İngilizce kıvrık *r* değildir; Türkçedeki iki ünlü arasındaki hafif `r` ile `l` arasında, dil ucunun üst diş etine tek bir dokunuşuyla (tek vuruşlu *flap*) çıkarılır. `ふ (fu)` sesi ise üst ve alt dudağın birbirine değmeden üflenmesiyle çıkar (Türkçe `f` gibi üst diş alt dudağa bastırılmaz).

---

👉 Hazırsanız ilk rehberle başlayın: [Hiragana Rehberi](hiragana-rehberi.md)
