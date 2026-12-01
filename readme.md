# Logikai Játékgyűjtemény (Python & Tkinter)

Ez a projekt egy 7 klasszikus logikai játékot tartalmazó, egységes grafikus felülettel rendelkező Python alkalmazáscsomag. A játékok különálló logikai (`*_logic.py`) és grafikus (`*_gui.py`) modulokra vannak bontva, és egy központi főmenüből (`fomenu.py`) indíthatók.

## Tartalomjegyzék

- [Elérhető játékok](#elérhető-játékok)
- [Közös funkciók](#közös-funkciók)
- [Követelmények és futtatás](#követelmények-és-futtatás)
- [Projekt felépítése](#projekt-felépítése)

---

## Elérhető játékok

1. **Aknakereső** (`aknakereso`) – Klasszikus aknakereső első kattintásra garantált biztonságos zónával és logikai megoldóval.
2. **Kakuro** (`kakuro`) – Számrejtvény, ahol a sorok és oszlopok összegeinek meg kell egyezniük a fejlécben szereplő értékekkel ismétlődés nélkül.
3. **Labirintus** (`labirintus`) – Véletlenszerűen generált labirintus billentyűzetes irányítással és legrövidebb út kereséssel.
4. **Lámpa kapcsoló** (`lampa`) – *Lights Out* logikai játék, ahol minden lámpát le kell kapcsolni.
5. **Nonogram** (`nonogram`) – Képrejtvény, ahol a sorok és oszlopok melletti számok alapján kell kiszínezni a fekete blokkokat.
6. **N-Királynő** (`nqueens`) – Sakktáblás logikai feladat, ahol $N$ királynőt kell ütésmentesen elhelyezni fix kezdőbábuk mellett.
7. **Sudoku** (`sudoku`) – Klasszikus $9 \times 9$-es számrejtvény visszalépéses (backtracking) generátorral és megoldóval.

---

## Közös funkciók

Mind a 7 játék egységes felépítést és kezelőfelületet kapott:

- **Nehézségi szint választó:** `Könnyű`, `Közepes` és `Nehéz` szintek minden játékban.
- **Automatikus ablakméretezés:** Az ablakok a tábla méretéhez igazodnak nehézségváltáskor is.
- **Játékszabályok (`ℹ` gomb):** A bal felső sarokban található gombbal bármikor megnyitható az adott játék leírása.
- **Segítség gomb:** Gombnyomásonként egyetlen lépést vagy helyes mezőt fed fel.
- **Megoldás gomb:** Megmutatja a teljes megoldást vagy a legrövidebb utat.
- **Ellenőrzés gomb:** Visszajelzést ad a hibás mezőkről, sorokról vagy oszlopokról (a kitöltős játékoknál).

---

## Követelmények és futtatás

A projekt kizárólag a Python beépített (standard) könyvtárait használja (`tkinter`, `random`, `itertools`, `subprocess`, `os`, `sys`), így nincs szükség külső csomagok telepítésére.

- **Python verzió:** Python 3.8 vagy újabb

### Indítás

Nyiss egy terminált a projekt mappájában, majd futtasd a főmenüt:

```bash
python python/fomenu.py
```

A játékok külön-külön is elindíthatók a saját `*_gui.py` fájljuk futtatásával, például:

```bash
python python/sudoku_gui.py
```

---

## Projekt felépítése

```text
Halado_programozas_projekt-main/
├── README.md                  # Projekt áttekintés és futtatási útmutató
├── DOKUMENTACIO.md            # Részletes technikai dokumentáció kódrészletekkel
└── python/
    ├── fomenu.py              # Központi játékválasztó menü
    ├── aknakereso_logic.py    # Aknakereső logika
    ├── aknakereso_gui.py      # Aknakereső GUI
    ├── kakuro_logic.py        # Kakuro logika
    ├── kakuro_gui.py          # Kakuro GUI
    ├── labirintus_logic.py    # Labirintus generátor (DFS) és megoldó (BFS)
    ├── labirintus_gui.py      # Labirintus GUI
    ├── lampa_logic.py         # Lámpa kapcsoló logika és megoldó
    ├── lampa_gui.py           # Lámpa kapcsoló GUI
    ├── nonogram_logic.py      # Nonogram logika
    ├── nonogram_gui.py        # Nonogram GUI
    ├── nqueens_logic.py       # N-Királynő backtracking logika
    ├── nqueens_gui.py         # N-Királynő GUI
    ├── sudoku_logic.py        # Sudoku backtracking logika
    └── sudoku_gui.py          # Sudoku GUI
```