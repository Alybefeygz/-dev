"""
Script 2: Renk Normalizasyonu (Color Normalization - Histogram Equalization)
Amaç: Gürültüsü giderilmiş görüntüye renk normalizasyonu uygulamak
Yöntem: HSV renk uzayında sadece V (Parlaklık) kanalına histogram eşitleme
Çıktı: Normalize edilmiş final görüntü
"""

import cv2
import numpy as np

# ============================================
# KULLANICI PARAMETRELERİ
# ============================================

# Girdi görüntü dosyasının yolu
# Bu dosya Script 1'in çıktısıdır
input_image_path = 'gurultusuz_goruntu.jpg'

# Çıktı dosyasının adı
output_image_path = 'normalize_edilmis_son_goruntu.jpg'

# ============================================
# GÖRÜNTÜ İŞLEME
# ============================================

print("Script 2 başlatıldı...")
print(f"Girdi dosyası: {input_image_path}")

# 1. Görüntüyü yükle
# cv2.imread() fonksiyonu görüntüyü BGR formatında okur
image = cv2.imread(input_image_path)

# Görüntünün başarıyla yüklenip yüklenm ediğini kontrol et
if image is None:
    print(f"HATA: '{input_image_path}' dosyası bulunamadı veya okunamadı!")
    print("Lütfen önce Script 1'i çalıştırdığınızdan emin olun.")
    exit(1)

print(f"Görüntü başarıyla yüklendi. Boyut: {image.shape}")

# 2. BGR'dan HSV renk uzayına dönüştür
# HSV: Hue (Renk Tonu), Saturation (Doygunluk), Value (Parlaklık)
# Neden HSV? Çünkü parlaklık (V) kanalı, renk bilgisinden (H ve S) bağımsızdır
# BGR üzerinde doğrudan histogram eşitleme yapmak renkleri bozar!
print("BGR'dan HSV renk uzayına dönüştürülüyor...")
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# 3. HSV kanallarını ayır
# H (Hue): Renk tonu - 0 ile 180 arası (OpenCV'de)
# S (Saturation): Renk doygunluğu - 0 ile 255 arası
# V (Value): Parlaklık - 0 ile 255 arası
print("HSV kanalları ayrılıyor...")
h_channel, s_channel, v_channel = cv2.split(hsv_image)

print(f"  H kanalı (Hue/Renk Tonu) boyutu: {h_channel.shape}")
print(f"  S kanalı (Saturation/Doygunluk) boyutu: {s_channel.shape}")
print(f"  V kanalı (Value/Parlaklık) boyutu: {v_channel.shape}")

# 4. SADECE V (Parlaklık) kanalına histogram eşitleme uygula
# cv2.equalizeHist() histogramı eşitleyerek kontrastı artırır
# H ve S kanallarına dokunmayarak renk bilgisini koruyoruz!
print("Histogram eşitleme uygulanıyor (sadece V kanalına)...")
v_equalized = cv2.equalizeHist(v_channel)

print("  ÖNEMLİ: Sadece V (Parlaklık) kanalı işlendi.")
print("  H (Renk Tonu) ve S (Doygunluk) kanalları orijinal halde korundu.")

# 5. Kanalları tekrar birleştir
# Orijinal H ve S + Eşitlenmiş V kanallarını birleştiriyoruz
print("Kanallar birleştiriliyor (H, S, Eşitlenmiş-V)...")
hsv_equalized = cv2.merge([h_channel, s_channel, v_equalized])

# 6. HSV'den BGR'a geri dönüştür
# Son görüntüyü BGR formatında kaydedebilmek için geri dönüştürme gerekli
print("HSV'den BGR'a geri dönüştürülüyor...")
final_image = cv2.cvtColor(hsv_equalized, cv2.COLOR_HSV2BGR)

# 7. İşlenmiş görüntüyü kaydet
# cv2.imwrite() fonksiyonu görüntüyü diske kaydeder
print(f"İşlenmiş görüntü kaydediliyor: {output_image_path}")
cv2.imwrite(output_image_path, final_image)

# ============================================
# BİTİŞ MESAJI
# ============================================

print("=" * 70)
print("Script 2 tamamlandı. Renk normalizasyonu yapıldı ve 'normalize_edilmis_son_goruntu.jpg' olarak kaydedildi.")
print("=" * 70)
print("\nİşlem Özeti:")
print("  1. Gürültüsüz görüntü yüklendi")
print("  2. BGR → HSV dönüşümü yapıldı")
print("  3. HSV kanalları ayrıldı (H, S, V)")
print("  4. Sadece V kanalına histogram eşitleme uygulandı")
print("  5. Kanallar birleştirildi")
print("  6. HSV → BGR dönüşümü yapıldı")
print("  7. Final görüntü kaydedildi")
print("\nArtık 'normalize_edilmis_son_goruntu.jpg' dosyasını görüntüleyebilirsiniz!")
