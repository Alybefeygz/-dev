Genel Amaç: Bir klasör ("input") içindeki tüm görüntülere "Otsu Yöntemi" ile otomatik eşikleme uygulayan ve sonuçları başka bir klasöre ("output") kaydeden tek bir Python script'i oluştur.

Gereksinimler:

Script, Python dilinde yazılmalıdır.

Gerekli kütüphaneler OpenCV (cv2) ve os (işletim sistemi dosya işlemleri için) olmalıdır.

Script, yorum satırları ile hangi adımın ne yaptığını açıkça belirtmelidir.

Script, toplu işlem (batch processing) yapabilmelidir; yani tek bir görüntüyü değil, bir klasördeki tüm görüntüleri işleyebilmelidir.

Script Görevi: Otsu Yöntemi ile Toplu Eşikleme
Detaylar:

Kütüphaneler: cv2 ve os kütüphanelerini import et.

Klasör Yolları:

Kullanıcının görüntüleri koyacağı bir input_klasoru değişkeni tanımla (örn: 'girdi_goruntuleri').

İşlenmiş görüntülerin kaydedileceği bir output_klasoru değişkeni tanımla (örn: 'otsu_sonuclari').

Çıktı Klasörünü Oluşturma:

Script'in başında, output_klasorunun mevcut olup olmadığını os.path.exists() ile kontrol et.

Eğer mevcut değilse, os.makedirs() kullanarak bu klasörü oluştur.

Görüntüleri Döngüye Alma:

os.listdir(input_klasoru) kullanarak girdi klasöründeki tüm dosya adlarını bir döngü (loop) içine al.

Döngü İçindeki İşlemler (Her Görüntü İçin):

a. Dosya Filtreleme: Dosya adının geçerli bir resim uzantısına (örn: .jpg, .png, .jpeg) sahip olup olmadığını kontrol et. (Bu, klasördeki .txt gibi alakasız dosyaları atlamak için önemlidir).

b. Görüntüyü Okuma: Görüntünün tam yolunu (os.path.join kullanarak) oluştur ve cv2.imread() ile yükle.

c. (ÇOK ÖNEMLİ) Gri Tonlamaya (Grayscale) Çevirme:

Otsu yöntemi, renkli görüntülerde (RGB) değil, tek kanallı (grayscale) görüntülerde çalışır.

Bu nedenle, okunan görüntüyü cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) kullanarak gri tonlamaya çevir.

d. Otsu Yöntemini Uygulama:

Otsu'nun yöntemini cv2.threshold() fonksiyonu ile uygula.

Bu fonksiyonun eşik tipi (threshold type) cv2.THRESH_BINARY + cv2.THRESH_OTSU olarak ayarlanmalıdır.

threshold_value (ilk eşik değeri) 0 olarak ayarlanabilir, çünkü Otsu bu değeri otomatik olarak bulacaktır.

Örnek kullanım: bulunan_esik_degeri, otsu_goruntu = cv2.threshold(gri_goruntu, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

e. Sonucu Kaydetme:

Oluşturulan otsu_goruntu (siyah-beyaz binary görüntü) için bir çıktı yolu belirle (örn: os.path.join(output_klasoru, 'otsu_' + dosya_adi)).

Görüntüyü cv2.imwrite() ile bu yola kaydet.

Ekran Çıktısı (Kullanıcı Geri Bildirimi):

Döngü içinde, her görüntü işlendiğinde konsola bir mesaj yazdır. (Örn: f"'{dosya_adi}' işlendi. Bulunan optimal eşik değeri: {bulunan_esik_degeri}")

Döngü bittikten sonra, "Tüm işlemler tamamlandı. Sonuçlar 'otsu_sonuclari' klasörüne kaydedildi." gibi genel bir bitiş mesajı yazdır.