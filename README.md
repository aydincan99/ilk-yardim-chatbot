# İlk Yardım Sohbet Uygulaması (Python + FastAPI)

Bu proje, orta seviye bir portfolyo projesi olarak hazırlanmış basit bir ilk yardım sohbet uygulamasıdır. Kullanıcı mesajına göre uygun konu eşleştirilir ve kısa bir yönlendirme metni döndürülür.

## Özellikler

- Basit ve anlaşılır Python mimarisi
- `FastAPI` ile REST API (JSON tabanlı)
- Tarayıcıdan kullanılabilen sade sohbet arayüzü
- Kolayca GitHub'a push edilebilecek dosya yapısı

## Kurulum

```bash
pip install -r requirements.txt
```

## Çalıştırma

```bash
uvicorn app.main:app --reload
```

Ardından tarayıcıdan şu adrese gidin:

- API dokümantasyonu: `http://127.0.0.1:8000/docs`
- Basit web arayüzü: `http://127.0.0.1:8000`

## Proje Yapısı

- `app/main.py` – FastAPI uygulaması ve HTTP endpoint'leri
- `app/first_aid_knowledge.py` – Konu eşleştirme ve cevap üretimi
- `static/index.html` – Sade web arayüzü

## Uyarı

Bu chatbot **tıbbi uzman görüşü yerine geçmez**. Acil durumlarda mutlaka acil servisi arayın veya en yakın sağlık kuruluşuna başvurun.

