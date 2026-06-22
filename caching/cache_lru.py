class LRUCache:
    def __init__(self, kapasitas: int):
        self.kapasitas = kapasitas
        self.cache = {}  # Menyimpan data video {video_id: metadata}
        self.order = []  # Melacak urutan akses (paling kiri terlama, kanan terbaru)

    def hit_atau_miss(self, key: str):
        # Jika video ditemukan di dalam cache (Cache Hit)
        if key in self.cache:
            self.order.remove(key)
            self.order.append(key)  # Perbarui posisi menjadi yang terbaru
            return True, self.cache[key]
        return False, None

    def simpan(self, key: str, value: dict):
        if key in self.cache:
            self.order.remove(key)
        # Jika kapasitas penuh, lakukan eviction (penggusuran data terlama)
        elif len(self.cache) >= self.kapasitas:
            yang_dihapus = self.order.pop(0)
            del self.cache[yang_dihapus]
            print(f"⚠️ [EVICTION] Cache penuh! Menggusur video terlama: '{yang_dihapus}'")

        self.cache[key] = value
        self.order.append(key)