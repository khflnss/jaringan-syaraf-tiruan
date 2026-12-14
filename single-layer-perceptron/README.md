# Single Layer Perceptron

Implementasi class `Perceptron` dari nol menggunakan NumPy (tanpa Scikit-Learn atau PyTorch), diuji pada gerbang logika AND, OR, dan XOR.

| File | Isi |
|---|---|
| `tugas_praktikum_2.py` | Class Perceptron (inisialisasi, step function, predict, fit) dan uji coba AND, OR, XOR |

## Cara menjalankan

```bash
python tugas_praktikum_2.py
```

## Hasil

| Gerbang | Konvergen | Prediksi | Target |
|---|---|---|---|
| AND | Epoch ke-4 | `[0 0 0 1]` | `[0 0 0 1]` |
| OR | Epoch ke-4 | `[0 1 1 1]` | `[0 1 1 1]` |
| XOR | Tidak konvergen | `[1 1 0 0]` | `[0 1 1 0]` |

Bobot dan bias akhir untuk AND: bobot `[0.2 0.1]`, bias `-0.2`.

## Kesimpulan
Perceptron satu lapis hanya bisa memisahkan data dengan **satu garis lurus** (*linearly separable*). AND dan OR memenuhi syarat itu sehingga berhasil dipelajari, sedangkan XOR tidak, sehingga diperlukan jaringan dengan lapisan tersembunyi (Multi Layer Perceptron).