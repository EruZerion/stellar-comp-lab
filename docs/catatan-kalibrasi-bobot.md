# Catatan: Kalibrasi Bobot Skor Tim

## Penjelasan

`scripts/comp_score.py` memakai bobot tetap: **stabilitas 40%, damage 40%, kemudahan rotation 20%**.
Bobot itu adalah pilihan desain, bukan hasil pengukuran, jadi skor sebaiknya dipakai sebagai
pembanding antar-tim yang diuji dengan skenario bobot berbeda, bukan sebagai angka absolut.

| Aspek | Field | Bobot default |
|---|---|---|
| Stabilitas | `stabilitas` | 40% |
| Damage | `damage` | 40% |
| Kemudahan rotation | `kemudahan` | 20% |

Seluruh aspek dinilai pada skala 1-5, sehingga skor maksimum adalah 5.0.

## Mengapa bobot perlu diuji

- Skala 1-5 bersifat kasar: selisih satu poin pada satu aspek setara 0.4 poin skor.
- Selisih skor kecil (misalnya 0.1) sering muncul dari perbedaan penilaian subjektif, bukan dari kualitas tim.
- `Lab.peringkat()` mengurutkan dengan `sorted()` yang stabil. Tim berskor seri tetap mengikuti urutan
  penambahan, jadi posisi di tabel bisa berubah hanya karena urutan input.

## Hasil uji sensitivitas

Tiga tim contoh bawaan skrip dihitung ulang dengan empat variasi bobot. Format sel:
`skor (peringkat)`.

| Tim | 40/40/20 | 30/50/20 | 50/30/20 | 20/40/40 |
|---|---|---|---|---|
| Acheron / Pela / Aventurine / Bronya | 4.4 (1) | 4.5 (1) | 4.3 (1) | 4.4 (1) |
| Firefly / HMC / Ruan Mei / Lingsha | 4.2 (2) | 4.1 (3) | 4.3 (2) | 3.8 (3) |
| Herta / Himeko / Robin / Luocha | 4.2 (3) | 4.2 (2) | 4.2 (3) | 4.4 (2) |

Angka di tabel dihasilkan dari skrip di bawah, dijalankan dengan Python 3.13.

Temuan yang terbaca dari tabel:

- **Acheron / Pela / Aventurine / Bronya** tetap di peringkat pertama pada semua skenario, sehingga
  hasilnya relatif kokoh terhadap perubahan bobot.
- **Firefly / HMC / Ruan Mei / Lingsha** paling sensitif: teratas pada skenario stabilitas-berat,
  tetapi turun ke peringkat terakhir ketika kemudahan rotation diperbesar.
- **Herta / Himeko / Robin / Luocha** naik ketika bobot kemudahan diperbesar, karena nilai kemudahannya
  5 sementara damage dan stabilitasnya hanya 4.

## Contoh Kode

Skrip untuk menghitung ulang tabel di atas. Tidak mengubah `comp_score.py`; bobot eksperimen dihitung terpisah.

```python
teams = {
    "Acheron / Pela / Aventurine / Bronya": (4, 5, 4),   # stabilitas, damage, kemudahan
    "Firefly / HMC / Ruan Mei / Lingsha": (5, 4, 3),
    "Herta / Himeko / Robin / Luocha": (4, 4, 5),
}
weights = {
    "default (40/40/20)": (0.4, 0.4, 0.2),
    "damage-heavy (30/50/20)": (0.3, 0.5, 0.2),
    "stability-heavy (50/30/20)": (0.5, 0.3, 0.2),
    "comfort-heavy (20/40/40)": (0.2, 0.4, 0.4),
}
for label, (ws, wd, wc) in weights.items():
    scored = sorted(
        ((round(s * ws + d * wd + c * wc, 2), name) for name, (s, d, c) in teams.items()),
        key=lambda item: item[0],
        reverse=True,  # stable: skor seri mengikuti urutan dict
    )
    print(label)
    for rank, (score, name) in enumerate(scored, 1):
        print(f"  {rank}. {score:>4}  {name}")
```

## Keterbatasan

- Uji ini hanya memakai tiga tim contoh; menambah tim bisa mengubah kesimpulan.
- Nilai aspek tetap subjektif. Uji sensitivitas hanya menunjukkan seberapa besar kesimpulan
  bergantung pada bobot, bukan apakah nilainya benar.
- Bobot di `comp_score.py` masih hard-coded. Untuk eksperimen, impor `Team`/`Lab` lalu hitung di luar
  skrip; jangan mengubah bobot default tanpa mencatat alasannya di sini.

## Checklist

- [ ] Tulis skenario bobot yang dipakai saat membandingkan tim (misalnya `40/40/20`).
- [ ] Jangan menyimpulkan peringkat dari selisih skor di bawah 0.2 tanpa melihat komponennya.
- [ ] Cek apakah tim berskor seri, lalu catat urutan penambahan karena `sorted()` stabil.
- [ ] Perbarui tabel bila daftar tim contoh di `comp_score.py` berubah.
- [ ] Tulis alasan di field `catatan` tim bila bobot tertentu lebih relevan untuk sebuah konten.
