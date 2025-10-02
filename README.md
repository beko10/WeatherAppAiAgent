# 🌤️ Weather AI Agent

Bu proje, **Google Gemini API** ve **OpenWeather API** kullanarak bir şehir için hava durumu bilgisini getiren basit bir **yapay zeka asistanıdır**.  
Kullanıcıdan gelen soruları anlayıp doğru şehre ait hava bilgisini almak için **function calling** özelliğini kullanır.  

---

## 🚀 Özellikler
- Kullanıcıdan doğal dilde hava durumu sorularını anlar.  
- OpenWeather API’den **sıcaklık, nem, açıklama** bilgilerini getirir.  
- Google Gemini API’nin **function calling** özelliğini kullanır.  
- Türkçe doğal dil sorularını destekler.  

---

## 📂 Proje Yapısı
```
WeatherAiAgent/
│── main.py             # Ana uygulama dosyası
│── requirements.txt    # Gerekli bağımlılıklar
│── .env.example        # Örnek ortam dosyası
│── README.md           # Proje dökümantasyonu
```

---

## 🔑 Ortam Değişkenleri
Kök dizinde bir `.env` dosyası oluşturun ve aşağıdaki değişkenleri tanımlayın:

```env
GEM_API_KEY=YOUR_GOOGLE_GEMINI_API_KEY
OPENWEATHER_API_KEY=YOUR_OPENWEATHER_API_KEY
```

⚠️ `.env` dosyası **.gitignore** içinde olduğu için GitHub’a gönderilmez.  
Anahtarları sadece kendi bilgisayarında saklamalısın.  

---

## 🛠️ Kurulum Adımları

### 1. Repo’yu klonla
```bash
git clone https://github.com/beko10/WeatherAppAiAgent.git
cd WeatherAppAiAgent
```

### 2. Sanal ortam oluştur
```bash
python -m venv .venv
```

### 3. Ortamı aktif et
- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\activate
  ```
- **Mac/Linux (bash/zsh):**
  ```bash
  source .venv/bin/activate
  ```

### 4. Bağımlılıkları yükle
```bash
pip install -r requirements.txt
```

### 5. `.env` dosyasını ayarla
`.env.example` dosyasını kopyalayıp `.env` olarak yeniden adlandır ve kendi API anahtarlarını gir.

---

## ▶️ Çalıştırma
```bash
python main.py
```

Program başladıktan sonra örnek sorular sorabilirsin:

```text
Sorunuz: İstanbul’da hava durumu nasıl?
Sorunuz: Ankara yarın hava nasıl olacak?
Sorunuz: İzmir hava?
```

Çıkmak için:
```text
q
```

---

## 📝 Örnek Çalışma
```
🌤️  Hava Durumu Asistanı
Çıkmak için 'q' yazın

Sorunuz: İstanbul’da hava durumu nasıl?
📍 İstanbul - bugün
🌤️  parçalı bulutlu
🌡️  18°C
💧 Nem: 62%
```

---

## 📌 Kullanılan Teknolojiler
- [Python 3.10+](https://www.python.org/)  
- [Google Gemini API](https://ai.google.dev/)  
- [OpenWeather API](https://openweathermap.org/api)  
- [python-dotenv](https://pypi.org/project/python-dotenv/)  
- [requests](https://pypi.org/project/requests/)  

---
