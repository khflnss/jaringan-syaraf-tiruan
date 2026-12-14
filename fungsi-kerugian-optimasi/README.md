# Fungsi Kerugian dan Pengantar Optimasi

Implementasi fungsi loss (MSE, MAE, BCE) beserta gradiennya secara *vectorized* dengan NumPy, algoritma Gradient Descent dari nol, dan regresi linear yang dilatih dengan Gradient Descent.

| File | Isi |
|---|---|
| `tugas_praktikum_4.ipynb` | Fungsi loss dan gradien, loop Gradient Descent 1D, plot trajektori, dan eksperimen learning rate |
| `tugas_mandiri_4.ipynb` | Class `LinearRegressionGD`, perbandingan MSE vs MAE, dan Loss vs Epoch untuk 3 learning rate |

## Cara menjalankan

Pasang library dari folder utama repo:

```bash
pip install -r requirements.txt
```

Buka notebook di VS Code (dengan ekstensi Jupyter) atau Google Colab, lalu jalankan semua sel.

## Hasil

### Praktikum: Gradient Descent pada L(w) = w² - 4w + 5

| Learning rate | Loss akhir (10 epoch) | Status |
|---|---|---|
| 0.01 | 45.4887 | Konvergen (lambat) |
| 0.1 | 2.1529 | Konvergen |
| 1.05 | 356.8347 | Divergen (overshooting) |

Konvergen bila `|1 - 2·lr| < 1`, yaitu `0 < lr < 1`.

### Tugas mandiri: regresi linear y = 3x + 2 + noise

| Cost function | w | b | Loss akhir |
|---|---|---|---|
| MSE | 2.878 | 2.116 | 0.2017 |
| MAE | 2.820 | 2.152 | 0.3481 |

| Learning rate | MSE (loss akhir) | MAE (loss akhir) |
|---|---|---|
| 0.001 | 5.251 | 4.446 |
| 0.05 | 0.2017 | 0.3481 |
| 0.5 | 2.027e+12 (divergen) | 0.3481 |

## Kesimpulan

- Gradien MSE sebanding dengan besar error sehingga konvergensinya cepat di awal, sedangkan gradien MAE hanya bergantung pada tanda error sehingga langkahnya konstan dan lebih lambat.
- Learning rate terlalu kecil membuat training lambat, terlalu besar membuat loss meledak (overshooting). MAE lebih tahan terhadap learning rate besar karena besar gradiennya dibatasi.

## Teknologi
- Python
- NumPy
- Matplotlib
- Jupyter Notebook