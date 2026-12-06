"""Class MenuLogin: layar awal. Satu login (username + password) untuk admin dan karyawan."""
from pengaturan import JUMLAH_PERCOBAAN_LOGIN, USERNAME_ADMIN
from tampilan.alat_terminal import InputDibatalkan, jalankan_menu, tanya_password, tanya_teks


class MenuLogin:
    def __init__(self, layanan_karyawan, layanan_akun, menu_admin, menu_portal_karyawan):
        self.layanan_karyawan = layanan_karyawan
        self.layanan_akun = layanan_akun
        self.menu_admin = menu_admin
        self.menu_portal_karyawan = menu_portal_karyawan

    def jalankan(self):
        jalankan_menu("SIPEGA - SISTEM PENGGAJIAN KARYAWAN", [("Login", self.login)], teks_keluar="Keluar")

    def login(self):
        """Username 'admin' masuk sebagai admin; username lain dianggap ID Karyawan."""
        print("\n--- LOGIN (ketik 'batal' pada username untuk membatalkan) ---")
        username = tanya_teks("Username (admin atau ID Karyawan) : ", "Username")
        adalah_admin = username == USERNAME_ADMIN
        karyawan = None if adalah_admin else self.layanan_karyawan.cari_berdasarkan_id(username)
        if not adalah_admin and karyawan is None:
            print("Username tidak terdaftar. Hubungi admin.")
            return

        if karyawan is not None and not self.layanan_akun.sudah_punya_akun(username):
            print(f"Halo {karyawan.nama}. Ini login pertama Anda, silakan buat password.")
            self.buat_password_pertama(username)
            print("Password berhasil dibuat.")
        elif not self.password_benar(username):
            print("Terlalu banyak percobaan gagal. Kembali ke menu awal.")
            return

        if adalah_admin:
            print("Login berhasil. Selamat datang, Admin.")
            self.menu_admin.jalankan()
        else:
            print(f"Login berhasil. Selamat datang, {karyawan.nama}.")
            self.menu_portal_karyawan.jalankan(karyawan)

    def password_benar(self, username):
        """Memberi beberapa kesempatan. Mengembalikan True jika password benar."""
        for percobaan in range(1, JUMLAH_PERCOBAAN_LOGIN + 1):
            if self.layanan_akun.password_benar(username, tanya_password("Password : ")):
                return True
            print(f"  Password salah (percobaan {percobaan} dari {JUMLAH_PERCOBAAN_LOGIN}).")
        return False

    def buat_password_pertama(self, id_karyawan):
        """Meminta password baru dua kali sampai valid. Kosongkan isian lalu Enter untuk membatalkan."""
        while True:
            password = tanya_password("Buat password (minimal 6 karakter, kosongkan untuk batal): ")
            if password == "":
                raise InputDibatalkan()
            if password != tanya_password("Ulangi password : "):
                print("  Kesalahan: Password dan pengulangannya tidak sama.")
                continue
            try:
                self.layanan_akun.buat_akun(id_karyawan, password)
                return
            except ValueError as pesan_error:
                print(f"  Kesalahan: {pesan_error}")
