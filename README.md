# Jaringan Syaraf Tiruan dan Pembelajaran Mendalam

Kumpulan praktikum dan tugas mata kuliah Jaringan Syaraf Tiruan dan Pembelajaran Mendalam.

## Daftar Materi
- [Fungsi Aktivasi](fungsi-aktivasi/): dot product, net input, dan fungsi aktivasi (Step, Sigmoid, ReLU)
- [Single Layer Perceptron](single-layer-perceptron/): class Perceptron dari nol, decision boundary, dan uji gerbang logika AND, OR, XOR
- [Multi Layer Perceptron](multi-layer-perceptron/): MLP dua layer dari nol, forward propagation, XOR, dan collapse of linear layers
- [Fungsi Kerugian dan Optimasi](fungsi-kerugian-optimasi/): loss MSE, MAE, BCE, Gradient Descent, dan regresi linear dari nol
- [Backpropagation](backpropagation/): forward dan backward pass neuron tunggal dengan aturan rantai

## Struktur Repo

```
jaringan-syaraf-tiruan/
├── README.md
├── requirements.txt
├── fungsi-aktivasi/
│   ├── README.md
│   ├── praktikum_jst1.py
│   └── tugas_mandiri_1.ipynb
├── single-layer-perceptron/
│   ├── README.md
│   ├── tugas_praktikum_2.py
│   └── tugas_mandiri_2.ipynb
├── multi-layer-perceptron/
│   ├── README.md
│   ├── tugas_praktikum_3.ipynb
│   └── tugas_mandiri_3.ipynb
├── fungsi-kerugian-optimasi/
│   ├── README.md
│   ├── tugas_praktikum_4.ipynb
│   └── tugas_mandiri_4.ipynb
└── backpropagation/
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
python single-layer-perceptron/tugas_praktikum_2.py
```

File notebook (`.ipynb`) bisa dibuka lewat VS Code (dengan ekstensi Jupyter) atau Google Colab, lalu jalankan semua sel.

## Teknologi
- Python
- NumPy
- Matplotlib
- Jupyter Notebook