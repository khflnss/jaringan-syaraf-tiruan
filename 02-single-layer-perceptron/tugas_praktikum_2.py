import numpy as np


# ===== Kode 1: Inisialisasi Kelas Perceptron =====
class Perceptron:
    def __init__(self, learning_rate=0.1, max_epochs=100):
        self.lr = learning_rate
        self.max_epochs = max_epochs
        self.weights = None
        self.bias = None

    # ===== Kode 2: Fungsi Aktivasi & Inference =====
    def step_function(self, z):
        return np.where(z >= 0, 1, 0)

    def predict(self, X):
        net_input = np.dot(X, self.weights) + self.bias
        return self.step_function(net_input)

    # ===== Kode 3: Metode Pelatihan (fit) =====
    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0.0

        for epoch in range(self.max_epochs):
            errors_in_epoch = 0
            for idx, x_i in enumerate(X):
                linear_output = np.dot(x_i, self.weights) + self.bias
                y_predicted = self.step_function(linear_output)

                error = y[idx] - y_predicted
                update = self.lr * error

                self.weights += update * x_i
                self.bias += update

                if error != 0:
                    errors_in_epoch += 1

            if errors_in_epoch == 0:
                print(f"Konvergen pada Epoch ke-{epoch + 1}")
                break


# ===== Kode 4: Uji Coba Gerbang Logika AND =====
X_and = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y_and = np.array([0, 0, 0, 1])

model_and = Perceptron(learning_rate=0.1, max_epochs=20)
model_and.fit(X_and, y_and)

print("Hasil Prediksi AND:", model_and.predict(X_and))
print("Bobot Akhir:", model_and.weights)
print("Bias Akhir:", model_and.bias)


# ===== Kode 5: Uji Coba Gerbang Logika OR =====
X_or = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y_or = np.array([0, 1, 1, 1])

model_or = Perceptron(learning_rate=0.1, max_epochs=20)
model_or.fit(X_or, y_or)

print("Hasil Prediksi OR:", model_or.predict(X_or))


# ===== Kode 6: Uji Coba Gerbang Logika XOR (Membuktikan Kegagalan) =====
X_xor = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y_xor = np.array([0, 1, 1, 0])

model_xor = Perceptron(learning_rate=0.1, max_epochs=20)
model_xor.fit(X_xor, y_xor)

print("Hasil Prediksi XOR:", model_xor.predict(X_xor))
# Amati bahwa model TIDAK AKAN konvergen dan hasilnya selalu salah!