# Program Biodata Sederhana
# Tugas Ujian Akhir Semester - Algoritma dan Struktur Data

def main():
    print("--- Form Input Biodata ---")
    
    # Mengambil input dari pengguna
    nama = input("Masukkan Nama   : ")
    usia = input("Masukkan Usia   : ")
    alamat = input("Masukkan Alamat : ")
    hobi = input("Masukkan Hobi   : ")

    # Menampilkan informasi biodata dengan format yang rapi
    print("\n" + "="*30)
    print("       BIODATA MAHASISWA")
    print("="*30)
    print(f"Nama    : {nama}")
    print(f"Usia    : {usia} Tahun")
    print(f"Alamat  : {alamat}")
    print(f"Hobi    : {hobi}")
    print("="*30)

