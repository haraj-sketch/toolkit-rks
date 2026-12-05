# Harajaki Dachi - 4332601010 - RKS 1A Pagi

import hashlib

PORT_BAHAYA = [21, 23, 3389]


# Soal 3
def muat_ports(nama_berkas):
    ports = []
    try:
        with open(nama_berkas) as f:
            for baris in f:
                ports.append(int(baris))
    except FileNotFoundError:
        print(nama_berkas, "tidak ada, mulai dengan data kosong.")
    return ports


def menu_cek_port(ports):
    if not ports:
        print("Belum ada port untuk dicek.")
        return

    for p in ports:
        if p in PORT_BAHAYA:
            print(p, "berisiko")
        else:
            print(p, "aman")


def menu_hash_teks():
    t = input("Teks: ")
    print(hashlib.sha256(t.encode()).hexdigest()[:16])


# Soal 1
def hitung_hash_berkas(nama_berkas):
    with open(nama_berkas, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def menu_cek_integritas():
    nama = input("Nama berkas: ").strip()
    try:
        hash_sekarang = hitung_hash_berkas(nama)
    except FileNotFoundError:
        print("Berkas", nama, "tidak ditemukan.")
        return

    nama_baseline = "baseline-" + nama
    try:
        with open(nama_baseline) as f:
            hash_tersimpan = f.read().strip()
    except FileNotFoundError:
        with open(nama_baseline, "w") as f:
            f.write(hash_sekarang)
        print("Baseline disimpan ke", nama_baseline)
    else:
        if hash_sekarang == hash_tersimpan:
            print("AMAN:", nama, "tidak berubah.")
        else:
            print("PERINGATAN:", nama, "berubah!")


def main():
    ports = muat_ports("ports.txt")

    while True:
        print("\n== TOOLKIT RKS ==")
        print("1. Cek port")
        print("2. Hash teks")
        print("3. Cek integritas berkas")
        print("0. Keluar")

        pilih = input("Pilih [1/2/3/0]: ").strip()

        if pilih == "1":
            menu_cek_port(ports)
        elif pilih == "2":
            menu_hash_teks()
        elif pilih == "3":
            menu_cek_integritas()
        elif pilih == "0":
            print("Sampai jumpa")
            break
        else:
            print("Pilihan", pilih, "tidak dikenal.")


if __name__ == "__main__":
    main()