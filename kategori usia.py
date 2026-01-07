def main():
    print("--- Program Penentu Kategori Usia ---")
    
    # 1. Gunakan input() untuk menerima data dari pengguna
    try:
        usia = int(input("Masukkan usia Anda: "))
        
        # 2. Gunakan percabangan (if-elif-else) untuk menentukan kategori usia
        if 0 <= usia <= 5:
            kategori = "Balita"
        elif 6 <= usia <= 12:
            kategori = "Anak-anak"
        elif 13 <= usia <= 17:
            kategori = "Remaja"
        elif 18 <= usia <= 59:
            kategori = "Dewasa"
        elif usia >= 60:
            kategori = "Lansia"
        else:
            kategori = "Input tidak valid (Usia tidak bisa negatif)"

        # 3. Cetak hasil kategori berdasarkan usia yang dimasukkan
        print(f"\nHasil: Dengan usia {usia} tahun, Anda termasuk kategori {kategori}.")
        
    except ValueError:
        print("Error: Mohon masukkan angka bulat yang valid.")

if __name__ == "__main__":
    main()