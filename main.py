from caching.cache_lru import LRUCache
from caching.db import VideoDatabase
def jalankan_simulasi():
    # Kapasitas cache server lokal diset maksimal 3 video
    cache = LRUCache(kapasitas=3)
    db = VideoDatabase()

    # Urutan ID video yang diminta oleh pengguna secara berkala
    request_videos = ["vid_101", "vid_102", "vid_101", "vid_104", "vid_105", "vid_102"]

    print("=== MEMULAI SIMULASI INTEGRASI CACHE & CLOUD STORAGE ===")
    
    for vid_id in request_videos:
        print(f"\n🎬 Meminta video untuk ID: {vid_id}")

        # 1. Cek ketersediaan di cache lokal terlebih dahulu
        is_hit, data_video = cache.hit_atau_miss(vid_id)

        if is_hit:
            print(f"🟢 [CACHE HIT] Video ditemukan! Langsung diputar tanpa buffering: {data_video['judul']}")
        else:
            print(f"🔴 [CACHE MISS] Video tidak ada di cache. Mengunduh dari Cloud Storage...")
            
            # 2. Jika miss, ambil data dari penyimpanan utama (lambat)
            data_video = db.ambil_dari_storage(vid_id)

            if data_video:
                print(f"📥 Video didapatkan ({data_video['judul']}). Menyimpan ke cache server lokal...")
                # 3. Simpan ke cache untuk mempercepat akses berikutnya
                cache.simpan(vid_id, data_video)
            else:
                print("❌ Video tidak ditemukan di sistem database.")

        print(f"Status Cache: {list(cache.cache.keys())} (Urutan LRU: {cache.order})")

if __name__ == "__main__":
    jalankan_simulasi()