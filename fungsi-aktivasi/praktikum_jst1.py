import numpy as np

# ===== Praktikum 1: Membuat Vector & Matrix di NumPy =====
# Membuat vektor input (x)
x = np.array([2.0, 3.0])

# Membuat vektor bobot (w)
w = np.array([0.5, -0.2])

# Mendefinisikan bias
b = 0.1

print("Input X:", x)
print("Bobot W:", w)


# ===== Praktikum 2: Operasi Dot Product & Net Input =====
# Menghitung kombinasi linear (z) secara vectorized
z = np.dot(w, x) + b

print("Nilai Net Input (z):", z)
# Output terbukti sama dengan hitungan manual: 0.5


# ===== Praktikum 3: Membuat Fungsi Aktivasi Step di Python =====
def binary_step(z):
    return 1 if z >= 0 else 0


# Mendapatkan output final neuron
output = binary_step(z)
print("Output Akhir Neuron (y):", output)