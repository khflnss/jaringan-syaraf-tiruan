# Multi Layer Perceptron

Implementasi Multi Layer Perceptron (MLP) dua layer dari nol menggunakan NumPy: forward propagation, aktivasi non-linear, dan visualisasi decision boundary pada kasus XOR.

| File | Isi |
|---|---|
| `tugas_praktikum_3.ipynb` | Fungsi aktivasi, class `MLP2Layer`, forward propagation, uji XOR, dan decision boundary |
| `tugas_mandiri_3.ipynb` | Bukti eksperimental *collapse of linear layers*: ReLU vs tanpa aktivasi (4 neuron hidden) |

## Cara menjalankan

Pasang library dari folder utama repo:

```bash
pip install -r requirements.txt
```

Buka notebook di VS Code (dengan ekstensi Jupyter) atau Google Colab, lalu jalankan semua sel.

## Hasil

### Tugas praktikum (2 neuron hidden, ReLU)

| Bobot | Prediksi | Akurasi |
|---|---|---|
| Sesuai slide (`b1 = [-0.5, -1.5]`) | `[0 1 1 1]` | 75% |
| Disesuaikan (`b1 = [0, -1]`) | `[0 1 1 0]` | 100% |

Dengan bobot dari slide, titik (1,1) salah karena `Z2 = 0` sehingga sigmoid bernilai 0,5 dan dibulatkan ke kelas 1.

### Tugas mandiri (4 neuron hidden)

| Aktivasi hidden | Prediksi | Akurasi |
|---|---|---|
| ReLU | `[0 1 1 0]` | 100% |
| Linear (tanpa aktivasi) | `[0 0 0 0]` | 50% |

## Collapse of Linear Layers

Tanpa aktivasi non-linear, dua layer setara dengan satu layer linear:

```
Z2 = (X·W1 + b1)·W2 + b2 = X·(W1·W2) + (b1·W2 + b2)
```

Sehingga menambah layer atau neuron tidak menambah kemampuan model. Pada eksperimen ini, bobot efektifnya `[0, 0]` dan bias efektifnya `-1`, jadi output konstan untuk semua input.

## Kesimpulan

Fungsi aktivasi non-linear (misalnya ReLU) yang membuat MLP mampu memisahkan data yang tidak *linearly separable* seperti XOR, sesuatu yang tidak bisa dilakukan Single Layer Perceptron.

## Teknologi
- Python
- NumPy
- Matplotlib
- Jupyter Notebook