# Evolving E-Commerce Cart

> **Konu D — E-Ticaret Sepeti**
>
> **Seçim gerekçesi:** İndirim sistemleri, gerçek bir e-ticaret yazılımında en sık değişen iş kurallarındandır; kampanya, kupon, sezonsal indirim gibi politikalar sürekli eklenir. Bu konu, *Açık/Kapalı Prensibi*nin (OCP) ihlal ediliyor olmasının somut acısını hissettiriyor: yeni bir indirim eklemek için var olan kodu kırmak zorunda kalıyoruz. Tasarım örüntülerinin bu acıyı nasıl iyileştirdiğini en net şekilde gösterebilecek konu olduğu için seçtim.

---

## 📌 Bu Proje Hakkında

Bu repository, **Yazılım Tasarım Örüntüleri** dersinin bireysel ödevi için hazırlanmıştır. Proje, üç faz boyunca evrim geçirir:

- **Faz 0** — Kasıtlı olarak kötü tasarlanmış başlangıç kodu + sorun analizi
- **Faz 1** — Creational örüntüler (Factory Method) ✅
- **Faz 2** — Structural örüntüler (Decorator + Facade)
- **Faz 3** — Behavioral örüntüler (Strategy + Observer)

> Her faz için ayrı bir branch kullanılır: `phase-1`, `phase-2`, `phase-3`.
> Mimari diyagramlar ve AI etkileşim kayıtları `docs/` altındadır.

---

## 🚀 Çalıştırma

```bash
python src/cart.py
```

---

## 📂 Repository Yapısı

```
.
├── README.md                  ← Bu dosya
├── PROBLEMS.md                ← Başlangıç kodunun tasarım sorunları (Faz 0)
├── PATTERNS.md                ← Uygulanan örüntülerin detaylı belgelenmesi
├── src/
│   ├── cart.py                ← ShoppingCart
│   └── discounts/             ← Faz 1: Discount hiyerarşisi + Factory
│       ├── base.py
│       ├── percentage.py
│       ├── fixed.py
│       ├── coupon.py
│       ├── bogo.py
│       └── factory.py
├── docs/
│   ├── diagrams/              ← UML diyagramları (her faz için önce/sonra)
│   └── ai-log/                ← AI etkileşim kayıtları
│       └── phase1.md
└── .github/workflows/         ← CI pipeline (Faz 3'te eklenir)
```

---

## 📅 Faz İlerlemesi

- [x] **Faz 0** — Başlangıç kodu + PROBLEMS.md
- [x] **Faz 1** — Creational (Factory Method) — Closes #1
- [ ] **Faz 2** — Structural
- [ ] **Faz 3** — Behavioral + CI

---

## 🧩 Uygulanan Örüntüler (Şu Ana Kadar)

| Faz | Örüntü | Kategori | Dosya |
|-----|--------|----------|-------|
| 1 | Factory Method (Simple Factory varyantı) | Creational | `src/discounts/factory.py` |

Detaylı açıklamalar için: [`PATTERNS.md`](./PATTERNS.md)
