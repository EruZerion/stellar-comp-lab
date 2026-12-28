# Catatan Contoh Perhitungan Skor

## Penjelasan

`scripts/comp_score.py` memberi skor tiap komposisi tim dari tiga aspek bernilai
1–5, dengan bobot tetap:

```text
skor = 0.4 × stabilitas + 0.4 × damage + 0.2 × kemudahan
```

Hasilnya dibulatkan ke 2 desimal (`round(..., 2)`). `Lab.peringkat()` mengurutkan
tim menurun berdasarkan skor.

## Tabel Bobot

| Aspek | Field `Team` | Bobot |
|---|---|---:|
| Stabilitas | `stabilitas` | 40% |
| Damage | `damage` | 40% |
| Kemudahan rotation | `kemudahan` | 20% |

## Contoh Perhitungan (data bawaan skrip)

| Tim | Stab | Dmg | Mudah | Perhitungan | Skor |
|---|---:|---:|---:|---|---:|
| Acheron / Pela / Aventurine / Bronya | 4 | 5 | 4 | 1.6 + 2.0 + 0.8 | **4.40** |
| Firefly / HMC / Ruan Mei / Lingsha | 5 | 4 | 3 | 2.0 + 1.6 + 0.6 | **4.20** |
| Herta / Himeko / Robin / Luocha | 4 | 4 | 5 | 1.6 + 1.6 + 1.0 | **4.20** |

Catatan: Firefly dan Herta sama-sama 4.20. Karena `sorted()` di Python bersifat
stabil, yang muncul lebih dulu adalah tim yang lebih dulu ditambahkan ke `Lab`.

Menjalankan:

```bash
python scripts/comp_score.py
```

Output:

```text
Tim                          Stab  Dmg Mudah  Skor
----------------------------------------------------
Acheron / Pela / Aventurine / Bronya    4    5     4   4.4
Firefly / HMC / Ruan Mei / Lingsha    5    4     3   4.2
Herta / Himeko / Robin / Luocha    4    4     5   4.2
```

Menambah tim sendiri:

```python
from scripts.comp_score import Lab, Team

lab = Lab()
lab.tambah(Team("Acheron / Pela / Aventurine / Bronya", 4, 5, 4))
lab.tambah(Team("Herta / Himeko / Robin / Luocha", 4, 4, 5))
lab.tampilkan()
```

## Checklist

- [ ] Ketiga aspek diisi 1–5 (skala yang dipakai skrip)
- [ ] Skor dihitung ulang manual cocok dengan output skrip
- [ ] Urutan tabel sesuai `peringkat()` (menurun)
- [ ] Kalau bobot di `Team.skor()` diubah, tabel dan contoh di catatan ini ikut diperbarui
- [ ] `python scripts/comp_score.py` dijalankan sebelum commit
