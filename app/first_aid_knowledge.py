from typing import Dict, Optional


DISCLAIMER = (
    "Bunlar genel ilk yardım bilgisidir, doktor tavsiyesi değildir. "
    "Durum ciddiyse hiç beklemeden 112'yi arayın."
)


TOPICS: Dict[str, Dict[str, str]] = {
    "kalp krizi": {
        "title": "Kalp krizi şüphesi",
        "steps": (
            "- Kişiyi oturt, sakin tut.\n"
            "- Sıkıştıran kıyafetleri gevşet.\n"
            "- Hemen 112'yi ara.\n"
            "- Bilinç kapanır ve nefes yoksa CPR başla."
        ),
    },
    "yanık": {
        "title": "Yanıkta ilk adımlar",
        "steps": (
            "- Bölgeyi 20 dk soğuk suyla soğut (buz kullanma).\n"
            "- Yüzük/saat varsa şişlik olmadan çıkar.\n"
            "- Temiz bezle kapat.\n"
            "- Diş macunu/yoğurt vb. sürme.\n"
            "- Derinse veya genişse 112."
        ),
    },
    "kanama": {
        "title": "Kanamada ilk yardım",
        "steps": (
            "- Temiz bezle direkt baskı uygula.\n"
            "- Mümkünse bölgeyi yukarıda tut.\n"
            "- Cisim batmışsa çıkarma.\n"
            "- Kanama durmuyorsa 112."
        ),
    },
    "boğulma": {
        "title": "Boğulma / nefes tıkanması",
        "steps": (
            "- Öksürüyorsa öksürmesini teşvik et.\n"
            "- Nefes alamıyorsa Heimlich uygula.\n"
            "- Bilinci kapanırsa 112 ara, nefes yoksa CPR."
        ),
    },
    "kırık": {
        "title": "Kırık çıkık burkulma",
        "steps": (
            "- Bölgeyi oynatma, sabit tut.\n"
            "- Buz torbasını dolaylı uygula (havluya sar).\n"
            "- Açık yara varsa temiz bezle kapat.\n"
            "- Kemiği yerine oturtmaya çalışma.\n"
            "- Şiddetli ağrıda veya şekil bozukluğunda 112."
        ),
    },
}


def normalize(text: str) -> str:
    return text.lower().strip()


def find_topic(user_text: str) -> Optional[Dict[str, str]]:
    text = normalize(user_text)

    for key, info in TOPICS.items():
        if key in text:
            return info

    keyword_map = {
        "kalp": "kalp krizi",
        "gogus agrisi": "kalp krizi",
        "göğüs ağrısı": "kalp krizi",
        "yanik": "yanık",
        "yandi": "yanık",
        "yandı": "yanık",
        "kan": "kanama",
        "kanama": "kanama",
        "bogul": "boğulma",
        "boğul": "boğulma",
        "nefes alamiyorum": "boğulma",
        "nefes alamıyorum": "boğulma",
        "kirik": "kırık",
        "kırık": "kırık",
    }

    for kw, topic_key in keyword_map.items():
        if kw in text and topic_key in TOPICS:
            return TOPICS[topic_key]

    return None


def generate_answer(user_text: str) -> Dict[str, str]:
    topic = find_topic(user_text)
    if topic:
        text = (
            f"Anladım, kısaca böyle yap:\n\n{topic['steps']}\n\n"
            f"Not: {DISCLAIMER}"
        )
        return {"title": topic["title"], "answer": text}

    return {
        "title": "Biraz daha detay ver",
        "answer": (
            "Tam durumu yakalayamadım. Mesela 'elim yandı', "
            "'şiddetli kanama var', 'nefes alamıyor' gibi daha net yazarsan daha iyi yönlendirebilirim.\n\n"
            f"Not: {DISCLAIMER}"
        ),
    }

