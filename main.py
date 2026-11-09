
from interest import compound_interest, simple_interest
from display import print_result


def main():

    print("=== Program Kalkulator Bunga Tabungan ===")

    # Data sesuai soal Nobita
    principal = 80000
    rate = 0.05
    years = 4

    # Menghitung bunga majemuk
    compound = compound_interest(principal, rate, years)

    # Menghitung bunga sederhana
    simple = simple_interest(principal, rate, years)

    # Menampilkan hasil perhitungan
    print_result(principal, rate, years, compound, simple)


if __name__ == "__main__":
    main()
