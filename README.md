# Halado_programozas_projekt
## 🎮 Logikai Játékgyűjtemény
Egy Pythonban írt, átfogó asztali logikai játékgyűjtemény, amely 7 klasszikus feladványt foglal magába. A projekt egy közös grafikus főmenüből vezérelhető, és minden játék egységes felépítéssel, választható nehézségi szintekkel, lépésenkénti segítség (Hint) funkcióval, beépített megoldó algoritmussal (Solver), valamint a tartalomhoz igazodó felülettel rendelkezik.

## 🌟 Funkciók és Jellemzők
* **Központi Főmenü:** Az összes játék egyetlen, letisztult indítóablakból (`fomenu.py`) érhető el, független folyamatként.
* **Lépésenkénti Segítség (Hint):** Minden játékban elérhető a **Segítség** gomb, amely gombnyomásonként egyetlen helyes lépést, mezőt vagy kattintást mutat meg elakadás esetén.
* **Beépített megoldó algoritmusok:** Különböző keresési és logikai algoritmusok (DFS, BFS, Backtracking, Chase the Lights, szabályalapú megoldó) biztosítják a feladványok automatikus megoldását. A Kakuro és a Nonogram azonnali megoldás-visszatöltést használ a felület megakadásának elkerülésére.
* **Dinamikus nehézségi szintek:** Minden játék 3 nehézségi szintet kínál (Könnyű, Közepes, Nehéz), ahol a pályaméret, az előre megadott elemek száma, az aknák száma vagy a keverés mértéke változik.
* **Tartalomhoz igazodó GUI:** A `tkinter` alapú ablakok nem használnak fix méretet; indításkor és nehézségi szint váltásakor is automatikusan a játéktér méretéhez igazodnak.
* **Beépített Súgó:** Minden játék bal felső sarkában található egy (ℹ) információs gomb a pontos játékszabályokkal és irányítással.

## 🧩 A gyűjteményben szereplő játékok
1. **Aknakereső (Minesweeper):** Klasszikus aknakereső 3 méretben (8×8, 10×10, 12×12), garantáltan biztonságos első kattintással, biztonságos mezőt felfedő segítséggel és logikai megoldóval.
2. **Sudoku:** 9×9-es tábla, ahol a nehézséget az eltávolított számok mennyisége (30, 45, 55) határozza meg. Backtracking alapú generátorral, ellenőrzővel és mezőnkénti segítséggel.
3. **Nonogram (Számrejtvény):** Képalkotó logikai játék 5×5, 10×10 és 15×15 méretben, háromállapotú mezőkkel, ellenőrzéssel és egy-egy mezőt felfedő segítséggel.
4. **Kakuro:** Számkeresztrejtvény 4×4, 5×5 és 6×6-os játéktérrel, a sorok és oszlopok összegeinek ellenőrzésével, valamint lépésenkénti segítséggel.
5. **Labirintus (Maze):** Mélységi kereséssel (DFS) generált útvesztő (11×11, 15×15, 31×31), amelyben a játékos a nyílbillentyűkkel mozoghat, a segítség egy lépéssel előrevisz, a megoldó pedig szélességi kereséssel (BFS) mutatja meg a legrövidebb utat.
6. **Lámpa oltogatós (Lights Out):** Logikai lámpakapcsoló játék (3×3, 5×5, 7×7), garantáltan megoldható pályagenerálással, egy kattintást kiemelő segítséggel és Chase the Lights megoldóval.
7. **N-Királynő (N-Queens):** Sakktábla-feladvány (6×6, 8×8, 10×10) fix kiinduló királynőkkel, ütközésellenőrzéssel, új királynőt elhelyező segítséggel és backtracking megoldóval.

## 🛠️ Telepítés és Futtatás
A projekt futtatásához mindössze Python 3 telepítése szükséges. A grafikus felület a Python beépített `tkinter` könyvtárát használja, így külső csomagok (`pip install`) telepítésére nincs szükség.

```bash
cd python
python fomenu.py
