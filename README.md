# KAAN 3B Modeli

Türkiye'nin millî muharip uçağı **KAAN**'ın ücretsiz 3B modeli. **BELMET Bilim Platformu** hazırladı.

![KAAN, üstten](gorseller/1_ust.png)

| Alttan | Oyuncak sürüm |
|---|---|
| ![KAAN, alttan](gorseller/2_alt.png) | ![Oyuncak KAAN](gorseller/3_oyuncak.png) |

## Dosyalar

| Dosya | Ne işe yarar |
|---|---|
| [`model/kaan.glb`](model/kaan.glb) | Ayrıntılı model, dokuları içinde. Blender, Unity, Unreal, Godot ve web için |
| [`model/kaan.blend`](model/kaan.blend) | Aynı modelin Blender dosyası |
| [`model/kaan_oyuncak.glb`](model/kaan_oyuncak.glb) | Sade, beyaz ve kırmızı oyuncak sürüm |
| [`model/kaan_oyuncak.blend`](model/kaan_oyuncak.blend) | Oyuncak sürümün Blender dosyası |
| [`model/kaan_oyuncak_15cm.stl`](model/kaan_oyuncak_15cm.stl) | 3B yazıcı için, 15 cm uzunluğunda. Kapalı yüzey, ama henüz basılıp denenmedi |

Bir dosyayı indirmek için adına, sonra sağ üstteki indirme düğmesine basın.

## Model hakkında

- Ölçüler gerçek uçağa göre: yaklaşık 21 m uzunluk, 14 m kanat açıklığı. 1 birim = 1 metre.
- Ayrıntılı model 2.124 yüzden oluşur.
- Dış biçim herkese açık görüntülere bakılarak çıkarıldı. **Yüzeydeki kapaklar ve panel çizgileri temsilîdir**, teknik çizim değildir.
- Bu, bağımsız bir çalışmadır. TUSAŞ ya da Millî Savunma Bakanlığı'nın resmî modeli değildir.

## Yeniden üretmek

Model de dokular da kodla üretilir. Python (numpy, opencv-python) ve Blender 5 gerekir:

```
cd kaynak
python doku.py
blender -b --factory-startup --python uret.py
```

## Lisans

- **Model, dokular ve görseller:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.tr). Ticari işler dahil kullanabilir, değiştirebilirsiniz. Kaynak gösterin: "KAAN 3B Modeli, BELMET Bilim Platformu".
- **Kod (`kaynak/`):** MIT, bkz. [LICENSE](LICENSE).

---

**English:** Free, unofficial 3D model of KAAN, Türkiye's national combat aircraft, by BELMET Bilim Platformu. True to the real length and wingspan (about 21 × 14 m); surface panels are illustrative. Model CC BY 4.0, code MIT.

Instagram: [@belmetbilimplatformu](https://www.instagram.com/belmetbilimplatformu)
