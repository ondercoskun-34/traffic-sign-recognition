# Traffic Sign Recognition – CNN

## Projenin Amacı

Bu projede, GTSRB veri seti kullanılarak 43 farklı trafik işaretini sınıflandıran bir CNN modeli geliştirilmiştir. Eğitilen model, Streamlit web uygulamasına entegre edilmiştir.

## Veri Seti

- German Traffic Sign Recognition Benchmark (GTSRB)
- Sınıf sayısı: 43
- Bağımsız test görüntüsü: 12.630
- Görüntü boyutu: 64 × 64 piksel
- Renk formatı: RGB

## Model Performansı

| Metrik | Sonuç |
|---|---:|
| Accuracy | %93,73 |
| Weighted Precision | %94 |
| Weighted Recall | %94 |
| Weighted F1-Score | %94 |
| Doğru tahmin | 11.838 |
| Yanlış tahmin | 792 |

## Kullanılan Teknolojiler

- Python
- TensorFlow ve Keras
- OpenCV
- NumPy
- Pandas
- Scikit-learn
- Matplotlib ve Seaborn
- Streamlit

## Proje Dosyaları

- `app.py`: Streamlit web uygulaması
- `traffic_sign.keras`: Eğitilmiş CNN modeli
- `requirements.txt`: Gerekli kütüphaneler
- `README.md`: Proje açıklaması

## Uygulamanın Çalıştırılması

Gerekli kütüphanelerin kurulması:

`pip install -r requirements.txt`

Streamlit uygulamasının başlatılması:

`streamlit run app.py`

Kullanıcı tarafından yüklenen trafik işareti görüntüsü sınıflandırılarak tahmin sonucu ve modelin güven skoru gösterilir.

## Canlı Uygulama

[Trafik İşareti Tanıma Uygulaması](https://onder-traffic-sign-recognition.streamlit.app)

## Geliştirici

Önder Coşkun
