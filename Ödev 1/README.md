# Sayısal Görüntü İşleme Ödevi - Script'ler

Bu proje, sayısal görüntü işleme ödevi için iki adet Python script'inden oluşmaktadır.

## İçerik

- **Script 1**: `noise_removal.py` - Gürültü Giderme (Median Filter)
- **Script 2**: `color_normalization.py` - Renk Normalizasyonu (Histogram Equalization)

## Gereksinimler

Bu script'leri çalıştırmak için aşağıdaki kütüphanelerin yüklü olması gerekmektedir:

```bash
pip install opencv-python numpy
```

## Kullanım

### Adım 1: Test Görüntüsü Hazırlama

1. İşlemek istediğiniz bir görüntüyü bu klasöre kopyalayın
2. Görüntünün adını `orijinal_goruntu.jpg` olarak değiştirin
   - VEYA `noise_removal.py` dosyasındaki `input_image_path` değişkenini kendi dosya adınıza göre güncelleyin

### Adım 2: Script 1'i Çalıştırma (Gürültü Giderme)

```bash
python noise_removal.py
```

**Ne yapar?**
- Orijinal görüntüyü okur
- Medyan filtre uygulayarak gürültüyü giderir
- `gurultusuz_goruntu.jpg` dosyasını oluşturur

**Parametreler (noise_removal.py içinde değiştirilebilir):**
- `input_image_path`: Girdi görüntü yolu (varsayılan: 'orijinal_goruntu.jpg')
- `kernel_size`: Medyan filtre çekirdek boyutu (varsayılan: 5)

### Adım 3: Script 2'yi Çalıştırma (Renk Normalizasyonu)

```bash
python color_normalization.py
```

**Ne yapar?**
- Script 1'in çıktısını (`gurultusuz_goruntu.jpg`) okur
- BGR → HSV dönüşümü yapar
- Sadece V (Parlaklık) kanalına histogram eşitleme uygular
- HSV → BGR dönüşümü yapar
- `normalize_edilmis_son_goruntu.jpg` dosyasını oluşturur

## İşlem Akışı

```
orijinal_goruntu.jpg
        ↓
  [Script 1: Gürültü Giderme]
        ↓
gurultusuz_goruntu.jpg
        ↓
  [Script 2: Renk Normalizasyonu]
        ↓
normalize_edilmis_son_goruntu.jpg
```

## Çıktı Dosyaları

Tüm script'ler çalıştırıldıktan sonra şu dosyalar oluşturulacaktır:

1. `gurultusuz_goruntu.jpg` - Script 1'in çıktısı (gürültü giderilmiş)
2. `normalize_edilmis_son_goruntu.jpg` - Script 2'nin çıktısı (renk normalize edilmiş)

## Teknik Detaylar

### Script 1: Gürültü Giderme
- **Yöntem**: Median Filter (Medyan Filtre)
- **Kütüphane**: `cv2.medianBlur()`
- **Amaç**: Salt-pepper (tuz-biber) gürültüsünü gidermek
- **Avantaj**: Kenarları korurken gürültüyü azaltır

### Script 2: Renk Normalizasyonu
- **Yöntem**: Histogram Equalization (HSV renk uzayında)
- **Kütüphane**: `cv2.equalizeHist()`
- **Önemli**: Normalizasyon sadece V (Value/Parlaklık) kanalına uygulanır
- **Neden HSV?**: Renk bilgisini (H ve S) korumak için
- **Avantaj**: Kontrastı artırır, renkleri bozmaz

## Hata Giderme

### "Dosya bulunamadı" Hatası
- `orijinal_goruntu.jpg` dosyasının script'lerle aynı klasörde olduğundan emin olun
- Veya dosya yolunu script içindeki `input_image_path` değişkeninde güncelleyin

### "ModuleNotFoundError: No module named 'cv2'" Hatası
```bash
pip install opencv-python
```

### Görüntü Kalitesi İstenilen Düzeyde Değil
- `noise_removal.py` içindeki `kernel_size` değerini değiştirin
  - Daha büyük değer (7, 9): Daha fazla gürültü giderme, daha fazla bulanıklık
  - Daha küçük değer (3): Daha az gürültü giderme, daha keskin görüntü

## Notlar

- Her iki script de detaylı yorum satırları içerir
- Parametreler kolayca değiştirilebilir şekilde tasarlanmıştır
- Script'ler ardışık çalışacak şekilde tasarlanmıştır (Script 1 → Script 2)
- Çıktı mesajları işlemleri takip etmeyi kolaylaştırır

## Yazar

Sayısal Görüntü İşleme Ödevi - 2025
