import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from model import HutangModel

class AplikasiHutangWarung:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Pencatatan Hutang Warung - Pro Version")
        self.root.geometry("1000x650")
        self.model = HutangModel()

        # Konfigurasi Tema Warna
        self.bg_color = "#f4f6f9"
        self.primary_color = "#2c3e50"
        self.root.configure(bg=self.bg_color)

        # Styling khusus untuk Tabel (Tampilan Kotak-kotak/Grid penuh ala Excel)
        style = ttk.Style()
        style.theme_use("clam")
        
        style.configure("Treeview", 
                        background="white", 
                        foreground="black", 
                        rowheight=30, 
                        fieldbackground="white",
                        borderwidth=1,
                        relief="solid")
        
        # Konfigurasi Header Tabel (Warna Biru Elegan, Teks Putih Tebal & Dominan)
        style.configure("Treeview.Heading", 
                        background="#2980b9", 
                        foreground="white", 
                        font=("Arial", 10, "bold"),
                        relief="solid")
        style.map("Treeview.Heading", background=[('active', '#3498db')])

        self.halaman_login()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ==================== HALAMAN LOGIN ====================
    def halaman_login(self):
        self.clear_window()

        frame = tk.Frame(self.root, bg="white", padx=30, pady=30, relief="raised", bd=1)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="LOGIN ADMIN", font=("Arial", 16, "bold"), bg="white", fg=self.primary_color).pack(pady=(0, 20))

        tk.Label(frame, text="Username:", font=("Arial", 11), bg="white").pack(anchor="w")
        self.entry_user = tk.Entry(frame, font=("Arial", 11), width=28, relief="solid", bd=1)
        self.entry_user.pack(pady=(5, 15), ipady=3)

        tk.Label(frame, text="Password:", font=("Arial", 11), bg="white").pack(anchor="w")
        self.entry_pass = tk.Entry(frame, font=("Arial", 11), width=28, show="*", relief="solid", bd=1)
        self.entry_pass.pack(pady=(5, 20), ipady=3)

        tk.Button(frame, text="Login", font=("Arial", 11, "bold"), bg="#2980b9", fg="white", width=20, cursor="hand2", command=self.proses_login).pack(ipady=5)

    def proses_login(self):
        user = self.entry_user.get()
        pwd = self.entry_pass.get()

        if self.model.login_admin(user, pwd):
            messagebox.showinfo("Sukses", "Login Berhasil!")
            self.halaman_utama()
        else:
            messagebox.showerror("Error", "Username atau Password salah!")

    # ==================== HALAMAN UTAMA (DASHBOARD) ====================
    def halaman_utama(self):
        self.clear_window()

        # Header Frame
        header = tk.Frame(self.root, bg=self.primary_color, height=60)
        header.pack(fill="x")
        tk.Label(header, text="DASHBOARD - HUTANG PIUTANG WARUNG", font=("Arial", 14, "bold"), bg=self.primary_color, fg="white").pack(side="left", padx=20, pady=15)
        tk.Button(header, text="Logout", bg="#c0392b", fg="white", font=("Arial", 10, "bold"), relief="flat", cursor="hand2", command=self.halaman_login).pack(side="right", padx=20, pady=12)

        # Content Frame
        content = tk.Frame(self.root, bg=self.bg_color, padx=15, pady=15)
        content.pack(fill="both", expand=True)

        # Form Input di sebelah kiri
        form_frame = tk.LabelFrame(content, text=" Tambah Catatan Hutang ", font=("Arial", 11, "bold"), bg="white", padx=15, pady=15)
        form_frame.pack(side="left", fill="y", padx=(0, 15), pady=5)

        tk.Label(form_frame, text="Nama Pelanggan:", bg="white", font=("Arial", 10)).pack(anchor="w", pady=(5, 0))
        self.e_nama = tk.Entry(form_frame, font=("Arial", 10), width=25, relief="solid", bd=1)
        self.e_nama.pack(pady=(2, 10), ipady=2)

        tk.Label(form_frame, text="No HP:", bg="white", font=("Arial", 10)).pack(anchor="w", pady=(5, 0))
        self.e_hp = tk.Entry(form_frame, font=("Arial", 10), width=25, relief="solid", bd=1)
        self.e_hp.pack(pady=(2, 10), ipady=2)

        tk.Label(form_frame, text="Keterangan Barang:", bg="white", font=("Arial", 10)).pack(anchor="w", pady=(5, 0))
        self.e_ket = tk.Entry(form_frame, font=("Arial", 10), width=25, relief="solid", bd=1)
        self.e_ket.pack(pady=(2, 10), ipady=2)

        tk.Label(form_frame, text="Jumlah Hutang (Rp):", bg="white", font=("Arial", 10)).pack(anchor="w", pady=(5, 0))
        self.e_jml = tk.Entry(form_frame, font=("Arial", 10), width=25, relief="solid", bd=1)
        self.e_jml.pack(pady=(2, 15), ipady=2)

        tk.Button(form_frame, text="Simpan Hutang", bg="#2980b9", fg="white", font=("Arial", 10, "bold"), relief="flat", cursor="hand2", width=22, command=self.simpan_hutang).pack(ipady=5)

        # Frame Kanan (Pencarian, Filter, Tabel, dan Total)
        right_panel = tk.Frame(content, bg=self.bg_color)
        right_panel.pack(side="right", fill="both", expand=True, pady=5)

        # Fitur Atas: Pencarian, Filter Status, & Tombol Menu Harga Makanan
        top_filter_frame = tk.Frame(right_panel, bg=self.bg_color)
        top_filter_frame.pack(fill="x", pady=(0, 8))

        tk.Label(top_filter_frame, text="Cari Nama:", font=("Arial", 10, "bold"), bg=self.bg_color).pack(side="left", padx=(0, 5))
        self.e_search = tk.Entry(top_filter_frame, font=("Arial", 10), width=18, relief="solid", bd=1)
        self.e_search.pack(side="left", padx=(0, 15), ipady=2)
        self.e_search.bind("<KeyRelease>", self.cari_data)

        tk.Label(top_filter_frame, text="Filter Status:", font=("Arial", 10, "bold"), bg=self.bg_color).pack(side="left", padx=(0, 5))
        self.combo_filter = ttk.Combobox(top_filter_frame, values=["Semua", "Belum Lunas", "Lunas"], state="readonly", width=11)
        self.combo_filter.pack(side="left", padx=(0, 15), ipady=2)
        self.combo_filter.set("Semua")
        self.combo_filter.bind("<<ComboboxSelected>>", self.cari_data)

        # TOMBOL MENU & HARGA
        tk.Button(top_filter_frame, text="📋 Daftar Menu & Harga", bg="#27ae60", fg="white", font=("Arial", 9, "bold"), relief="flat", cursor="hand2", command=self.buka_menu_harga).pack(side="left", ipady=3, ipadx=8)

        # Tabel Data
        table_frame = tk.Frame(right_panel, bg="white", padx=1, pady=1, relief="solid", bd=1)
        table_frame.pack(fill="both", expand=True, side="top", pady=(0, 5))

        columns = ("id", "nama", "hp", "keterangan", "jumlah", "tanggal", "status")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)

        self.tree.heading("id", text="ID")
        self.tree.heading("nama", text="Nama Pelanggan")
        self.tree.heading("hp", text="No HP")
        self.tree.heading("keterangan", text="Keterangan")
        self.tree.heading("jumlah", text="Jumlah")
        self.tree.heading("tanggal", text="Tanggal")
        self.tree.heading("status", text="Status")

        self.tree.column("id", width=35, anchor="center")
        self.tree.column("nama", width=120, anchor="w")
        self.tree.column("hp", width=105, anchor="center")
        self.tree.column("keterangan", width=150, anchor="w")
        self.tree.column("jumlah", width=100, anchor="e")
        self.tree.column("tanggal", width=95, anchor="center")
        self.tree.column("status", width=85, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(fill="both", expand=True, side="left")
        scrollbar.pack(side="right", fill="y")

        self.tree.tag_configure('evenrow', background='#ffffff')
        self.tree.tag_configure('oddrow', background='#f2f4f4')

        # Fitur Bawah: Total Rekap Piutang
        total_frame = tk.Frame(right_panel, bg="#ebf5fb", padx=10, pady=8, relief="solid", bd=1)
        total_frame.pack(fill="x", pady=(0, 8))
        
        self.lbl_total = tk.Label(total_frame, text="Total Seluruh Piutang Belum Lunas: Rp 0", font=("Arial", 11, "bold"), bg="#ebf5fb", fg="#1b4f72")
        self.lbl_total.pack(side="left", padx=5)

        # Tombol Aksi di Bawah
        btn_frame = tk.Frame(right_panel, bg=self.bg_color)
        btn_frame.pack(fill="x")

        tk.Button(btn_frame, text="Ubah Status Jadi Lunas", bg="#2980b9", fg="white", font=("Arial", 10, "bold"), relief="flat", cursor="hand2", command=self.ubah_lunas).pack(side="left", padx=(0, 10), ipady=3, ipadx=10)
        tk.Button(btn_frame, text="Hapus Data", bg="#c0392b", fg="white", font=("Arial", 10, "bold"), relief="flat", cursor="hand2", command=self.hapus_data).pack(side="left", ipady=3, ipadx=10)

        self.muat_data()

    def format_keterangan(self, teks):
        if not teks:
            return "-"
        bagian = [item.strip() for item in str(teks).split(",") if item.strip()]
        return "\n".join(bagian) if bagian else "-"

    def format_tanggal(self, tgl_str):
        if not tgl_str:
            return "-"
        s = str(tgl_str).strip()
        for fmt_asal in ("%d-%m-%Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(s, fmt_asal).strftime("%d-%m-%Y")
            except ValueError:
                continue
        return s

    def sesuaikan_tinggi_baris(self, data_tampil):
        max_baris_ket = 1
        for item in data_tampil:
            ket_fmt = self.format_keterangan(item.get("keterangan_barang", ""))
            jumlah_baris = len(ket_fmt.split("\n"))
            if jumlah_baris > max_baris_ket:
                max_baris_ket = jumlah_baris
        style = ttk.Style()
        tinggi_baru = 30 if max_baris_ket <= 1 else (18 * max_baris_ket + 10)
        style.configure("Treeview", rowheight=tinggi_baru)

    # Fungsi Pop-up Daftar Menu & Harga Terbaru
    def buka_menu_harga(self):
        jendela_menu = tk.Toplevel(self.root)
        jendela_menu.title("Daftar Menu & Harga Warung")
        jendela_menu.geometry("420x480")
        jendela_menu.configure(bg="#f4f6f9")
        jendela_menu.grab_set()

        tk.Label(jendela_menu, text="DAFTAR MENU & HARGA", font=("Arial", 13, "bold"), bg="#f4f6f9", fg="#2c3e50").pack(pady=15)

        frame_tabel_menu = tk.Frame(jendela_menu, bg="white", padx=2, pady=2, relief="solid", bd=1)
        frame_tabel_menu.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        col_menu = ("menu", "harga")
        tree_menu = ttk.Treeview(frame_tabel_menu, columns=col_menu, show="headings", height=12)
        
        tree_menu.heading("menu", text="Nama Menu / Makanan")
        tree_menu.heading("harga", text="Harga (Rp)")

        tree_menu.column("menu", width=240, anchor="w")
        tree_menu.column("harga", width=120, anchor="e")

        daftar_menu = [
            ("Mie Ayam", "Rp 20.000"),
            ("Bakso", "Rp 25.000"),
            ("Bakso Urat", "Rp 18.000"),
            ("Bakso Beranak", "Rp 25.000"),
            ("Soto Makassar", "Rp 20.000"),
            ("Soto Ayam", "Rp 25.000"),
            ("Nasi Goreng Spesial", "Rp 25.000"),
            ("Es Teh Manis", "Rp 5.000"),
            ("Es Jeruk", "Rp 5.000"),
            ("Air Mineral", "Rp 5.000"),
            ("Jus Alpokat", "Rp 18.000"),
            ("Jus Mangga", "Rp 19.000")
        ]

        for idx, item in enumerate(daftar_menu):
            tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
            tree_menu.insert("", "end", values=item, tags=(tag,))

        tree_menu.tag_configure('evenrow', background='#ffffff')
        tree_menu.tag_configure('oddrow', background='#f2f4f4')

        tree_menu.pack(fill="both", expand=True, side="left")

        tk.Button(jendela_menu, text="Tutup", bg="#c0392b", fg="white", font=("Arial", 10, "bold"), relief="flat", width=12, command=jendela_menu.destroy).pack(pady=(0, 15))

    def muat_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        
        data = self.model.get_semua_hutang()
        data = sorted(data, key=lambda x: x['id'])
        self.sesuaikan_tinggi_baris(data)
        
        piutang_total = 0

        for index, item in enumerate(data):
            jumlah_formatted = f"Rp {item['jumlah_hutang']:,}".replace(",", ".")
            ket_formatted = self.format_keterangan(item["keterangan_barang"])
            tgl_formatted = self.format_tanggal(item["tanggal"])
            tag_row = 'evenrow' if index % 2 == 0 else 'oddrow'

            self.tree.insert("", "end", values=(
                item["id"],
                item["nama_pelanggan"],
                item["no_hp"],
                ket_formatted,
                jumlah_formatted,
                tgl_formatted,
                item["status"]
            ), tags=(tag_row,))

            if item["status"] == "Belum Lunas":
                piutang_total += item["jumlah_hutang"]

        total_formatted = f"Rp {piutang_total:,}".replace(",", ".")
        self.lbl_total.config(text=f"Total Seluruh Piutang Belum Lunas: {total_formatted}")

    def cari_data(self, event=None):
        keyword = self.e_search.get().lower()
        filter_status = self.combo_filter.get()

        for row in self.tree.get_children():
            self.tree.delete(row)

        data = self.model.get_semua_hutang()
        data = sorted(data, key=lambda x: x['id'])

        filtered_data = []
        for item in data:
            nama = item["nama_pelanggan"].lower()
            status = item["status"]
            if (keyword in nama) and (True if filter_status == "Semua" else (status == filter_status)):
                filtered_data.append(item)

        self.sesuaikan_tinggi_baris(filtered_data)
        
        piutang_total = 0
        for index, item in enumerate(filtered_data):
            jumlah_formatted = f"Rp {item['jumlah_hutang']:,}".replace(",", ".")
            ket_formatted = self.format_keterangan(item["keterangan_barang"])
            tgl_formatted = self.format_tanggal(item["tanggal"])
            tag_row = 'evenrow' if index % 2 == 0 else 'oddrow'
            
            self.tree.insert("", "end", values=(
                item["id"],
                item["nama_pelanggan"],
                item["no_hp"],
                ket_formatted,
                jumlah_formatted,
                tgl_formatted,
                item["status"]
            ), tags=(tag_row,))
            
            if item["status"] == "Belum Lunas":
                piutang_total += item["jumlah_hutang"]

        total_formatted = f"Rp {piutang_total:,}".replace(",", ".")
        self.lbl_total.config(text=f"Total Seluruh Piutang Belum Lunas: {total_formatted}")

    def simpan_hutang(self):
        nama = self.e_nama.get()
        hp = self.e_hp.get()
        ket = self.e_ket.get()
        jml = self.e_jml.get()
        tanggal = datetime.now().strftime("%d-%m-%Y")

        if not nama or not jml:
            messagebox.showerror("Error", "Nama dan Jumlah Hutang wajib diisi!")
            return

        try:
            jml = int(jml)
        except ValueError:
            messagebox.showerror("Error", "Jumlah hutang harus berupa angka (contoh: 50000)!")
            return

        if self.model.tambah_hutang(nama, hp, ket, jml, tanggal):
            messagebox.showinfo("Sukses", "Data hutang berhasil ditambahkan!")
            self.e_nama.delete(0, tk.END)
            self.e_hp.delete(0, tk.END)
            self.e_ket.delete(0, tk.END)
            self.e_jml.delete(0, tk.END)
            self.e_search.delete(0, tk.END)
            self.combo_filter.set("Semua")
            self.muat_data()
        else:
            messagebox.showerror("Error", "Gagal menyimpan ke database.")

    def ubah_lunas(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang ingin diubah statusnya!")
            return

        item = self.tree.item(selected)
        id_hutang = item['values'][0]

        if self.model.update_status(id_hutang, "Lunas"):
            messagebox.showinfo("Sukses", "Status berhasil diubah menjadi Lunas!")
            self.muat_data()
        else:
            messagebox.showerror("Error", "Gagal mengubah status.")

    def hapus_data(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang ingin dihapus!")
            return

        item = self.tree.item(selected)
        id_hutang = item['values'][0]

        if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus data ini?"):
            if self.model.hapus_hutang(id_hutang):
                messagebox.showinfo("Sukses", "Data berhasil dihapus!")
                self.muat_data()
            else:
                messagebox.showerror("Error", "Gagal menghapus data.")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiHutangWarung(root)
    root.mainloop()