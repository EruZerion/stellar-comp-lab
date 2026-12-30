# Catatan: Perbandingan Light Cone & Relic Set

## Tentang

Catatan untuk membandingkan **Light Cone** dan **Relic Set** yang cocok untuk tiap komposisi tim di Honkai: Star Rail. Bukan saran build - lebih ke catatan percobaan pribadi yang bisa diuji ulang.

## Tabel Perbandingan Light Cone

| Light Cone | Superimpose | Cocok untuk | Alasan singkat |
|---|---|---|---|
| `In the Name of the World` | S1 | DPS utama (Acheron, Firefly) | Bonus ATK dan damage sesuai elemen |
| `Night on the Galactic Railroad` | S2 | Support / Sustain | Energy regen cepat untuk ult |
| `Moment of Victory` | S1 | DPS utama (generalist) | ATK% flat saat batal, simpel dan efektif |

## Tabel Perbandingan Relic Set

| Relic Set (2pc + 2pc) | Diri untuk | Alasan gabungan |
|---|---|---|
| `Passerby of Wandering Cloud` + `Fleet of the Ageless` | Support banket | Energy regen + DMG bonus saat skill |
| `Guard of Wuthering Snow` + `Passerby of Wandering Cloud` | Sustain tank | DEF% + regenerasi energi berkelanjutan |
| `Hunter of Forest Blade` + `Messenger Traversing Hackerspace` | Physical DPS | Physical DMG + crit rate untuk atk-freq tinggi |

## Contoh Kode: Struktur Data Light Cone

```python
class LightCone:
    def __init__(self, nama, superimpose, cocok_untuk, alasan):
        self.nama = nama
        self.superimpose = superimpose
        self.cocok_untuk = cocok_untuk
        self.alasan = alasan

    def deskripsi(self):
        return f"{self.nama} (S{self.superimpose}): {self.alasan}"


class RelicSet:
    def __init__(self, nama_2pc, nama_2pc_b, cocok_untuk, alasan_gabungan):
        self.nama_2pc = nama_2pc
        self.nama_2pc_b = nama_2pc_b
        self.cocok_untuk = cocok_untuk
        self.alasan_gabungan = alasan_gabungan


lc = LightCone("In the Name of the World", 1, ["Acheron", "Firefly"],
               "Bonus ATK dan damage sesuai elemen")
rel = RelicSet("Passerby of Wandering Cloud", "Fleet of the Ageless",
               ["Support banket"],
               "Energy regen + DMG bonus saat skill")

print(lc.deskripsi())
print(rel.alasan_gabungan)
```

## Checklist Perbandingan

- [ ] Setiap Light Cone mencantumkan superimpose yang dicoba
- [ ] Relic set dicatat sebagai pasangan (2pc + 2pc)
- [ ] Alasan singkat jelas, tidak hanya "cocok" atau "bagus"
- [ ] Diuji pada setidaknya satu konten (MoC / Pure Fiction / Apocalyptic Shadow)
- [ ] Catatan terkait tim yang pakai kombinasinya ditulis di `catatan` jika perlu

## Topik Terkait

| Topik | Deskripsi | File |
|---|---|---|
| Komposisi Tim | DPS, support, sustain per tim | docs/cara-mencatat-tim.md |
| Skor Komposisi | Skor stabilitas, damage, kemudahan | docs/catatan-comp-score.md |
| Per Konten | Hasil per konten: MoC, Pure Fiction | docs/catatan-per-konten.md |
| Rotation Speed | Kecepatan rotasi dan speed tuning | docs/catatan-rotation-speed.md |
