"""
Otsu Yöntemi ile Toplu Eşikleme (Batch Otsu Thresholding)
Amaç: Bir klasördeki tüm görüntülere otomatik eşikleme uygulayıp başka klasöre kaydetmek
Yöntem: Otsu'nun otomatik eşik bulma algoritması
Çıktı: Binary (siyah-beyaz) görüntüler
"""

import cv2
import os

# ============================================
# KULLANICI PARAMETRELERİ
# ============================================

# Girdi klasörü: İşlenecek görüntülerin bulunduğu klasör
# Bu klasöre işlemek istediğiniz tüm görüntüleri koyun
input_klasoru = 'girdi_goruntuleri'

# Çıktı klasörü: İşlenmiş görüntülerin kaydedileceği klasör
# Eğer bu klasör yoksa otomatik olarak oluşturulacak
output_klasoru = 'otsu_sonuclari'

# Desteklenen görüntü formatları
# Bu uzantılara sahip dosyalar işlenecek, diğerleri atlanacak
gecerli_uzantilar = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif')

# ============================================
# ÇIKTI KLASÖRÜNÜ OLUŞTURMA
# ============================================

print("=" * 70)
print("OTSU YÖNTEMİ İLE TOPLU EŞİKLEME")
print("=" * 70)
print(f"\nGirdi klasörü: {input_klasoru}")
print(f"Çıktı klasörü: {output_klasoru}")

# Çıktı klasörünün var olup olmadığını kontrol et
if not os.path.exists(output_klasoru):
    # Klasör yoksa oluştur
    os.makedirs(output_klasoru)
    print(f"\n✓ '{output_klasoru}' klasörü oluşturuldu.")
else:
    print(f"\n✓ '{output_klasoru}' klasörü zaten mevcut.")

# ============================================
# GİRDİ KLASÖRÜ KONTROLÜ
# ============================================

# Girdi klasörünün var olup olmadığını kontrol et
if not os.path.exists(input_klasoru):
    print(f"\n✗ HATA: '{input_klasoru}' klasörü bulunamadı!")
    print(f"Lütfen '{input_klasoru}' klasörünü oluşturun ve içine görüntüleri koyun.")
    exit(1)

# ============================================
# TOPLU İŞLEM DÖNGÜSÜ
# ============================================

print("\n" + "-" * 70)
print("İşlem başlatılıyor...")
print("-" * 70 + "\n")

# Girdi klasöründeki tüm dosyaları listele
dosya_listesi = os.listdir(input_klasoru)

# İşlenen görüntü sayacı
islenen_sayi = 0
atlanan_sayi = 0

# Her dosya için döngü
for dosya_adi in dosya_listesi:

    # ----------------------------------------
    # a. DOSYA FİLTRELEME
    # ----------------------------------------

    # Dosya adını küçük harfe çevirerek uzantı kontrolü yap
    # (Hem .JPG hem .jpg gibi farklı yazımları desteklemek için)
    dosya_adi_kucuk = dosya_adi.lower()

    # Dosyanın geçerli bir görüntü uzantısına sahip olup olmadığını kontrol et
    if not dosya_adi_kucuk.endswith(gecerli_uzantilar):
        print(f"⊘ '{dosya_adi}' atlandı (geçerli görüntü formatı değil)")
        atlanan_sayi += 1
        continue

    # ----------------------------------------
    # b. GÖRÜNTÜYÜ OKUMA
    # ----------------------------------------

    # Tam dosya yolunu oluştur (klasör + dosya adı)
    girdi_yolu = os.path.join(input_klasoru, dosya_adi)

    # Görüntüyü yükle (BGR formatında)
    goruntu = cv2.imread(girdi_yolu)

    # Görüntünün başarıyla yüklenip yüklenmediğini kontrol et
    if goruntu is None:
        print(f"✗ '{dosya_adi}' yüklenemedi (bozuk dosya olabilir)")
        atlanan_sayi += 1
        continue

    # ----------------------------------------
    # c. GRİ TONLAMAYA ÇEVİRME (ÇOK ÖNEMLİ!)
    # ----------------------------------------

    # OTSU YÖNTEMİ SADECE GRİ TONLAMALI (GRAYSCALE) GÖRÜNTÜLERDE ÇALIŞIR!
    # BGR (renkli) görüntüyü gri tonlamaya çevir
    # Grayscale: Tek kanallı görüntü (0-255 arası değerler)
    gri_goruntu = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)

    # ----------------------------------------
    # d. OTSU YÖNTEMİNİ UYGULAMA
    # ----------------------------------------

    # Otsu'nun otomatik eşikleme yöntemini uygula
    #
    # cv2.threshold() parametreleri:
    #   - gri_goruntu: Gri tonlamalı girdi görüntüsü
    #   - 0: Başlangıç eşik değeri (Otsu otomatik bulacağı için 0 veriyoruz)
    #   - 255: Maksimum değer (eşiği geçen pikseller bu değeri alacak)
    #   - cv2.THRESH_BINARY: Binary eşikleme (eşikten küçük=0, büyük=255)
    #   - cv2.THRESH_OTSU: Otsu yöntemiyle otomatik eşik bulma
    #
    # Fonksiyon iki değer döndürür:
    #   - bulunan_esik_degeri: Otsu'nun bulduğu optimal eşik değeri
    #   - otsu_goruntu: Binary (siyah-beyaz) çıktı görüntüsü
    bulunan_esik_degeri, otsu_goruntu = cv2.threshold(
        gri_goruntu,
        0,                              # Başlangıç eşik değeri (Otsu bulacak)
        255,                            # Maksimum değer
        cv2.THRESH_BINARY + cv2.THRESH_OTSU  # Binary + Otsu
    )

    # ----------------------------------------
    # e. SONUCU KAYDETME
    # ----------------------------------------

    # Çıktı dosya adını oluştur ('otsu_' ön ekiyle)
    cikti_dosya_adi = 'otsu_' + dosya_adi

    # Tam çıktı yolunu oluştur
    cikti_yolu = os.path.join(output_klasoru, cikti_dosya_adi)

    # Binary görüntüyü kaydet
    cv2.imwrite(cikti_yolu, otsu_goruntu)

    # ----------------------------------------
    # f. KULLANICI GERİ BİLDİRİMİ
    # ----------------------------------------

    # İşlem başarılı mesajı yazdır
    print(f"✓ '{dosya_adi}' işlendi. Bulunan optimal eşik değeri: {bulunan_esik_degeri:.2f}")

    # İşlenen sayıyı artır
    islenen_sayi += 1

# ============================================
# BİTİŞ MESAJLARI
# ============================================

print("\n" + "-" * 70)
print("İŞLEM ÖZET")
print("-" * 70)
print(f"Toplam işlenen görüntü sayısı: {islenen_sayi}")
print(f"Atlanan dosya sayısı: {atlanan_sayi}")
print("-" * 70)

if islenen_sayi > 0:
    print(f"\n✓ Tüm işlemler tamamlandı. Sonuçlar '{output_klasoru}' klasörüne kaydedildi.")
else:
    print(f"\n⊘ Hiçbir görüntü işlenmedi. '{input_klasoru}' klasörüne geçerli görüntüler ekleyin.")

print("\n" + "=" * 70)
print("OTSU YÖNTEM HAKKINDA BİLGİ:")
print("=" * 70)
print("Otsu yöntemi, görüntüdeki histogram analizi yaparak optimal eşik")
print("değerini otomatik olarak bulur. Bu eşik değeri, görüntüyü iki sınıfa")
print("(ön plan ve arka plan) ayırmak için kullanılır.")
print("Çıktı: Binary (siyah-beyaz) görüntü - sadece 0 ve 255 değerleri içerir.")
print("=" * 70)
