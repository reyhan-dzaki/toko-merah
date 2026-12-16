"""Kasir Toko MERAH PUTIH MART.

Proyek Mini Dasar Pemrograman, Semester Ganjil 2026/2027.
Masalah: kasir toko dengan stok barang (stok berkurang saat terjual,
struk, dan diskon). Data stok dibaca dari dan disimpan ke berkas teks
berformat: kode,nama,harga,stok

Catatan penggunaan AI: prompt yang dipakai dicantumkan pada komentar
tepat di atas fungsi terkait.
"""


# Prompt awal: "Buat fungsi Python membaca file stok format: kode,nama,harga,stok. Return dict atau None."
# Prompt revisi: "Perbaiki baca_stok: baris rusak/negatif/kode ganda dilewati dengan peringatan (jangan menggagalkan seluruh file), kode jadi huruf besar, file kosong return {}, None hanya jika file tidak bisa dibuka. Tambahkan docstring dan kontrak."
def baca_stok(nama_file: str) -> dict | None:
    """Membaca berkas stok berformat kode,nama,harga,stok.

    Kontrak:
        Parameter   : nama_file (str) - path berkas teks.
        Return      : dict {KODE: {'nama': str, 'harga': int, 'stok': int}};
                      {} jika berkas tidak berisi data valid;
                      None jika berkas tidak dapat dibuka atau dibaca.
        Prasyarat   : nama_file berupa string.
        Kasus batas : baris kosong dan komentar (#) diabaikan. Baris rusak
                      (kolom bukan 4, harga/stok bukan bilangan bulat,
                      nilai negatif, kode atau nama kosong, kode ganda)
                      dilewati dengan peringatan, baris lain tetap dibaca.
                      Kode dijadikan huruf besar.
    """
    try:
        with open(nama_file, 'r', encoding='utf-8') as f:
            semua_baris = f.readlines()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error: {e}")
        return None

    stok = {}
    for no, mentah in enumerate(semua_baris, start=1):
        b = mentah.strip()
        if not b or b.startswith('#'):
            continue
        p = [x.strip() for x in b.split(',')]
        if len(p) != 4:
            print(f"Peringatan: baris {no} dilewati (kolom harus 4).")
            continue
        kode, nama, harga_teks, stok_teks = p
        kode = kode.upper()
        if not kode or not nama:
            print(f"Peringatan: baris {no} dilewati (kode/nama kosong).")
            continue
        try:
            harga, jumlah = int(harga_teks), int(stok_teks)
        except ValueError:
            print(f"Peringatan: baris {no} dilewati (harga/stok bukan angka).")
            continue
        if harga < 0 or jumlah < 0:
            print(f"Peringatan: baris {no} dilewati (nilai negatif).")
            continue
        if kode in stok:
            print(f"Peringatan: baris {no} dilewati (kode {kode} ganda).")
            continue
        stok[kode] = {'nama': nama, 'harga': harga, 'stok': jumlah}
    return stok


# Prompt awal: "Buat fungsi Python menyimpan dictionary stok ke file teks, return bool."
# Prompt revisi: "Perbaiki simpan_stok: koma pada nama barang diganti spasi agar berkas tidak rusak, tangkap OSError saja. Tambahkan docstring dan kontrak."
def simpan_stok(stok: dict, nama_file: str) -> bool:
    """Menyimpan dictionary stok ke berkas teks berformat kode,nama,harga,stok.

    Kontrak:
        Parameter   : stok (dict) - struktur seperti hasil baca_stok;
                      nama_file (str) - path berkas tujuan.
        Return      : True jika berhasil menulis, False jika gagal.
        Prasyarat   : setiap nilai stok memiliki kunci nama, harga, stok.
        Kasus batas : stok kosong tetap menulis baris judul saja; koma pada
                      nama diganti spasi; folder tujuan tidak ada -> False.
    """
    try:
        with open(nama_file, 'w', encoding='utf-8') as f:
            f.write("# kode,nama,harga,stok\n")
            for k, v in stok.items():
                nama = v['nama'].replace(',', ' ')
                f.write(f"{k},{nama},{v['harga']},{v['stok']}\n")
        return True
    except OSError as e:
        print(f"Error: {e}")
        return False


# Prompt: "Buat fungsi Python menampilkan tabel stok: Kode, Nama, Harga, Stok."
def tampilkan_stok(stok: dict) -> None:
    """Mencetak tabel stok dengan kolom Kode, Nama, Harga, Stok.

    Kontrak:
        Parameter   : stok (dict) - seperti hasil baca_stok.
        Return      : None (hanya mencetak ke layar).
        Prasyarat   : stok berupa dict.
        Kasus batas : stok kosong -> mencetak "Stok kosong."
    """
    if not stok:
        print("Stok kosong.")
        return
    print(f"\n{'Kode':<6}{'Nama':<18}{'Harga':<9}{'Stok'}")
    print("-" * 40)
    for k, v in stok.items():
        print(f"{k:<6}{v['nama']:<18}{v['harga']:<9}{v['stok']}")


# Prompt: "Buat fungsi Python hitung diskon: 10% jika total>=100000, 5% jika>=50000, else 0%. Return (diskon, persen)."
def hitung_diskon(total: int) -> tuple[int, int]:
    """Menghitung diskon berdasarkan total belanja.

    Kontrak:
        Parameter   : total (int) - total belanja sebelum diskon (rupiah).
        Return      : (diskon, persen); diskon dibulatkan ke bawah.
        Prasyarat   : total berupa bilangan bulat.
        Kasus batas : total >= 100000 -> 10%; total >= 50000 -> 5%;
                      selain itu 0% (termasuk total 0). Nilai pas 50000
                      dan 100000 sudah masuk tingkat diskon.
    """
    persen = 10 if total >= 100000 else (5 if total >= 50000 else 0)
    return int(total * persen / 100), persen


# Prompt awal: "Buat fungsi Python proses transaksi: cek kode & stok, kurangi stok, hitung subtotal & diskon."
# Prompt revisi: "Tambahkan pesan saat jumlah <= 0 dilewati, dan docstring dengan kontrak."
def proses_transaksi(stok: dict, keranjang: list) -> tuple[list, int, int, int]:
    """Memproses keranjang belanja: cek kode dan stok, kurangi stok, hitung total dan diskon.

    Kontrak:
        Parameter   : stok (dict) - stok barang (DIUBAH: stok berkurang);
                      keranjang (list) - daftar tuple (kode, jumlah).
        Return      : (struk, total, diskon, persen) dengan struk berupa list
                      tuple (nama, jumlah, harga, subtotal).
        Prasyarat   : kode pada keranjang sudah huruf besar; jumlah int.
        Kasus batas : kode tidak ada, jumlah <= 0, atau jumlah melebihi stok
                      -> item dilewati dengan pesan dan stok tidak berubah.
                      Keranjang kosong -> struk kosong, total 0.
    """
    struk, total = [], 0
    for kode, qty in keranjang:
        if kode not in stok:
            print(f"Kode '{kode}' tidak ada.")
            continue
        item = stok[kode]
        if qty <= 0:
            print(f"Jumlah '{item['nama']}' harus lebih dari 0.")
            continue
        if qty > item['stok']:
            print(f"Stok '{item['nama']}' kurang ({item['stok']}).")
            continue
        sub = item['harga'] * qty
        item['stok'] -= qty
        struk.append((item['nama'], qty, item['harga'], sub))
        total += sub
    diskon, persen = hitung_diskon(total)
    return struk, total, diskon, persen


# Prompt: "Buat fungsi Python mencetak struk belanja dengan header MERAH PUTIH MART Jl. Padjajaran No. 23 Bandung, daftar item, total, diskon, grand total, dan ucapan terima kasih."
def cetak_struk(struk: list, total: int, diskon: int, persen: int) -> None:
    """Mencetak struk belanja.

    Kontrak:
        Parameter   : struk (list) - tuple (nama, jumlah, harga, subtotal);
                      total, diskon, persen (int) - dari proses_transaksi.
        Return      : None (hanya mencetak ke layar).
        Prasyarat   : nilai berasal dari proses_transaksi.
        Kasus batas : struk kosong -> mencetak "Tidak ada item." tanpa
                      total. Nama barang lebih dari 16 karakter membuat
                      kolom tidak rata (tidak memengaruhi nilai).
    """
    print("\n" + "=" * 44)
    print("            MERAH PUTIH MART")
    print("       Jl. Padjajaran No. 23 Bandung")
    print("=" * 44)
    if not struk:
        print("Tidak ada item.")
        print("=" * 44)
        return
    for n, q, h, s in struk:
        print(f"{n:<16} {q} x {h:<7} = {s}")
    print("-" * 44)
    print(f"{'Total':<28}{total}")
    print(f"{'Diskon (' + str(persen) + '%)':<28}-{diskon}")
    print(f"{'Grand Total':<28}{total - diskon}")
    print("=" * 44)
    print("     Terima kasih telah berbelanja!")
    print("=" * 44)


# Prompt awal: "Buat menu interaktif kasir: tampilkan stok, transaksi, simpan, keluar. Tangani input tidak valid."
# Prompt revisi: "Perbaiki menu: berkas stok kosong tetap boleh dibuka (hanya gagal baca yang menghentikan program), tolak jumlah <= 0 saat input. Tambahkan docstring dan kontrak."
def menu() -> None:
    """Menjalankan menu interaktif kasir: stok, transaksi, simpan, keluar.

    Kontrak:
        Parameter   : tidak ada (membaca masukan dari keyboard).
        Return      : None.
        Prasyarat   : berkas stok dapat dibaca (format lihat baca_stok).
        Kasus batas : berkas tidak ada/tidak terbaca -> program berhenti
                      dengan pesan. Berkas kosong -> menu tetap berjalan.
                      Pilihan menu, kode, atau jumlah tidak valid -> pesan
                      kesalahan lalu minta masukan ulang. Perubahan stok
                      baru tersimpan jika memilih menu 3.
    """
    print("=" * 45)
    print("   MERAH PUTIH MART - KASIR TOKO")
    print("=" * 45)
    nama_file = input("Nama file stok: ").strip()
    stok = baca_stok(nama_file)
    if stok is None:
        print("Gagal membaca file stok. Program berhenti.")
        return
    if not stok:
        print("Peringatan: tidak ada data stok yang valid di file ini.")

    while True:
        print("\n1.Stok 2.Transaksi 3.Simpan 4.Keluar")
        p = input("Pilih: ").strip()
        if p == "1":
            tampilkan_stok(stok)
        elif p == "2":
            keranjang = []
            print("Masukkan kode & jumlah ('selesai' untuk stop):")
            while True:
                kode = input("Kode: ").strip().upper()
                if kode == "SELESAI":
                    break
                if kode not in stok:
                    print("Kode tidak ada.")
                    continue
                try:
                    jumlah = int(input("Jumlah: "))
                except ValueError:
                    print("Harus angka.")
                    continue
                if jumlah <= 0:
                    print("Jumlah harus lebih dari 0.")
                    continue
                keranjang.append((kode, jumlah))
            if keranjang:
                cetak_struk(*proses_transaksi(stok, keranjang))
        elif p == "3":
            if simpan_stok(stok, nama_file):
                print("Stok tersimpan.")
        elif p == "4":
            print("Selesai.")
            break
        else:
            print("Tidak valid.")


if __name__ == "__main__":
    menu()
