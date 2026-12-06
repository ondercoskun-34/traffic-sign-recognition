import streamlit as st  # Web uygulaması
from tensorflow.keras.models import load_model  # Modeli yükleme
from PIL import Image  # Görüntüyü açma
import numpy as np  # Sayısal işlemler
import cv2  # Görüntü işleme

model=load_model('traffic_sign.keras')

def process_image(img):
    img = np.array(img.convert("RGB"))  # RGB formatına dönüştür
    img = cv2.resize(img, (64, 64))  # Görüntüyü boyutlandır
    img = img / 255.0  # Normalizasyon
    img = np.expand_dims(img, axis=0)  # Batch boyutu ekle
    return img

st.title("Trafik İşareti Tanıma")  # Uygulama başlığı
st.write("Bir trafik işareti görüntüsü yükleyiniz.")  # Kullanıcı açıklaması

file = st.file_uploader("Trafik işareti yükleyiniz", type=["jpg", "jpeg", "png"])  # Görüntü yükle
if not file:
    st.stop()  # Görüntü yüklenmediyse bekle  # Görüntü yüklenmediyse bekle

img = Image.open(file)  # Görüntüyü aç
st.image(img, caption="Yüklenen görüntü")  # Görüntüyü göster

image = process_image(img)  # Görüntüyü modele hazırla
prediction = model.predict(image)  # Tahmin yap
predicted_class = np.argmax(prediction)  # En yüksek olasılıklı sınıfı bul
class_names = [
    '20 km/saat hız sınırı',                  # 0
    '30 km/saat hız sınırı',                  # 1
    '50 km/saat hız sınırı',                  # 2
    '60 km/saat hız sınırı',                  # 3
    '70 km/saat hız sınırı',                  # 4
    '80 km/saat hız sınırı',                  # 5
    '80 km/saat hız sınırı sonu',             # 6
    '100 km/saat hız sınırı',                 # 7
    '120 km/saat hız sınırı',                 # 8
    'Öndeki taşıtı geçmek yasaktır',          # 9
    '3.5 ton üzeri araçlar için geçme yasağı', # 10
    'Kavşakta geçiş önceliği',                # 11
    'Ana yol',                               # 12
    'Yol ver',                               # 13
    'Dur',                                   # 14
    'Taşıt trafiğine kapalı yol',             # 15
    '3.5 ton üzeri araçlara giriş yasaktır',  # 16
    'Girişi olmayan yol',                     # 17
    'Dikkat',                                # 18
    'Sola tehlikeli viraj',                   # 19
    'Sağa tehlikeli viraj',                   # 20
    'Çift viraj',                            # 21
    'Engebeli yol',                          # 22
    'Kaygan yol',                            # 23
    'Sağdan daralan yol',                     # 24
    'Yol çalışması',                         # 25
    'Işıklı trafik işareti',                  # 26
    'Yaya geçişi',                           # 27
    'Çocuk geçişi',                          # 28
    'Bisiklet geçişi',                        # 29
    'Kar ve buzlanma tehlikesi',              # 30
    'Yabani hayvan geçişi',                   # 31
    'Hız ve geçme yasaklarının sonu',         # 32
    'İleriden sağa mecburi yön',              # 33
    'İleriden sola mecburi yön',              # 34
    'İleri mecburi yön',                      # 35
    'İleri veya sağa mecburi yön',            # 36
    'İleri veya sola mecburi yön',            # 37
    'Sağdan gidiniz',                         # 38
    'Soldan gidiniz',                         # 39
    'Dönel kavşak',                           # 40
    'Geçme yasağı sonu',                      # 41
    '3.5 ton üzeri araçlar için geçme yasağı sonu' # 42
]
st.write(f"Tahmin: {class_names[predicted_class]}")  # Tahmin edilen işaretin adı
confidence = np.max(prediction) * 100  # En yüksek tahmin skorunu yüzdeye çevir
st.write(f"Güven skoru: %{confidence:.2f}")  # Güven skorunu göster