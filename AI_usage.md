# Mesterséges intelligencia (MI) használatának dokumentációja

## Használt MI-eszköz
* **Google Gemini**

## Milyen feladatokra használtam?
1. **Kód refaktorálása és egységesítése:** A 7 játék logikai (`*_logic.py`) és grafikus (`*_gui.py`) moduljainak egyszerűsítése, közös szerkezet kialakítása (`LEVELS` szótár, egységes gombsor).
2. **Új funkciók hozzáadása:** Lépésenkénti **Segítség (Hint)** gomb implementálása minden játékhoz, valamint dinamikus ablakméretezés (`self.root.geometry("")`) beépítése.
3. **Hibakeresés (Debugging):** Futtatás közben felmerülő hibák azonosítása és javítása.
4. **Kinézet szépítése és felépítése

## Fontosabb promptok
* *"Hasonlítsd össze mik a hiányosságok, hogy összes fájlban ugyanazok a funkciók legyenek"* – a 7 játék egységesítéséhez.
* *"Az egész legyen olyan, hogy ne fix ablakméret, hanem igazodjon a tartalomhoz"* – a dinamikus méretezéshez.
* *"Hogyan tudnám kivitelezni a Segítség gombot, ami megnyomáskor ad egy segítséget"* – a lépésenkénti hint logika kidolgozásához.
* *"A főmenü gomboknál azt írja, nem található az adott fájl"* / *"`_tkinter.TclError: unknown color name ""`"* – a konkrét futási hibák javításához.

## Kapott eredmények
* Mind a 15 Python fájl (főmenü + 7 logikai + 7 GUI modul) egységes, letisztított verziója.
* Minden játékban működő 3 nehézségi szint, `ℹ` súgó gomb, lépésenkénti **Segítség**, **Megoldás**, valamint automatikus ablakméretezés.

## Saját ellenőrzés és módosítások
* Az összes játékot és a főmenüt helyben ((Windows, Python 3)és vs code-ban) végigteszteltem, minden nehézségi szinten és gombnál.
* Futtatás közben kiszűrtem két valós hibát (a főmenü relatív munkakönyvtár-hibáját és az Aknakereső 0-ás mezőjének üres színnevét), amelyeket a javítás után újraellenőriztem.
