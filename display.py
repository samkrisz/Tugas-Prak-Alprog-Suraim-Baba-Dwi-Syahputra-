
def print_result(principal, rate, years, compound, simple):

    print("\n===== HASIL PERHITUNGAN TABUNGAN =====")

    print(f"Saldo Awal          : ¥{principal:,.1f}")
    print(f"Bunga Tahunan       : {rate * 100:.1f}%")
    print(f"Lama Menabung       : {years} tahun")

    print("------------------------------------------")

    print(f"Nilai Akhir (Bunga Majemuk)   : ¥{compound:,.2f}")
    print(f"Nilai Akhir (Bunga Sederhana) : ¥{simple:,.2f}")

    print("==========================================")
