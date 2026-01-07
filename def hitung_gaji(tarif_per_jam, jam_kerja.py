def hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja):
    total_gaji_bulan = 0
    jam_normal = 8
    
    # Perulangan untuk menghitung total gaji berdasarkan jam kerja setiap hari
    for hari in range(1, hari_kerja + 1):
        if jam_kerja_per_hari > jam_normal:
            # Hitung lembur jika kerja lebih dari 8 jam
            jam_lembur = jam_kerja_per_hari - jam_normal
            gaji_hari_ini = (jam_normal * tarif_per_jam) + (jam_lembur * tarif_per_jam * 1.5)
        else:
            # Gaji normal jika tidak ada lembur
            gaji_hari_ini = jam_kerja_per_hari * tarif_per_jam
            
        total_gaji_bulan += gaji_hari_ini
    
    return total_gaji_bulan

def main():
    print("--- Program Penghitung Gaji Bulanan Karyawan ---")
    
    # 1. Masukkan tarif gaji per jam sebagai input
    tarif = float(input("Masukkan tarif gaji per jam: "))
    
    # 2. Masukkan jam kerja per hari (untuk simulasi harian)
    jam_harian = float(input("Masukkan rata-rata jam kerja per hari: "))
    
    # 3. Masukkan jumlah hari kerja dalam sebulan
    jumlah_hari = int(input("Masukkan jumlah hari kerja dalam sebulan: "))
    
    # Memanggil fungsi hitung_gaji
    total_akhir = hitung_gaji(tarif, jam_harian, jumlah_hari)
    
    # 4. Cetak total gaji bulanan
    print("\n" + "="*40)
    print(f"Total Gaji Bulanan Anda: Rp {total_akhir:,.0f}")
    print("="*40)