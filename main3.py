"""
Tugas Praktikum Week 12
"""

NAMA_FILE = "data_nilai.txt"


def tampilkan_menu():
    print("\n" + "=" * 40)
    print("      DATA NILAI MAHASISWA AI104")
    print("=" * 40)
    print("1. Tambah Data")
    print("2. Lihat Data")
    print("3. Keluar")
    print("=" * 40)


def tambah_data():
    """Fitur 1: Input data lalu simpan ke file (mode append)."""
    nim = input("Masukkan NIM   : ").strip()
    nama = input("Masukkan Nama  : ").strip()
    nilai_input = input("Masukkan Nilai : ").strip()

    if nim == "" or nama == "":
        print("[ERROR] NIM dan Nama tidak boleh kosong. Data tidak disimpan.")
        return

    # Koma pada input akan merusak format CSV, jadi dihapus
    nim = nim.replace(",", "")
    nama = nama.replace(",", "")

    try:
        nilai = float(nilai_input)
    except ValueError:
        print("[ERROR] Nilai harus berupa angka. Data tidak disimpan.")
        return

    # Mode 'a' (append) agar data lama tidak hilang
    with open(NAMA_FILE, "a") as file:
        file.write(f"{nim},{nama},{nilai}\n")

    print("[OK] Data berhasil disimpan ke", NAMA_FILE)


def lihat_data():
    """Fitur 2: Baca file baris per baris, tampilkan tabel & rata-rata."""
    try:
        with open(NAMA_FILE, "r") as file:
            baris_data = file.readlines()
    except FileNotFoundError:
        print("[ERROR] File data_nilai.txt belum ada. Tambah data terlebih dahulu (Menu 1).")
        return

    total_nilai = 0.0
    jumlah = 0

    print("\n" + "=" * 52)
    print(f"{'No':<4}{'NIM':<15}{'Nama':<22}{'Nilai':>8}")
    print("=" * 52)

    for baris in baris_data:
        baris = baris.strip()
        if baris == "":
            continue

        bagian = baris.split(",")
        if len(bagian) != 3:
            continue  # lewati baris dengan format tidak valid

        nim, nama, nilai_str = bagian
        try:
            nilai = float(nilai_str)
        except ValueError:
            continue  # lewati baris dengan nilai tidak valid

        jumlah += 1
        total_nilai += nilai
        print(f"{jumlah:<4}{nim:<15}{nama:<22}{nilai:>8.2f}")

    print("=" * 52)

    if jumlah == 0:
        print("File ada, tetapi belum berisi data yang valid.")
    else:
        rata_rata = total_nilai / jumlah
        print(f"Jumlah mahasiswa : {jumlah}")
        print(f"Rata-rata nilai  : {rata_rata:.2f}")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-3): ").strip()

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_data()
        elif pilihan == "3":
            print("\nTerima kasih. Sampai jumpa!")
            break
        else:
            print("[ERROR] Pilihan tidak valid. Pilih 1, 2, atau 3.")


if __name__ == "__main__":
    main()