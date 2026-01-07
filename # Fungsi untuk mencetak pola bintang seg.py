# Fungsi untuk mencetak pola bintang segitiga
def cetak_pola(baris):
    # Menggunakan perulangan untuk mencetak baris demi baris
    for i in range(1, baris + 1):
        # Mencetak bintang sebanyak nilai i pada setiap baris
        print("*" * i)

def main():
    print("--- Program Pencetak Pola Segitiga ---")
    try:
        # Meminta input jumlah baris dari pengguna
        input_baris = int(input("Masukkan jumlah baris: "))
        
        # Memanggil fungsi cetak_pola dengan argumen input pengguna
        print("\nOutput Pola:")
        cetak_pola(input_baris)
        
    except ValueError:
        print("Error: Mohon masukkan angka yang valid.")

