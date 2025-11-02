"""
Script 1: Gürültü Giderme (Noise Removal)
Amaç: Girdi görüntüsünden gürültüyü gidermek için Medyan Filtre uygulamak
Çıktı: Script 2 için hazır, gürültüsüz görüntü
"""

import cv2
import numpy as np

# ============================================
# KULLANICI PARAMETRELERİ
# ============================================

# Girdi görüntü dosyasının yolu
# Bu değeri kendi görüntünüzün yoluna göre değiştirebilirsiniz
input_image_path = 'orijinal_goruntu.jpg'

# Medyan filtre çekirdek boyutu
# Bu değer tek sayı olmalıdır (3, 5, 7, 9, vb.)
# Daha büyük değerler daha fazla gürültü giderir ancak detay kaybı artar
kernel_size = 5

# Çıktı dosyasının adı
output_image_path = 'gurultusuz_goruntu.jpg'

# ============================================
# GÖRÜNTÜ İŞLEME
# ============================================

print("Script 1 başlatıldı...")
print(f"Girdi dosyası: {input_image_path}")

# 1. Görüntüyü yükle
# cv2.imread() fonksiyonu görüntüyü BGR formatında okur
image = cv2.imread(input_image_path)

# Görüntünün başarıyla yüklenip yüklenmediğini kontrol et
if image is None:
    print(f"HATA: '{input_image_path}' dosyası bulunamadı veya okunamadı!")
    print("Lütfen dosya yolunu kontrol edin ve tekrar deneyin.")
    exit(1)

print(f"Görüntü başarıyla yüklendi. Boyut: {image.shape}")

# 2. Medyan Filtre Uygula
# cv2.medianBlur() her pikseli, çevresindeki piksellerin medyan değeri ile değiştirir
# Bu işlem, tuz-biber (salt-pepper) gürültüsünü gidermede çok etkilidir
# Kenarları korurken gürültüyü azaltır
print(f"Medyan filtre uygulanıyor (kernel_size={kernel_size})...")
denoised_image = cv2.medianBlur(image, kernel_size)

# 3. İşlenmiş görüntüyü kaydet
# cv2.imwrite() fonksiyonu görüntüyü diske kaydeder
print(f"İşlenmiş görüntü kaydediliyor: {output_image_path}")
cv2.imwrite(output_image_path, denoised_image)

# ============================================
# BİTİŞ MESAJI
# ============================================

print("=" * 60)
print("Script 1 tamamlandı. Gürültü giderildi ve 'gurultusuz_goruntu.jpg' olarak kaydedildi.")
print("=" * 60)
print(f"Sonraki adım: Script 2'yi çalıştırarak renk normalizasyonu uygulayın.")
