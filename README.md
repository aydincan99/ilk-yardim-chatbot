# İlk Yardım Chatbot

FastAPI tabanlı, kural odaklı ilk yardım yönlendirme chatbot'u. Kullanıcı mesajına göre konu eşleştirmesi yaparak kısa ve anlaşılır yönlendirme metni sunar; acil durumlarda 112 uyarısı içerir.

**Teknolojiler:** Python · FastAPI · Uvicorn · HTML/JS

---

## Geliştirici

**Aydın Candemiır**

---

## Özellikler

- Anahtar kelime tabanlı ilk yardım konu eşleştirme (kalp krizi, yanık, kanama, boğulma, kırık vb.)
- REST API (`POST /api/chat`) ve Swagger dokümantasyonu
- Tarayıcı tabanlı sade sohbet arayüzü
- Modüler mimari: API katmanı ve bilgi bankası ayrı modüllerde
- Tıbbi disclaimer — acil durumlarda profesyonel yardım uyarısı

> **Uyarı:** Bu uygulama tıbbi uzman görüşü yerine geçmez. Acil durumlarda **112**'yi arayın veya en yakın sağlık kuruluşuna başvurun.

---

## Gereksinimler

- Python 3.10 veya üzeri

---

## Kurulum

```bash
git clone https://github.com/aydincan99/ilk-yardim-chatbot.git
cd ilk-yardim-chatbot
python -m venv .venv
```

**Windows:** `.venv\Scripts\activate`  
**macOS / Linux:** `source .venv/bin/activate`

```bash
python -m pip install -U pip
python -m pip install -r requirements.txt
```

---

## Çalıştırma

```bash
uvicorn app.main:app --reload
```

| Adres | Açıklama |
|---|---|
| http://127.0.0.1:8000 | Web sohbet arayüzü |
| http://127.0.0.1:8000/docs | Swagger API dokümantasyonu |

### API örneği

```bash
curl -X POST http://127.0.0.1:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Yanık durumunda ne yapmalıyım?"}'
```

---

## Proje yapısı

| Dosya / klasör | Açıklama |
|---|---|
| `app/main.py` | FastAPI uygulaması ve HTTP endpoint'leri |
| `app/first_aid_knowledge.py` | Konu eşleştirme ve cevap üretimi |
| `static/index.html` | Web sohbet arayüzü |

---

## Lisans

Eğitim ve portfolyo amaçlıdır.
