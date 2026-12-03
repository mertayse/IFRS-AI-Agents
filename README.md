# IFRS AI Agents

IFRS (Uluslararası Finansal Raporlama Standartları) süreçleri için yapay zekâ ajanları.

## Klasör yapısı

```
IFRS-AI-Agents/
├── src/ifrs_agents/   # Ajan kodları
├── tests/             # Testler
├── docs/              # Dokümantasyon ve notlar
├── data/              # Yerel veri (Git'e yüklenmez)
├── .env.example       # Ortam değişkenleri şablonu
└── requirements.txt   # Python bağımlılıkları
```

## Kurulum

```bash
git clone https://github.com/mertayse/IFRS-AI-Agents.git
cd IFRS-AI-Agents
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env   # macOS/Linux: cp .env.example .env
```

Ardından `.env` dosyasına kendi API anahtarlarını yaz. `.env` dosyası Git'e yüklenmez.
