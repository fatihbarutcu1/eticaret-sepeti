# Evolving E-Commerce Cart

> **Konu D — E-Ticaret Sepeti**
>
> **Seçim gerekçesi:** İndirim sistemleri, gerçek bir e-ticaret yazılımında en sık değişen iş kurallarındandır; kampanya, kupon, sezonsal indirim gibi politikalar sürekli eklenir. Bu konu, *Açık/Kapalı Prensibi*nin (OCP) ihlal ediliyor olmasının somut acısını hissettiriyor: yeni bir indirim eklemek için var olan kodu kırmak zorunda kalıyoruz. Tasarım örüntülerinin bu acıyı nasıl iyileştirdiğini en net şekilde gösterebilecek konu olduğu için seçtim.

---

## 📌 Bu Proje Hakkında

Bu repository, **Yazılım Tasarım Örüntüleri** dersinin bireysel ödevi için hazırlanmıştır. Proje, üç faz boyunca evrim geçirir:

- **Faz 0** — Kasıtlı olarak kötü tasarlanmış başlangıç kodu + sorun analizi
- **Faz 1** — Creational örüntüler (Factory Method)
- **Faz 2** — Structural örüntüler (Decorator + Facade)
- **Faz 3** — Behavioral örüntüler (Strategy + Observer)

> Her faz için ayrı bir branch kullanılır: `phase-1`, `phase-2`, `phase-3`.
> Mimari diyagramlar ve AI etkileşim kayıtları `docs/` altındadır.

---

## 🚀 Çalıştırma

```bash
python3 src/cart.py
```

> **Not:** Faz 0'da kod tek dosyadan ibarettir; sonraki fazlarda modüler hale gelir.

---

## 📂 Repository Yapısı (Hedef)

```
.
├── README.md          ← Bu dosya
├── PROBLEMS.md        ← Başlangıç kodunun tasarım sorunları (Faz 0)
├── PATTERNS.md        ← Uygulanan örüntülerin detaylı belgelenmesi
├── src/               ← Kaynak kod
├── tests/             ← Birim testleri
├── docs/
│   ├── diagrams/      ← UML diyagramları (her faz için önce/sonra)
│   └── ai-log/        ← AI etkileşim kayıtları (phase1.md, phase2.md, phase3.md)
└── .github/workflows/ ← CI pipeline (Faz 3'te eklenir)
```

---

## 📅 Faz İlerlemesi

- [x] **Faz 0** — Başlangıç kodu + PROBLEMS.md
- [ ] **Faz 1** — Creational
- [ ] **Faz 2** — Structural
- [ ] **Faz 3** — Behavioral + CI
