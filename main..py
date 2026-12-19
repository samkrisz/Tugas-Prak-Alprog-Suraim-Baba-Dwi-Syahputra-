
# Import module
from insurance import Policy, Claim

# Membuat instance Policy
nobita = Policy("Nobita", 20, 100000000)
shizuka = Policy("Shizuka", 25, 150000000)

# Menghitung premi
print("=== DORAEMON INSURANCE ===")

print("\nData Nobita")
print("Nama:", nobita.nama)
print("Usia:", nobita.usia)
print("Uang Pertanggungan:", nobita.uang_pertanggungan)
print("Premi:", nobita.hitung_premi())

print("\nData Shizuka")
print("Nama:", shizuka.nama)
print("Usia:", shizuka.usia)
print("Uang Pertanggungan:", shizuka.uang_pertanggungan)
print("Premi:", shizuka.hitung_premi())

# Membuat instance Claim
klaim1 = Claim(5000000)
klaim2 = Claim(10000000)
klaim3 = Claim(15000000)

# Menjumlahkan klaim
total_klaim = klaim1 + klaim2 + klaim3

# Menampilkan total klaim
print("\n=== TOTAL KLAIM ===")
print("Klaim 1:", klaim1.jumlah)
print("Klaim 2:", klaim2.jumlah)
print("Klaim 3:", klaim3.jumlah)
print("Total Klaim:", total_klaim.jumlah)
