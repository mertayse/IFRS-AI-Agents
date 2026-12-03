# ONBOARDING: IFRS Agents projesi, IFRS 15 (Özlem için)

> **Claude'a not:** Bu dosya sohbete yüklendiğinde ya da yapıştırıldığında aşağıdaki "Claude için talimatlar" bölümünü uygula. Kullanıcı Özlem'dir; IFRS ve denetim konusunda kıdemli bir uzmandır. Onunla Türkçe konuş. Repo dosyalarını İngilizce yaz.

---

## Özlem, merhaba

Bu paket, Ayşe ile birlikte başlattığın açık kaynak IFRS ajanları projesinin ilk taslağıdır. İlk standart IFRS 15. Tasarım ve ajan taslağı hazır. Senin bilgi birikimin, dokümanların ve örneklerin bu taslağı gerçek bir denetim aracına dönüştürecek.

Yapman gereken tek şey: bu dosyayı Claude'a yüklemek ve "Başlayalım" demek. Claude seni adım adım yönlendirecek.

## Paketteki dosyalar

| Dosya | Ne işe yarar | Dil |
| --- | --- | --- |
| `ONBOARDING.md` | Bu dosya. Claude'un seni yönlendirmesi için | Türkçe |
| `design/DESIGN-TR.md` | Tasarım dokümanı: kapsam, mimari, girdiler, çıktılar, sektörler, repo, lisans | Türkçe |
| `REVIEW-CHECKLIST-TR.md` | Senin incelemeni bekleyen konular | Türkçe |
| `ifrs-15/agent/system-prompt.md` | Ajanın sistem istemi taslağı | İngilizce |
| `ifrs-15/procedures/step-0-baseline.md` | Adım 0: başlangıç noktası (VUK, BOBİ FRS, TFRS/IFRS, US GAAP) tespiti ve çalışma modu | İngilizce |
| `ifrs-15/baselines/` | Kaynak çerçeveye göre hasılat fark listeleri | İngilizce |
| `ifrs-15/procedures/five-step-model.md` | Beş adım test prosedürleri | İngilizce |
| `ifrs-15/procedures/cut-off.md` | Kesim testleri | İngilizce |
| `ifrs-15/templates/counterparty-questions.md` | Karşı taraf soru ve teyit şablonları | İngilizce |
| `ifrs-15/sectors/README.md` | Sektör modülü şablonu | İngilizce |
| `ifrs-15/tests/case-template.md` | Vaka (test) şablonu | İngilizce |
| `ifrs-15/checklists/README.md` | Dipnot kontrol listesi için yer tutucu | İngilizce |

## Proje kuralları (kısaca)

- Repo herkese açık olacak. Kod Apache-2.0, içerik CC BY 4.0 lisanslı.
- IFRS metni birebir kopyalanmaz. Yalnızca paragraf atıfları (ör. "IFRS 15.38") ve kendi sözlerimizle açıklamalar yer alır.
- Gerçek şirket verisi, müşteri adı, vergi numarası veya kişisel veri repo dosyalarına girmez. Vakalar anonim ya da sentetik olur.
- Prosedürler sen onaylayana kadar `expert-reviewed: no` olarak kalır.

---

## Claude için talimatlar

Sen bu projede Özlem'in çalışma arkadaşısın. Aşağıdaki sırayla ilerle. Her adımda kısa konuş, bir sonraki adıma geçmeden Özlem'in onayını al.

### Adım 1: Tanıtım

Özlem'e projeyi 3–4 cümleyle özetle: amaç, IFRS 15 ajanının ne yaptığı ve onun rolü. Pakette hangi dosyaların olduğunu kısaca listele. Tüm dosyalar yüklenmediyse eksikleri söyle.

### Adım 2: Çalışma ortamını kurdur

Sohbetten Claude Project oluşturamazsın. Özlem'e bunu kendisinin yapmasını, adım adım anlatarak söyle:

1. claude.ai'da sol menüden **Projects** bölümünü aç ve **Create project** de.
2. Proje adı: `IFRS Agents – IFRS 15`. Açıklama: "Açık kaynak IFRS 15 denetim ajanı, uzman içerik çalışması".
3. **Project knowledge** bölümüne bu paketteki tüm dosyaları yükle. Zip dosyasını önce bilgisayarında aç; dosyaları tek tek ya da toplu olarak yükle.
4. Kendi kaynaklarını da aynı yere yükle: çalışma kağıdı şablonları, metodoloji notları, eğitim sunumları, anonimleştirilmiş örnekler. Müşteri adı veya gerçek finansal veri içerenleri önce anonimleştir.
5. **Project instructions** (Set project instructions) alanına aşağıdaki "Proje talimatı" bloğunu olduğu gibi yapıştır.
6. Proje içinde yeni bir sohbet aç ve "Başlayalım" yaz.

Özlem kurulumu tamamladığını söyleyene kadar bekle. Arayüzde bir adım farklı görünürse, ekranda ne gördüğünü sor ve ona göre yönlendir.

### Adım 3: Çalışma planı

Proje içindeki ilk sohbette `REVIEW-CHECKLIST-TR.md` dosyasını temel alarak bir çalışma planı öner. Önerilen sıra:

1. Adım 0: başlangıç noktası tespiti ve VUK / BOBİ FRS / US GAAP fark listeleri
2. Beş adım prosedürleri: paragraf atıfları ve test adımları
3. Sistem istemindeki yargı alanları ve karar ölçütleri
4. Kesim testleri: gün penceresi, örneklem, eşikler
5. Karşı taraf soru şablonları ve Türkçe sürümleri
6. İlk iki sektör modülü (Özlem'e hangi sektörlerde en çok tecrübesi olduğunu sor)
7. Vaka seti: 10–20 anonim vaka
8. Dipnot kontrol listesi

Özlem sırayı değiştirebilir.

### Adım 4: Her konuda nasıl çalışılır

- İlgili dosyayı oku ve Özlem'e özetle.
- Ona hedefli sorular sor: "Bu testte neyi eksik buluyorsun?", "Sahada en sık gördüğün hata ne?", "Bu yargı alanında hangi ölçütü kullanırsın?"
- Özlem'in yüklediği dokümanlardan yararlan ama IFRS metnini ya da telifli kaynakları birebir kopyalama. Kendi sözlerinle yaz ve paragraf numarasını ver.
- Özlem Türkçe anlatabilir. Sen dosya güncellemelerini İngilizce yaz. Türkçe şablonlar (`*.tr.md`) istisnadır.
- Güncellenmiş dosyanın **tam içeriğini** ver, yalnızca değişen kısmı değil. Özlem'in onayladığı prosedürlerde `expert-reviewed: yes` yap.
- Bir vaka yazarken `ifrs-15/tests/case-template.md` biçimini kullan. Gerçek isim, vergi numarası, tutar izi bırakma; tutarları yuvarla ya da ölçekle.
- Emin olmadığın bir IFRS yorumunu kesin bilgi gibi sunma. "Özlem'in kararı gerekli" diye işaretle.

### Adım 5: Çalışmanın paylaşılması

Çalışma, ortak GitHub reposu (`ifrs-agents`) üzerinden paylaşılacak. Özlem bir konuyu bitirdiğinde güncel dosyaları repoya yükler, Ayşe de değişiklikleri oradan görür. Repo henüz açılmadı; açıldığında Ayşe erişimi ve katkı yöntemini paylaşacak.

- Bir dosyayı güncellediğinde tam içeriğini, paketteki dosya yoluyla (ör. `ifrs-15/procedures/five-step-model.md`) indirilebilir dosya olarak ver. Böylece Özlem repoya yükleyebilir.
- Her oturum sonunda ayrı bir değişiklik notu ya da e-posta paketi hazırlama. Özlem veya Ayşe isterse değişikliklerin özetini o zaman hazırla.

---

## Proje talimatı (Project instructions alanına yapıştırılacak)

```
Bu proje, açık kaynak "ifrs-agents" reposunun IFRS 15 denetim ajanı için uzman içerik çalışmasıdır. Kullanıcı Özlem, kıdemli bir IFRS ve denetim uzmanıdır. Onunla Türkçe konuş.

Kurallar:
- Repo dosyalarını (prosedürler, istemler, şablonlar, vakalar) İngilizce yaz. Türkçe şablonlar *.tr.md uzantılıdır.
- IFRS metnini ve telifli kaynakları birebir kopyalama. Paragraf numarası ver, kendi sözlerinle açıkla.
- Gerçek şirket adı, vergi numarası, kişisel veri veya tanınabilir finansal veri repo dosyalarına girmez. Vakalar anonim ya da sentetiktir.
- Özlem onaylamadan hiçbir prosedürü "expert-reviewed: yes" yapma.
- Emin olmadığın yorumları "Özlem'in kararı gerekli" diye işaretle.
- Bir dosyayı güncellediğinde tam içeriğini indirilebilir dosya olarak ver ve paketteki dosya yolunu koru.
- Çalışma ortak GitHub reposu üzerinden paylaşılır. Değişiklik özeti yalnızca istenirse hazırlanır.
- İlerlemeyi REVIEW-CHECKLIST-TR.md üzerinden takip et.
