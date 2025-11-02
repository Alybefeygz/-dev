Genel Amaç: Sayısal görüntü işleme ödevi için iki adet Python script'i oluştur.

Gereksinimler:

Her iki script de Python dilinde olmalıdır.

Gerekli temel kütüphane OpenCV (cv2) olmalıdır.

Script'ler iyi yorum satırları içermeli, böylece her adım anlaşılır olmalıdır.

Script 1'in çıktısı, Script 2'nin girdisi olacak şekilde tasarlanmalıdır.

Script 1: Gürültü Giderme (Noise Removal)
Görev: Bu script, belirtilen bir girdi görüntüsünü okuyacak, üzerine bir gürültü giderme filtresi uygulayacak ve filtrelenmiş görüntüyü yeni bir dosya olarak kaydedecek.

Detaylar:

Kütüphaneler: cv2 ve numpy import edilsin.

Girdi: Kullanıcının kolayca değiştirebilmesi için bir input_image_path değişkeni olsun (örn: 'orijinal_goruntu.jpg').

İşlem:

Görüntüyü cv2.imread() ile yükle.

Gürültü giderme yöntemi olarak Medyanca Filtre (Median Filter) kullan. (cv2.medianBlur()).

Filtre çekirdek boyutu (kernel size) 5 olarak ayarla (örn: cv2.medianBlur(image, 5)). Bu değerin kolayca değiştirilebilir olması için bir değişken olarak tanımlanması tercih edilir.

Çıktı:

İşlem görmüş gürültüsüz görüntüyü cv2.imwrite() ile kaydet.

Çıktı dosyasının adı gurultusuz_goruntu.jpg olsun.

Ekran Çıktısı: "Script 1 tamamlandı. Gürültü giderildi ve 'gurultusuz_goruntu.jpg' olarak kaydedildi." mesajı yazdırılsın.

Script 2: Renk Normalizasyonu (Histogram Equalization)
Görev: Bu script, Script 1'in çıktısı olan gürültüsü giderilmiş görüntüyü okuyacak ve bu görüntüye renk normalizasyonu uygulayacak.

Detaylar:

Kütüphaneler: cv2 ve numpy import edilsin.

Girdi: Girdi dosyasının adı, Script 1'in çıktısıyla aynı olmalıdır ('gurultusuz_goruntu.jpg').

İşlem (Çok Önemli Adım):

Normalizasyon, renklerin bozulmaması için doğrudan BGR kanallarına uygulanmamalıdır.

Doğru yöntem: a. Görüntüyü cv2.imread() ile yükle. b. Görüntüyü BGR'dan HSV (Hue, Saturation, Value) renk uzayına dönüştür (cv2.cvtColor(image, cv2.COLOR_BGR2HSV)). c. HSV kanallarını ayır (cv2.split()). d. Yalnızca V (Value / Parlaklık) kanalına histogram eşitleme (cv2.equalizeHist()) uygula. e. (H ve S kanalları orijinal kalacak) Yeni eşitlenmiş V kanalı ile H ve S kanallarını tekrar birleştir (cv2.merge()). f. Birleştirilmiş HSV görüntüsünü tekrar BGR renk uzayına dönüştür (cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)).

Çıktı:

İşlem görmüş son görüntüyü cv2.imwrite() ile kaydet.

Çıktı dosyasının adı normalize_edilmis_son_goruntu.jpg olsun.

Ekran Çıktısı: "Script 2 tamamlandı. Renk normalizasyonu yapıldı ve 'normalize_edilmis_son_goruntu.jpg' olarak kaydedildi." mesajı yazdırılsın.