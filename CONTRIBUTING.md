# 🤝 Katkıda Bulunma Rehberi

**Türkçe-Japonca Dil ve Medeniyet Köprüsü** projesine katkıda bulunmayı düşündüğünüz için teşekkür ederiz! Bu depo; Türkçe konuşan bireyler için bilimsel temelli, kültürel derinliği olan ve sürdürülebilir bir açık kaynak Japonca & medeniyet külliyatı oluşturmayı hedefler.

---

## 📌 Katkı İlkeleri ve Standartlar

Katkılarınızın hızlı ve sorunsuz şekilde incelenebilmesi için lütfen aşağıdaki kurallara uyun:

### 1. Dosya Kodlaması ve Biçimlendirme
* **Kodlama:** Tüm `.md`, `.csv` ve `.py` dosyaları **UTF-8 (BOM'suz)** kodlamasıyla kaydedilmelidir. (UTF-16 veya Windows-1254 kullanmayın.)
* **Satır Sonu:** **LF (`\n`)** satır sonu tercih edilir.
* **Markdown:** Kod blokları (```` ``` ````) mutlaka açıldığı gibi kapatılmalı, tablolar hizalı ve düzgün biçimli olmalıdır.
* **Alıştırmalar:** Cevap anahtarları `<details><summary>Cevap Anahtarı</summary> ... </details>` etiketi içinde verilmelidir.

### 2. Japonca Yazım Kuralları
* **Okuma Notasyonu:** Kanji veya kelimeler verilirken **Kanji + Kana + Romaji + Türkçe anlam** dörtlüsünün mümkün olduğunca birlikte sunulmasına özen gösterin.
  * Örnek: `日本語 (にほんご / Nihongo) — Japonca`
* **On'yomi ve Kun'yomi Ayrımı:**
  * **On'yomi (Çince kökenli okunuş):** Katakana ile yazılır (`ニチ`, `ジツ`).
  * **Kun'yomi (Öz Japonca okunuş):** Hiragana ile yazılır; okurigana varsa nokta (`.`) veya kısa çizgi ile ayrılır (`ひ`, `あ.う`, `た.べる`).
* **Romaji Standardı:** Modifiye **Hepburn** sistemi kullanılır; uzun ünlüler makronla (`ā, ī, ū, ē, ō`) veya açık çift ünlüyle gösterilir.

### 3. Anki CSV Desteleri Şeması
`04-kelime-ve-anki-desteleri/anki-desteleri/` altındaki tüm CSV dosyaları RFC 4180 uyumlu UTF-8 formatında ve şu 6 sütun başlığıyla yazılmalıdır:

```text
Japonca,Okunus,Romaji,Turkce,Ornek,Etiket
```

* İçinde virgül bulunan alanlar çift tırnak (`"..."`) içine alınmalıdır.
* Zorunlu alanlar (`Japonca`, `Turkce`) boş bırakılamaz.

### 4. Tarihsel ve Kültürel Kaynak Hassasiyeti
* Tarihsel, edebi ve Risale-i Nur temelli bölümlerde kaynak eser adı açıkça belirtilmelidir.
* Birebir alıntılar ile meal/özet değerlendirmeler birbirinden net şekilde ayrılmalıdır.

---

## 🛠️ Yerel Doğrulama Adımları

Pull Request göndermeden önce depodaki otomatik doğrulama betiğini çalıştırın:

```bash
python scripts/validate_repo.py
```

Bu betik şunları kontrol eder:
1. Tüm dosyaların geçerli UTF-8 (BOM'suz, null byte'sız) olduğunu,
2. Tüm Markdown kod bloklarının dengeli olduğunu,
3. Depo içi göreli bağlantıların kırık olmadığını,
4. Anki CSV dosyalarının 6 sütun şemasına uyduğunu,
5. 214 Kangxi radikal listesinin eksiksiz olduğunu.

İsterseniz CLI çalışma aracını da test edebilirsiniz:

```bash
python scripts/calisma_araci.py --list
python scripts/calisma_araci.py --deck kanji --sample 5
```

---

## 🚀 Pull Request (PR) Süreci

1. Depoyu **Fork** edin.
2. `main` dalından yeni bir dal oluşturun:
   ```bash
   git checkout -b feat/yeni-icerik-adi
   ```
3. Değişikliklerinizi yapın ve `python scripts/validate_repo.py` ile doğrulayın.
4. Açıklayıcı Conventional Commit mesajları kullanın:
   * `feat: N4 kanji okuma alistirmalari eklendi`
   * `fix: edatlar tablosundaki yazim hatasi duzeltildi`
   * `docs: kaynaklar listesine yeni podcast eklendi`
5. Dalınızı pushlayıp açıklayıcı bir **Pull Request** açın.
