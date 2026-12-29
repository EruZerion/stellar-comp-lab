# Catatan: Cara Kerja `scripts/comp_score.py`

## Penjelasan

`scripts/comp_score.py` memberi skor sederhana pada komposisi tim Honkai: Star Rail. Tiap tim dinilai pada tiga aspek dengan skala **1-5**, lalu diberi bobot:

| Aspek | Field | Bobot |
|---|---|---|
| Stabilitas | `stabilitas` | 40% |
| Damage | `damage` | 40% |
| Kemudahan rotation | `kemudahan` | 20% |

```text
skor = stabilitas × 0.4 + damage × 0.4 + kemudahan × 0.2
```

Hasil dibulatkan dua desimal. Skor maksimum adalah 5.0 (semua aspek 5).

## Struktur Data

Dua `dataclass`:

- `Team` - `nama`, `stabilitas`, `damage`, `kemudahan`, `catatan` (opsional), metode `skor()`.
- `Lab` - daftar tim, dengan metode `tambah(tim)`, `peringkat()` (urut skor tertinggi), dan `tampilkan()` (print tabel).

## Contoh Output

Menjalankan `python3 scripts/comp_score.py`:

```text
Tim                          Stab  Dmg Mudah  Skor
----------------------------------------------------
Acheron / Pela / Aventurine / Bronya    4    5     4   4.4
Firefly / HMC / Ruan Mei / Lingsha    5    4     3   4.2
Herta / Himeko / Robin / Luocha    4    4     5   4.2
```

Perhitungan tim pertama: `4 × 0.4 + 5 × 0.4 + 4 × 0.2 = 4.4`.

Dua tim berskor 4.2 tampil sesuai urutan asalnya karena `sorted()` stabil - tim yang ditambahkan lebih dulu tetap di atas bila skornya seri.

## Menambah Tim

```python
from scripts.comp_score import Team, Lab

lab = Lab()
lab.tambah(Team("Kafka / Black Swan / Ruan Mei / Huohuo", stabilitas=4, damage=4, kemudahan=4))
lab.tampilkan()
```

Catatan: `tampilkan()` mencetak langsung ke stdout, jadi untuk memakai hasilnya di program lain gunakan `peringkat()` yang mengembalikan list `Team`.

## Checklist

- [ ] Ketiga aspek diisi 1-5 (di luar rentang tetap dihitung, jadi isi dengan sadar)
- [ ] Nama tim cukup jelas untuk dibedakan di tabel
- [ ] Skor dicek manual minimal untuk satu tim
- [ ] Alasan skor (rotation, sustain, gear) ditulis di field `catatan` bila perlu
