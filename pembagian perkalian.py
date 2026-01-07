# 1. Definisikan empat fungsi utama
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    # 5. Pastikan program menangani pembagian dengan nol
    if b == 0:
        return "Error: Pembagian dengan nol tidak diperbolehkan"
    return a / b

def main():
    print("--- Program Kalkulator Sederhana ---")
    print("Pilih Operasi:")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")

    # 2. Minta pengguna memilih operasi yang diinginkan
    pilihan = input("Masukkan pilihan (1/2/3/4): ")

    if pilihan in ['1', '2', '3', '4']:
        # 3. Minta pengguna memasukkan dua angka sebagai input
        try:
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))

            # 4. Panggil fungsi yang sesuai berdasarkan pilihan pengguna
            if pilihan == '1':
                hasil = tambah(angka1, angka2)
                simbol = "+"
            elif pilihan == '2':
                hasil = kurang(angka1, angka2)
                simbol = "-"
            elif pilihan == '3':
                hasil = kali(angka1, angka2)
                simbol = "*"
            elif pilihan == '4':
                hasil = bagi(angka1, angka2)
                simbol = "/"

            # Menampilkan hasil
            print(f"\nHasil: {angka1} {simbol} {angka2} = {hasil}")
            
        except ValueError:
            print("Error: Input harus berupa angka.")
    else:
        print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()