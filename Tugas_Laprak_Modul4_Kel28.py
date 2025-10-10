# KELOMPOK 28
class SimulatorBaterai:
    def __init__(self):
        self.baterai = 100
        self.hari = 1
        self.nama_hp = ""

    # method untuk menampilkan menu awal
    def intro(self):
        print("=" * 45)
        print("🔋 SIMULATOR BATERAI HP MAHASISWA 🔋")
        print("=" * 45)
        print("1. Main game 🎮 (-20%)")
        print("2. Nonton video 📺 (-10%)")
        print("3. Chatting 💬 (-5%)")
        print("4. Ngecas 🔌 (+30%)")
        print("0. Selesai input aktivitas hari ini")
        print("=" * 45)

    # method untuk menghitung perubahan baterai
    def hitung_perubahan(self, aktivitas):
        if aktivitas == 1:
            return -20
        elif aktivitas == 2:
            return -10
        elif aktivitas == 3:
            return -5
        elif aktivitas == 4:
            return 30
        else:
            return None

    # method untuk menampilkan status baterai
    def tampilkan_status(self):
        print(f"\n📱 Sisa baterai sekarang: {self.baterai}%")
        if self.baterai > 80:
            print("🔋 Baterai penuh! Siap digunakan.")
        elif self.baterai > 30:
            print("⚡ Masih cukup untuk aktivitas ringan.")
        elif self.baterai > 0:
            print("❗ Baterai hampir habis! Segera isi daya.")
        else:
            print("💀 HP mati total...")

    # method utama simulasi
    def mulai_simulasi(self):
        self.intro()
        self.nama_hp = input("Masukkan nama HP kamu: ").title()

        while True:
            print(f"\n📅 Hari ke-{self.hari}")
            aktivitas_harian = []
            sisa_baterai = self.baterai

            while True:
                try:
                    aktivitas = int(input("Pilih aktivitas (0-4): "))
                except ValueError:
                    print("⚠️ Input harus berupa angka!")
                    continue

                if aktivitas == 0:
                    break

                perubahan = self.hitung_perubahan(aktivitas)
                if perubahan is None:
                    print("❌ Aktivitas tidak valid! Pilih antara 0–4.")
                    continue

                sisa_baterai += perubahan
                if sisa_baterai > 100:
                    sisa_baterai = 100
                elif sisa_baterai < 0:
                    sisa_baterai = 0

                # mencatat aktivitas
                if aktivitas == 1:
                    aktivitas_harian.append("Main game 🎮")
                elif aktivitas == 2:
                    aktivitas_harian.append("Nonton video 📺")
                elif aktivitas == 3:
                    aktivitas_harian.append("Chatting 💬")
                elif aktivitas == 4:
                    aktivitas_harian.append("Ngecas 🔌")

                print(f"Sisa baterai sementara: {sisa_baterai}%")

            self.baterai = sisa_baterai
            self.tampilkan_status()

            print("\n📋 Aktivitas hari ini:")
            if len(aktivitas_harian) == 0:
                print("Tidak ada aktivitas hari ini 😴")
            else:
                for i, akt in enumerate(aktivitas_harian, 1):
                    print(f"{i}. {akt}")

            lanjut = input("\nLanjut ke hari berikutnya? (y/n): ").lower()
            if lanjut != 'y':
                print("\n=== SIMULASI SELESAI ===")
                print(f"📱 Baterai akhir {self.nama_hp}: {self.baterai}%")
                print("Terima kasih sudah bermain 🔋")
                break

            self.hari += 1


# membuat objek dan menjalankan simulasi
simulator = SimulatorBaterai()
simulator.mulai_simulasi()
