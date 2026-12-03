# IFRS 15 Denetim Ajanı — Tasarım Dokümanı

Hazırlayan: Ayşe · Sürüm: 26.11.2026 · Canlı sürüm: Claude Docs (Ayşe paylaşır)

## Amaç ve kapsam

Ajan, bir şirketin hasılat kayıtlarını IFRS 15'e göre test eder, bulguları kanıtıyla raporlar ve düzeltme kaydı önerir; son kararı her zaman denetçi verir. İlk sürüm tek standarda (IFRS 15) odaklanır, aynı iskelet sonraki standartlara (IFRS 16, IFRS 9, IAS 12 vb.) taşınacak şekilde kurulur.

**Ajanın yapacakları**

- Büyük defter (GL) ve mizan (TB) verisini okuyup hasılat, ticari alacak, sözleşme varlığı/yükümlülüğü ve ilgili maliyet hesaplarını eşler.
- Beş adımlı modeli test prosedürlerine çevirip örneklem üzerinde uygular.
- Dönem sonu kesim (cut-off) riskli işlemleri belirler; karşı tarafa (müşteri, nakliyeci, satış ekibi) gönderilecek soru ve teyit taslaklarını hazırlar.
- Bulguları önem düzeyine göre sınıflar, düzeltme kaydı (AJE) önerir.
- İstenirse düzeltmeleri işleyerek çalışma mizanı (WTB) üretir.
- Sektöre özgü risk ve prosedür modüllerini çalıştırır.

**Yapmayacakları**

- Denetim görüşü vermez, kayıtları şirketin muhasebe sistemine kendisi işlemez.
- Karşı tarafa denetçi onayı olmadan e-posta veya teyit göndermez.
- Yargı gerektiren konularda (ör. değişken bedel kısıtı, asil/acente) tek başına karar vermez; gerekçeli öneri sunar ve insan onayı ister.

**Kullanıcılar:** bağımsız denetçiler, iç denetim ekipleri, IFRS dönüşümü yapan şirket finans ekipleri ve SMMM/YMM ofisleri.

## Ajan mimarisi

Tek bir Claude tabanlı orkestratör ajan (Claude Opus 5.5) işi yönetir; sayı hesaplayan her şey Python araçlarında kodla yapılır, ajan ise yorum, sınıflandırma ve soru yazar.

```
 Girdiler (GL, TB, sözleşme, fatura) ──► ORKESTRATÖR AJAN ◄── Bilgi tabanı (prosedürler, sektör modülü)
                                              │  ▲
                                   araç çağrısı │  │ sonuç
                                              ▼  │
 ┌──────────────── Araçlar: sayılar kodla hesaplanır, modelle tahmin edilmez ────────────────┐
 │ Veri okuma ve eşleme │ Örneklem seçimi        │ Kesim taraması (fatura–irsaliye)          │
 │ Yeniden hesaplama    │ Soru taslağı           │ WTB ve AJE motoru (dengeli kayıt)         │
 └──────────────────────────────────────────────┬─────────────────────────────────────────────┘
                                                ▼
              Karşı taraf ◄── DENETÇİ ONAYI (yargı, gönderim, düzeltme) ──► Çıktılar (bulgular, AJE, WTB, özet)
```

Veri büyük olduğu için ajan defteri okumaz, araçlara sorgu gönderir. Yargı gerektiren karar, karşı tarafa gönderim ve WTB'ye işleme adımları denetçi onayı bekler.

**Teknik seçimler**

- **Dil:** Python (pandas ile veri işleme, openpyxl ile XLSX çıktı).
- **Ajan altyapısı:** Başlangıçta Anthropic'in barındırdığı Claude Managed Agents kullanılır (kurulum yükü en az; beta, oturum süresi ayrıca faturalanır, oturum geçmişi silinene kadar saklanır). Alternatif olarak Claude API + araç kullanımıyla, kullanıcının kendi bilgisayarında ve kendi API anahtarıyla çalışan yerel bir sürüm de belgelenecek. İki sürüm aynı araçları ve prosedür dosyalarını paylaşır.
- **Prosedürler veri olarak:** test adımları kodda değil YAML/Markdown dosyalarında durur; Özlem kod bilmeden ekleyip düzeltebilir.
- **Alt ajanlar:** ilk sürümde yok. Sözleşme sayısı arttığında sözleşme okuma işi daha ucuz bir modelle (Claude Haiku 5.5) paralel çalıştırılabilir.
- **Yapılandırılmış çıktı:** bulgular ve AJE'ler sabit bir JSON şemasına göre üretilir; dengesiz kayıt üretilemez.
- **Kalite ölçümü:** `tests/` klasöründeki vaka seti her değişiklikte çalıştırılır; kaç beklenen bulgunun yakalandığı izlenir.

## Girdiler

| Girdi | Biçim | Zorunlu alanlar | Not |
| --- | --- | --- | --- |
| Büyük defter (GL) | CSV / XLSX | fiş no, tarih, hesap kodu, açıklama, borç, alacak, karşı taraf, belge no | Tam dönem + sonraki dönemin ilk 30–60 günü |
| Mizan (TB) | CSV / XLSX | hesap kodu, hesap adı, açılış, borç, alacak, kapanış | Cari ve önceki dönem |
| Hesap eşleme | YAML | yerel hesap → IFRS satırı | TDHP (600, 120, 340, 380, 480 vb.) hazır şablon |
| Sözleşmeler | PDF / DOCX | taraflar, edimler, fiyat, ödeme ve teslim koşulları | Örneklem için |
| Fatura / irsaliye listesi | CSV / XLSX | belge no, tarih, müşteri, tutar, teslim tarihi | Kesim testi için kritik |
| Satış iadeleri, iskontolar, primler | CSV / XLSX | müşteri, dönem, tutar, koşul | Değişken bedel testi için |
| Bağlam notu | Serbest metin | sektör, önemlilik düzeyi, para birimi, dönem | Denetçi doldurur |

## Adım 0: Başlangıç noktasının tespiti

Ajan, beş adıma geçmeden önce kayıtların hangi çerçeveye göre tutulduğunu tespit eder ve çalışma modunu seçer. Aynı işlem VUK defterinde bir "dönüşüm düzeltmesi", IFRS defterinde ise bir "hata" anlamına gelir. Başlangıç noktası denetçi onaylamadan ajan sonraki adımlara geçmez. Ayrıntı: `ifrs-15/procedures/step-0-baseline.md`, fark listeleri: `ifrs-15/baselines/`.

**Tespit:** bağlam notundaki beyan; veriden ipuçları (TDHP kodları, 122/322 reeskont, sözleşme varlığı/yükümlülüğü hesabı, ayrı IFRS düzeltme defteri, ASC 606 terminolojisi); önceki dönem tablolarının çerçeve beyanı. Ajan kanıtlı bir öneri sunar, denetçi onaylar.

| Başlangıç | Çalışma modu | Ajanın yaptığı |
| --- | --- | --- |
| VUK / TDHP yasal defter | Dönüşüm | IFRS 15 düzeltme katmanını sıfırdan kurar; VUK → IFRS kâr ve özkaynak mutabakatı |
| VUK + şirketin kendi IFRS düzeltmeleri | Dönüşüm testi | Düzeltmelerin tam ve doğru olduğunu test eder, eksikleri önerir |
| BOBİ FRS | Dönüşüm | VUK ile aynı akış, BOBİ FRS fark listesiyle |
| TFRS / IFRS | Uygunluk testi | Beş adım testlerini doğrudan uygular |
| US GAAP (ASC 606) | GAAP farkı testi | Beş adım testleri + ASC 606 – IFRS 15 fark listesi |

Dönüşüm modunda düzeltmeler "IFRS dönüşüm kaydı", uygunluk modunda "hata düzeltmesi (AJE)" olarak etiketlenir ve WTB'de ayrı sütunlarda gösterilir. Türkiye'deki şirketlerde IAS 29 / TMS 29 enflasyon düzeltmesinin uygulanıp uygulanmadığı işaretlenir (test kapsam dışı).

## Beş adımlı model: test prosedürleri

Ayrıntılı İngilizce sürüm: `ifrs-15/procedures/five-step-model.md`.

| Adım | Ajanın testi | Kanıt | Tipik bulgu |
| --- | --- | --- | --- |
| 1. Sözleşme (par. 9–21) | Onay, ticari öz, tahsilat olasılığı; birleştirme (17); değişiklikler (18–21) | Sözleşme, sipariş, tahsilat geçmişi | Tahsilatı olası olmayan müşteriye hasılat |
| 2. Edim yükümlülükleri (par. 22–30) | Sözleri listeler, ayrı edilebilirlik testi; hizmet niteliğindeki garantiler (B28–B33) | Sözleşme maddeleri, ürün kataloğu | Uzatılmış garanti hasılatının peşin alınması |
| 3. İşlem bedeli (par. 47–72) | Değişken bedel ve kısıt (56); önemli finansman bileşeni (60–65); müşteriye ödenen bedeller | Prim anlaşmaları, iade istatistikleri | Yıl sonu hacim primi karşılığının ayrılmaması |
| 4. Bedelin dağıtımı (par. 73–90) | SSP; iskontonun orantılı dağıtımı | Fiyat listeleri | Paket satışta tüm bedelin cihaza yazılması |
| 5. Hasılatın kaydı (par. 31–45) | Zamana yayılı / belirli an; tamamlanma yüzdesi; kontrol devri (38), Incoterms; bill-and-hold, konsinye | İrsaliye, nakliye belgesi, hakediş | Varış koşullu sevkiyatın dönem içinde hasılat yazılması |

Yatay testler: asil/acente (B34–B38), sözleşme elde etme maliyetleri (91–94), sözleşme varlığı/yükümlülüğü sunumu (105–109), dipnotlar (110–129).

## Dönemsellik (cut-off) testleri ve karşı taraf soruları

Ayrıntı: `ifrs-15/procedures/cut-off.md` ve `ifrs-15/templates/counterparty-questions.md`. Gönderim yalnızca denetçi onayıyla yapılır; yanıtlar "bekliyor / teyit edildi / fark var" durumuyla izlenir.

## Çıktılar

1. **Bulgu listesi:** bulgu no, adım, açıklama, IFRS 15 dayanağı, kanıt, tutar ve yön, önem düzeyi, güven, durum.
2. **Düzeltme kaydı önerileri (AJE/RJE):** dengeli borç/alacak, gerekçe, bulgu bağlantısı, vergi etkisi notu. Durumlar: önerildi → denetçi onayladı → yönetim kabul etti / düzeltilmemiş farklar (SUM).
3. **Çalışma mizanı (WTB):** hesap, kapanış, AJE, RJE, düzeltilmiş bakiye, IFRS satırı, önceki dönem, fark. Dengesiz WTB üretilmez; kayıtlar şirket sistemine değil WTB dosyasına işlenir.
4. **Yönetici özeti** ve **denetim izi**.

Örnek AJE:

```csv
AJE,Hesap,Açıklama,Borç,Alacak
AJE-07,600 Yurt içi satışlar,Kesim düzeltmesi F-07,1200000,
AJE-07,120 Alıcılar,Kesim düzeltmesi F-07,,1200000
AJE-07,153 Ticari mallar,Maliyetin geri alınması,800000,
AJE-07,621 Satılan ticari mallar maliyeti,Maliyetin geri alınması,,800000
```

## Sektör modülleri

| Sektör | Ana IFRS 15 riskleri | Ek prosedürler |
| --- | --- | --- |
| İnşaat ve taahhüt | Zamana yayılı hasılat, maliyet tahmini, hakediş–hasılat farkı, değişiklikler, ekonomik açıdan dezavantajlı sözleşmeler (IAS 37) | Tamamlanma yüzdesinin yeniden hesabı, tahmin geçmişinin geriye dönük testi |
| Yazılım ve SaaS | Lisans vs. hizmet, kurulum/özelleştirme, çok yıllık peşin tahsilat | Abonelik yayılımının yeniden hesabı, ertelenmiş gelir roll-forward |
| Perakende ve FMCG | İade hakkı, sadakat puanları, hacim primleri, listeleme bedelleri, konsinye | İade oranı analizi, puan yükümlülüğü, distribütör stok teyidi |
| Otomotiv ve dayanıklı tüketim | Garanti türü, geri alım taahhütleri, bayi teşvikleri, bill-and-hold | Geri alım opsiyonlu satış testi (B64–B76) |
| Gayrimenkul geliştirme | Kontrol devri zamanı, finansman bileşeni, kat karşılığı | Tapu/teslim tutanaklarıyla kesim |

İlk iki modül henüz seçilmedi.

## Repo yapısı ve lisans

Repo: `ifrs-agents` (henüz açılmadı). Standart klasörleri sıfır ekli: `ifrs-01`, `ifrs-09`, `ifrs-15`; IAS için `ias-12` vb. Repo içeriği İngilizce.

```
ifrs-agents/
├── README.md  LICENSE (Apache-2.0)  LICENSE-CONTENT (CC BY 4.0)  NOTICE  CONTRIBUTING.md
├── core/      ingest/ mapping/ wtb/ sampling/ reporting/
├── ifrs-01/   ifrs-09/   (ileride)
├── ifrs-15/   agent/ baselines/ procedures/ checklists/ templates/ sectors/ tests/
├── examples/  (yalnızca sentetik veri)
└── docs/
```

- Kod Apache-2.0, metodoloji/istem/şablonlar CC BY 4.0 (atıf şartı). Katkılar DCO (`Signed-off-by`) ile.
- IFRS metni IFRS Vakfı'nın telifindedir: repoda birebir alıntı yok, yalnızca paragraf atıfları ve kendi sözlerimizle açıklamalar.
- Gerçek şirket verisi repoya asla girmez.

## Özlem'in uzman incelemesi

Kontrol listesi: `REVIEW-CHECKLIST-TR.md`.

## Yol haritası

1. **Temel:** repo iskeleti, GL/TB okuyucu, TDHP eşleme, sentetik örnek defter, WTB motoru.
2. **IFRS 15 çekirdeği:** beş adım prosedürleri, kesim taramaları, bulgu ve AJE çıktısı, 10 vakalık test seti.
3. **Karşı taraf akışı ve sektörler:** soru/teyit taslakları, yanıt takibi, ilk iki sektör modülü.
4. **Yayın:** İngilizce README, katkı rehberi, sorumluluk reddi, herkese açık repo.
