# Halado_programozas_projekt
## 🎮 Logikai Játékgyűjtemény
Egy Pythonban írt, átfogó asztali logikai játékgyűjtemény, amely 7 klasszikus feladványt foglal magába. A projekt egy közös grafikus főmenüből vezérelhető, és minden játék beépített intelligens megoldó algoritmussal (Solver), választható nehézségi szintekkel, valamint reszponzív felülettel rendelkezik.

## 🌟 Funkciók és Jellemzők
* **Központi Főmenü:** Az összes játék egyetlen, letisztult indítóablakból érhető el.
* **Beépített megoldó algoritmusok:** Különböző keresési és optimalizációs algoritmusok (DFS, BFS, Backtracking) biztosítják a feladványok automatikus megoldását. A komplexebb játékok (Kakuro, Nonogram) memóriatakarékos "instant-solve" logikát használnak a felhasználói felület megakadásának elkerülésére.
* **Dinamikus nehézségi szintek:** Játéktól függően a pályaméret (pl. 5x5-től 31x31-ig), az előre megadott elemek száma, vagy a keverés mértéke változtatható.
* **Reszponzív GUI:** A `tkinter` keretrendszerre épülő ablakok automatikusan igazodnak az átméretezéshez, arányosan nyújtva a játékteret.
* **Beépített Súgó:** Minden játék tartalmaz egy (ℹ️) információs gombot a pontos játékszabályokkal.

## 🧩 A gyűjteményben szereplő játékok
1. **Aknakereső (Minesweeper):** A klasszikus játék 3 nehézségi szinten, automatikus biztonságosmező-generálással az első kattintásnál.
2. **Sudoku:** 9x9-es tábla, ahol a nehézséget a kezdő számok mennyisége határozza meg. Backtracking alapú generátorral és ellenőrzővel.
3. **Nonogram (Számrejtvény):** Képalkotó logikai játék 5x5, 10x10 és 15x15 méretben. 
4. **Kakuro:** Számkeresztrejtvény dinamikus rácsméretezéssel, a sorok és oszlopok összegeinek folyamatos validálásával.
5. **Labirintus (Maze):** Mélységi kereséssel (DFS) generált útvesztő, amelyben a játékos a nyilakkal mozoghat, az auto-megoldó pedig szélességi kereséssel (BFS) mutatja meg a legrövidebb utat.
6. **Lights Out:** Logikai lámpaoltogatós játék, dinamikus mezőméretekkel és optimalizált lépésszámláló megoldóval.
7. **N-Királynő (N-Queens):** Sakktábla-feladvány (6x6, 8x8, 10x10), ahol a játékosnak és a gépnek úgy kell elhelyeznie a királynőket, hogy azok ne üssék egymást.

## 🛠️ Telepítés és Futtatás
A projekt futtatásához mindössze a Python (3.x) telepítése szükséges. A grafikus felület a Python beépített `tkinter` könyvtárát használja, így külső csomagok (pip install) telepítésére nincs szükség.
