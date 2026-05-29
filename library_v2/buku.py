from item_perpustakaan import ItemPerpustakaan

class Buku(ItemPerpustakaan):
    def __init__(self, id_item, judul, penulis_obj):
        super().__init__(id_item, judul)
        self.penulis = penulis_obj

    def deskripsi(self):
        return f"ID: {self.get_id()} | Judul: {self.get_judul()}