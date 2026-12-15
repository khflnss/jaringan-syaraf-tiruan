# Backpropagation

Implementasi satu langkah training neuron tunggal dari nol dengan NumPy (tanpa PyTorch atau TensorFlow): forward pass, backward pass dengan aturan rantai, update bobot, dan verifikasi dengan kalkulasi manual.

| File | Isi |
|---|---|
| `tugas_praktikum_5.ipynb` | Turunan fungsi aktivasi, class `SingleNeuron` dengan `forward()` dan `backward()`, satu training step, dan verifikasi manual |

## Cara menjalankan

Pasang library dari folder utama repo:

```bash
pip install -r requirements.txt
```

Buka notebook di VS Code (dengan ekstensi Jupyter) atau Google Colab, lalu jalankan semua sel.

## Hasil

Parameter awal: `w = 0.5`, `b = 0.1`, input `x = 2.0`, target `y = 1.0`, learning rate `0.5`.

| Besaran | Nilai |
|---|---|
| Prediksi awal | 0.7503 |
| Loss awal | 0.0312 |
| Gradien dL/dw | -0.09359 |
| Gradien dL/db | -0.04679 |
| Bobot baru (w) | 0.54679 |
| Bias baru (b) | 0.12340 |
| Loss baru | 0.0261 |

Hasil Python cocok dengan kalkulasi manual dan dengan gradien numerik.

## Konsep

Backpropagation memakai aturan rantai untuk menghitung gradien loss terhadap tiap parameter:

```
dL/dw = (dL/da) × (da/dz) × (dz/dw)
dL/db = (dL/da) × (da/dz) × (dz/db)
```

dengan `dL/da = a - y` (loss `½(a - y)²`), `da/dz = a(1 - a)` (sigmoid), `dz/dw = x`, dan `dz/db = 1`.

## Teknologi
- Python
- NumPy
- Jupyter Notebook