"""Skor sederhana untuk membandingkan komposisi tim Honkai: Star Rail.

Nilai tiap aspek 1-5, lalu diberi bobot:
    stabilitas 40%, damage 40%, kemudahan rotation 20%
"""
from dataclasses import dataclass, field


@dataclass
class Team:
    nama: str
    stabilitas: int
    damage: int
    kemudahan: int
    catatan: str = ""

    def skor(self) -> float:
        return round(self.stabilitas * 0.4 + self.damage * 0.4 + self.kemudahan * 0.2, 2)


@dataclass
class Lab:
    teams: list[Team] = field(default_factory=list)

    def tambah(self, tim: Team) -> None:
        self.teams.append(tim)

    def peringkat(self) -> list[Team]:
        return sorted(self.teams, key=lambda t: t.skor(), reverse=True)

    def tampilkan(self) -> None:
        print(f"{'Tim':28} {'Stab':>4} {'Dmg':>4} {'Mudah':>5} {'Skor':>5}")
        print("-" * 52)
        for tim in self.peringkat():
            print(f"{tim.nama:28} {tim.stabilitas:>4} {tim.damage:>4} {tim.kemudahan:>5} {tim.skor():>5}")


if __name__ == "__main__":
    lab = Lab()
    lab.tambah(Team("Acheron / Pela / Aventurine / Bronya", 4, 5, 4))
    lab.tambah(Team("Firefly / HMC / Ruan Mei / Lingsha", 5, 4, 3))
    lab.tambah(Team("Herta / Himeko / Robin / Luocha", 4, 4, 5))
    lab.tampilkan()
