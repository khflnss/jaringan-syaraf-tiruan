# Single Layer Perceptron

Implementasi class `Perceptron` dari nol menggunakan NumPy (tanpa Scikit-Learn atau PyTorch), diuji pada gerbang logika AND, OR, dan XOR, lengkap dengan visualisasi decision boundary.

| File | Isi |
|---|---|
| `tugas_praktikum_2.py` | Class Perceptron (inisialisasi, step function, predict, fit) dan uji coba AND, OR, XOR |
| `tugas_mandiri_2.ipynb` | Visualisasi decision boundary AND dan OR dengan Matplotlib, serta analisis kegagalan XOR |

## Cara menjalankan

Pasang library dari folder utama repo:

```bash
pip install -r requirements.txt
```

Jalankan skrip:

```bash
python tugas_praktikum_2.py
```

Untuk notebook, buka `tugas_mandiri_2.ipynb` di VS Code (dengan ekstensi Jupyter) atau Google Colab, lalu jalankan semua sel.

## Hasil

| Gerbang | Konvergen | Prediksi | Target | Bobot akhir | Bias akhir |
|---|---|---|---|---|---|
| AND | Epoch ke-4 | `[0 0 0 1]` | `[0 0 0 1]` | `[0.2 0.1]` | `-0.2` |
| OR | Epoch ke-4 | `[0 1 1 1]` | `[0 1 1 1]` | `[0.1 0.1]` | `-0.1` |
| XOR | Tidak konvergen | `[1 1 0 0]` | `[0 1 1 0]` | `[-0.1 0.0]` | `0.0` |

## Decision boundary

Garis pemisah dihitung dari bobot hasil training:

```
x2 = -(w1 / w2) * x1 - b / w2
```

- **AND:** `x2 = -2.00 * x1 + 2.00`
- **OR:** `x2 = -1.00 * x1 + 1.00`
- **XOR:** `w2 = 0`, sehingga rumus tidak bisa dihitung (pembagian dengan nol). Garis yang terbentuk hanya garis vertikal di `x1 = 0`.

## Analisis XOR

AND dan OR berhasil karena titik kelas 0 dan kelas 1 bisa dipisahkan oleh satu garis lurus (*linearly separable*). XOR gagal karena titik kelas 1 berada di (0,1) dan (1,0), sedangkan kelas 0 di (0,0) dan (1,1), sehingga tidak ada satu garis lurus yang bisa memisahkan keduanya. Buktinya:

1. Tidak muncul tulisan "Konvergen" selama 20 epoch.
2. Prediksi `[1 1 0 0]` berbeda dari target `[0 1 1 0]` (2 dari 4 titik salah).
3. Bobot akhir `w2 = 0`, sehingga garis decision boundary tidak bisa dibentuk dengan rumus di atas.

## Kesimpulan

Perceptron satu lapis hanya mampu membuat batas keputusan berupa garis lurus, sehingga tidak bisa menyelesaikan XOR. Dibutuhkan lapisan tersembunyi (Multi Layer Perceptron) agar batas keputusan bisa lebih kompleks.

## Teknologi
- Python
- NumPy
- Matplotlib