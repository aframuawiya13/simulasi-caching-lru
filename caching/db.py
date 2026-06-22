import time

class VideoDatabase:
    def __init__(self):
        # Data simulasi yang tersimpan di server cloud storage utama
        self.data_store = {
            "vid_101": {"judul": "Tutorial Python Pemula", "resolusi": "1080p", "durasi": "15:30"},
            "vid_102": {"judul": "Highlight Final UCL 2026", "resolusi": "4K", "durasi": "12:00"},
            "vid_103": {"judul": "Lofi Beats to Study/Relax", "resolusi": "720p", "durasi": "60:00"},
            "vid_104": {"judul": "Review iPhone 17 Pro Max", "resolusi": "1080p", "durasi": "08:45"},
            "vid_105": {"judul": "Resep Rahasia Rendang Padang", "resolusi": "1080p", "durasi": "20:15"}
        }

    def ambil_dari_storage(self, key: str):
        # Simulasi delay download/buffering network selama 1 detik
        time.sleep(1)
        return self.data_store.get(key, None)