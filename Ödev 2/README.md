# Ödev 2: Otsu Yöntemi ile Toplu Eşikleme

Bu proje, bir klasördeki tüm görüntülere **Otsu Yöntemi** ile otomatik eşikleme uygulayan Python script'ini içerir.

## İçerik

- **Script**: `batch_otsu_thresholding.py` - Toplu Otsu eşikleme işlemi

## Otsu Yöntemi Nedir?

Otsu yöntemi, bir görüntüdeki optimal eşik değerini **otomatik olarak** bulan bir algoritmadır:
- Histogram analizi yaparak ön plan ve arka planı ayırır
- Manuel eşik değeri belirlemeye gerek kalmaz
- Görüntüyü **binary (siyah-beyaz)** formata dönüştürür
- Özellikle iki tonlu görüntülerde (belge tarama, nesne tespiti vb.) çok etkilidir

## Gereksinimler

Bu script'i çalıştırmak için aşağıdaki kütüphanelerin yüklü olması gerekmektedir:

```bash
pip3 install opencv-python
```

**Not:** `os` modülü Python'un standart kütüphanesidir, ayrıca yüklenmesine gerek yoktur.

## Kullanım

### Adım 1: Girdi Klasörünü Hazırlama

1. Script'in bulunduğu klasörde `girdi_goruntuleri` adında bir klasör oluşturun:
   ```bash
   mkdir girdi_goruntuleri
   ```

2. İşlemek istediğiniz tüm görüntüleri bu klasöre kopyalayın
   - Desteklenen formatlar: `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`, `.tif`

### Adım 2: Script'i Çalıştırma

```bash
cd "/Users/yagiz/Documents/Ders/Sayısal Görüntü İşleme/Ödev/Yazılım/Ödev 2"
python3 batch_otsu_thresholding.py
```

### Adım 3: Sonuçları İnceleme

- Script çalıştırıldıktan sonra `otsu_sonuclari` klasörü otomatik olarak oluşturulacaktır
- İşlenmiş binary görüntüler `otsu_` ön ekiyle bu klasöre kaydedilecektir
- Konsol çıktısında her görüntü için bulunan optimal eşik değeri gösterilecektir

## Klasör Yapısı

Script çalıştırılmadan önce:
```
Ödev 2/
├── batch_otsu_thresholding.py
├── README.md
└── girdi_goruntuleri/
    ├── goruntu1.jpg
    ├── goruntu2.png
    └── goruntu3.jpeg
```

Script çalıştırıldıktan sonra:
```
Ödev 2/
├── batch_otsu_thresholding.py
├── README.md
├── girdi_goruntuleri/
│   ├── goruntu1.jpg
│   ├── goruntu2.png
│   └── goruntu3.jpeg
└── otsu_sonuclari/          ← YENİ (otomatik oluşturulur)
    ├── otsu_goruntu1.jpg
    ├── otsu_goruntu2.png
    └── otsu_goruntu3.jpeg
```

## Konsol Çıktısı Örneği

```
======================================================================
OTSU YÖNTEMİ İLE TOPLU EŞİKLEME
======================================================================

Girdi klasörü: girdi_goruntuleri
Çıktı klasörü: otsu_sonuclari

✓ 'otsu_sonuclari' klasörü oluşturuldu.

----------------------------------------------------------------------
İşlem başlatılıyor...
----------------------------------------------------------------------

✓ 'goruntu1.jpg' işlendi. Bulunan optimal eşik değeri: 127.50
✓ 'goruntu2.png' işlendi. Bulunan optimal eşik değeri: 142.00
✓ 'goruntu3.jpeg' işlendi. Bulunan optimal eşik değeri: 98.75

----------------------------------------------------------------------
İŞLEM ÖZET
----------------------------------------------------------------------
Toplam işlenen görüntü sayısı: 3
Atlanan dosya sayısı: 0
----------------------------------------------------------------------

✓ Tüm işlemler tamamlandı. Sonuçlar 'otsu_sonuclari' klasörüne kaydedildi.
```

## Özellikler

### Otomatik Klasör Yönetimi
- `otsu_sonuclari` klasörü yoksa otomatik olarak oluşturulur
- Klasör zaten varsa mevcut haliyle kullanılır

### Toplu İşlem (Batch Processing)
- Bir klasördeki tüm görüntüler tek seferde işlenir
- Tek tek dosya belirtmeye gerek yoktur

### Dosya Filtreleme
- Sadece geçerli görüntü formatları işlenir
- Geçersiz dosyalar (örn: `.txt`, `.pdf`) otomatik olarak atlanır

### Grayscale Dönüşümü
- **Önemli:** Otsu yöntemi sadece grayscale (gri tonlamalı) görüntülerde çalışır
- Script, renkli görüntüleri otomatik olarak grayscale'e çevirir
- Renk bilgisi kaybedilir, sadece parlaklık bilgisi korunur

### Binary Çıktı
- Çıktı görüntüler sadece siyah (0) ve beyaz (255) pikseller içerir
- Hiçbir gri ton bulunmaz (tam binary)

## Teknik Detaylar

### Otsu Algoritması

```python
# Gri tonlamaya çevirme (ZORUNLU)
gri_goruntu = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)

# Otsu yöntemi uygulama
bulunan_esik_degeri, otsu_goruntu = cv2.threshold(
    gri_goruntu,
    0,                                    # Başlangıç eşik (0 olabilir)
    255,                                  # Maksimum değer
    cv2.THRESH_BINARY + cv2.THRESH_OTSU   # Binary + Otsu bayrağı
)
```

### Nasıl Çalışır?

1. **Histogram Analizi**: Görüntünün piksel değerlerinin dağılımını analiz eder
2. **Varyans Hesaplama**: Sınıflar arası varyansı maksimize eden eşik değerini bulur
3. **Binary Dönüşüm**: Bulunan eşik değerine göre pikselleri 0 veya 255 yapar
   - Eşikten küçük → 0 (siyah)
   - Eşikten büyük veya eşit → 255 (beyaz)

## Hata Giderme

### "girdi_goruntuleri klasörü bulunamadı" Hatası

```bash
mkdir girdi_goruntuleri
```
Klasörü oluşturun ve içine görüntüleri koyun.

### "ModuleNotFoundError: No module named 'cv2'" Hatası

```bash
pip3 install opencv-python
```

### Hiçbir Görüntü İşlenmedi

- `girdi_goruntuleri` klasöründe geçerli görüntü dosyaları olduğundan emin olun
- Desteklenen formatlar: `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`, `.tif`
- Dosya uzantılarını kontrol edin

### Bozuk Dosya Hatası

- Bazı görüntüler bozuk olabilir
- Script bu dosyaları atlayacak ve diğer görüntüleri işlemeye devam edecektir

## Parametreler (Script İçinde Değiştirilebilir)

`batch_otsu_thresholding.py` dosyasını açıp şu parametreleri değiştirebilirsiniz:

```python
# Girdi klasörü adı
input_klasoru = 'girdi_goruntuleri'  # Değiştirilebilir

# Çıktı klasörü adı
output_klasoru = 'otsu_sonuclari'    # Değiştirilebilir

# Desteklenen formatlar
gecerli_uzantilar = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif')
```

## Kullanım Alanları

- **Belge Tarama**: Taranmış belgeleri binary forma çevirerek OCR için hazırlama
- **Nesne Tespiti**: Ön plan ve arka plan ayrımı
- **Görüntü Bölütleme**: Farklı nesneleri ayırma
- **QR/Barkod Okuma**: Binary forma dönüştürerek kod okumayı kolaylaştırma

## Notlar

- Script detaylı yorum satırları içerir
- Her adım konsola yazdırılır (ilerleme takibi için)
- Orijinal görüntüler değiştirilmez, sadece çıktı klasörüne yeni dosyalar oluşturulur
- Aynı görüntü tekrar işlenirse çıktı klasöründeki dosya üzerine yazılır

## Yazar

Sayısal Görüntü İşleme Ödevi - 2025
