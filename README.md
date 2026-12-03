# IFRS AI Agents

IFRS (Uluslararası Finansal Raporlama Standartları) süreçleri için yapay zekâ ajanları.

## Klasör yapısı

```
IFRS-AI-Agents/
├── ifrs-15/           # IFRS 15 ajanı: sistem istemi, prosedürler, fark listeleri, şablonlar
│   ├── agent/         # Ajanın sistem istemi
│   ├── procedures/    # Adım 0 (başlangıç çerçevesi), beş adım modeli, kesim testleri
│   ├── baselines/     # VUK, BOBİ FRS, US GAAP (ASC 606) → IFRS 15 fark listeleri
│   ├── templates/     # Karşı taraf soru ve teyit şablonları
│   ├── sectors/       # Sektör modülleri
│   ├── checklists/    # Dipnot kontrol listesi
│   └── tests/         # Vaka şablonu
├── design/            # Tasarım dokümanı (DESIGN-TR.md)
├── ONBOARDING.md      # Uzman katkıcı için başlangıç rehberi
├── REVIEW-CHECKLIST-TR.md  # Uzman incelemesi bekleyen konular
├── src/ifrs_agents/   # Ajan kodları
├── tests/             # Testler
├── docs/              # Dokümantasyon ve notlar
├── data/              # Yerel veri (Git'e yüklenmez)
├── .env.example       # Ortam değişkenleri şablonu
└── requirements.txt   # Python bağımlılıkları
```

## Standartlar

| Standart | Durum | Klasör |
| --- | --- | --- |
| IFRS 15 Müşteri Sözleşmelerinden Hasılat | Taslak, uzman incelemesi bekleniyor | [`ifrs-15/`](ifrs-15/) |

Tasarım için [`design/DESIGN-TR.md`](design/DESIGN-TR.md), katkı için [`ONBOARDING.md`](ONBOARDING.md) ve [`REVIEW-CHECKLIST-TR.md`](REVIEW-CHECKLIST-TR.md) dosyalarına bakın.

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
