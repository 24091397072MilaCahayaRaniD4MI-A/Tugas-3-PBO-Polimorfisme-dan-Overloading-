class Kalkulator:
    def hitung(self, a=None, b=None, c=None):
        if a is not None and b is not None and c is None:
            # Menjumlahkan 2 angka
            return a + b
        elif a is not None and b is not None and c is not None:
            # Menjumlahkan 3 angka
            return a + b + c
        else:
            # Jika parameter kurang
            return "Error: Masukkan minimal 2 angka."

# Membuat objek dari kelas Kalkulator
k = Kalkulator()

# Pemanggilan input dari pengguna
print("=== Program Kalkulator ===")

# Input 2 angka
x = int(input("Masukkan angka pertama: "))
y = int(input("Masukkan angka kedua: "))
print("Hasil penjumlahan 2 angka:", k.hitung(x, y))

# Input 3 angka
x = int(input("\nMasukkan angka pertama: "))
y = int(input("Masukkan angka kedua: "))
z = int(input("Masukkan angka ketiga: "))
print("Hasil penjumlahan 3 angka:", k.hitung(x, y, z))
