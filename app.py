import requests
import platform
import os

def get_random_fact():
    """Mengambil fakta acak dari API publik."""
    try:
        # Menggunakan API gratis tanpa perlu API key
        response = requests.get("https://uselessfacts.jsph.pl/random.json?language=en")
        
        # Cek jika ada error HTTP (spt: 404, 500)
        response.raise_for_status() 
        
        data = response.json()
        return data['text']
    except requests.exceptions.RequestException as e:
        return f"ERROR: Gagal terhubung ke API. ({e})"

if __name__ == "__main__":
    print("==============================================")
    print("      SELAMAT DATANG DI APLIKASI FAKTA ACAK     ")
    print("==============================================")
    
    # Menampilkan info OS untuk memenuhi Soal 2.b
    print(f"Aplikasi ini berjalan di: {platform.system()} {platform.release()}")
    
    # Cek apakah dijalankan di dalam Docker (hanya sebagai info tambahan)
    if os.path.exists('/.dockerenv'):
        print("Mode Eksekusi: Di dalam sebuah Container")
    else:
        print("Mode Eksekusi: Langsung di Host OS (Native)")

    print("\nMeminta fakta acak dari server...")
    fact = get_random_fact()
    
    print("\n--- FAKTA UNTUK ANDA ---")
    print(fact)
    print("--------------------------\n")