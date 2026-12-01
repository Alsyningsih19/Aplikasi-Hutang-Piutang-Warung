from database import Database

class HutangModel:
    def __init__(self):
        self.db = Database()

    def login_admin(self, username, password):
        query = "SELECT * FROM users WHERE username = %s AND password = %s"
        result = self.db.fetch_data(query, (username, password))
        return len(result) > 0

    def get_semua_hutang(self):
        query = "SELECT * FROM catatan_hutang ORDER BY id DESC"
        return self.db.fetch_data(query)

    def tambah_hutang(self, nama, no_hp, keterangan, jumlah, tanggal):
        query = """
            INSERT INTO catatan_hutang (nama_pelanggan, no_hp, keterangan_barang, jumlah_hutang, tanggal, status)
            VALUES (%s, %s, %s, %s, %s, 'Belum Lunas')
        """
        return self.db.execute_query(query, (nama, no_hp, keterangan, jumlah, tanggal))

    def update_status(self, id_hutang, status_baru):
        query = "UPDATE catatan_hutang SET status = %s WHERE id = %s"
        return self.db.execute_query(query, (status_baru, id_hutang))

    def hapus_hutang(self, id_hutang):
        query = "DELETE FROM catatan_hutang WHERE id = %s"
        return self.db.execute_query(query, (id_hutang,))