# Jaringan Syaraf Tiruan dan Pembelajaran Mendalam

Kumpulan praktikum dan tugas mata kuliah Jaringan Syaraf Tiruan dan Pembelajaran Mendalam.

## Daftar Materi
1. [Fungsi Aktivasi](01-fungsi-aktivasi/): dot product, net input, dan fungsi aktivasi (Step, Sigmoid, ReLU)
2. [Single Layer Perceptron](02-single-layer-perceptron/): class Perceptron dari nol, decision boundary, dan uji gerbang logika AND, OR, XOR
3. [Multi Layer Perceptron](03-multi-layer-perceptron/): MLP dua layer dari nol, forward propagation, XOR, dan collapse of linear layers
4. [Fungsi Kerugian dan Optimasi](04-fungsi-kerugian-optimasi/): loss MSE, MAE, BCE, Gradient Descent, dan regresi linear dari nol
5. [Backpropagation](05-backpropagation/): forward dan backward pass neuron tunggal dengan aturan rantai

## Struktur Repo

```
jaringan-syaraf-tiruan/
├── README.md
├── requirements.txt
├── 01-fungsi-aktivasi/
│   ├── README.md
│   ├── tugas_mandiri_1.ipynb
│   └── tugas_praktikum_1.py
├── 02-single-layer-perceptron/
│   ├── README.md
│   ├── tugas_mandiri_2.ipynb
│   └── tugas_praktikum_2.py
├── 03-multi-layer-perceptron/
│   ├── README.md
│   ├── tugas_mandiri_3.ipynb
│   └── tugas_praktikum_3.ipynb
├── 04-fungsi-kerugian-optimasi/
│   ├── README.md
│   ├── tugas_mandiri_4.ipynb
│   └── tugas_praktikum_4.ipynb
└── 05-backpropagation/
    ├── README.md
    └── tugas_praktikum_5.ipynb
```

## Cara Menjalankan

Pasang library yang dibutuhkan:

```bash
pip install -r requirements.txt
```

Lalu jalankan file Python di folder materi yang diinginkan, misalnya:

```bash
python 02-single-layer-perceptron/tugas_praktikum_2.py
```

File notebook (`.ipynb`) bisa dibuka lewat VS Code (dengan ekstensi Jupyter) atau Google Colab, lalu jalankan semua sel.

## Teknologi
- Python
- NumPy
- Matplotlib
- Jupyter Notebook