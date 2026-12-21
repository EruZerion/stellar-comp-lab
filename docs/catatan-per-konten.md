# Catatan Per Konten Stellar Comp Lab

Repo ini mencatat eksperimen komposisi tim di Honkai: Star Rail per konten (Memory of Chaos, Pure Fiction, Apocalyptic Shadow). Setiap baris merepresentasikan satu uji coba tim pada konten tertentu.

| Konten | Tim | Catatan |
|--------|-----|---------|
| Memory of Chaos | Acheron / Pela / Aventurine / Bronya | 36 bintang |
| Pure Fiction | Herta / Himeko / Robin / Luocha | skor 60k |

Tim yang digunakan tercantum di `scripts/comp_score.py` dengan bobot stabilitas 40%, damage 40%, dan kemudahan rotation 20%.

## Contoh Kode

Menjalankan skrip per skor dari `scripts/comp_score.py`:

```bash
python scripts/comp_score.py
```

Output contoh:

```
Tim                          Stab  Dmg Mudah  Skor
----------------------------------------------------
Acheron / Pela / Aventurine / Bronya    4    5     4   4.4
Firefly / HMC / Ruan Mei / Lingsha    5    4     3   4.2
Herta / Himeko / Robin / Luocha    4    4     5   4.2
```

## Checklist Sebelum Commit

- [ ] `docs/catatan-per-konten.md` baru dan tidak duplikasi dokumen yang ada
- [ ] Tabel berisi konten, tim, dan catatan
- [ ] Contoh kode sesuai `scripts/comp_score.py`
- [ ] Tidak ada file sensitif (`.env`, `auth/`, `node_modules/`, `.sqlite`, `.db`, `.log`, `backups/`)
- [ ] Pesan commit mengikuti konvensi: `docs: tambah catatan per konten`
