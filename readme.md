# Generador de cartes de conjurs

Aplicació web estàtica (`index.html`) per generar i imprimir en **A4** un joc de cartes de conjurs a mida **63 × 88 mm** —l'estàndard de *Magic: The Gathering*— amb **2,5 mm de marge blanc exterior** (`0,25 cm`), suport per a portada i contraportada personalitzades amb previsualització, càlcul automàtic de DC, seguiment de conjurs al dia, fins a 3 contadors addicionals, impressió en orientació **apaïsat** o **vertical**, escala i compensació de revers, i guies de calibratge.

> **Nota sobre mides i fundes:** La mida exterior de cada carta (**63 × 88 mm**, o `2,5 × 3,5 in`) correspon a l'estàndard de *Magic: The Gathering* i altres jocs de cartes col·leccionables (JCC/TCG). Si tens previst **enfundar-les** (amb fundes estàndard de `66 × 91 mm` o similars), et recomanem fer abans una prova amb **Imprimir guies de calibratge** per verificar que l'escala d'impressió real del teu navegador i la teva impressora no redueixi ni eixampli el full (per exemple, ajustant el percentatge d'escala d'impressió si cal) i comprovar que el marge blanc exterior de `2,5 mm` i el marc de color endinsat `1 mm` queden còmodes un cop retallades i enfundades.

## Característiques principals

* **Selecció per classe, autocompletar i conjurs:**
  * Permet triar la classe de personatge (amb nom en català a la interfície i a les cartes) i introduir identificadors o noms de conjurs (un per línia), ordenats automàticament **per nivell i nom**.
  * **Cercador amb autocompletar** integrat sobre `index.json`: cerca per nom en català, identificador (`id` / `s`), nom en anglès (`e`) o escola, indica el nivell per a la classe activa (o si pertany a una altra classe o ja és a la llista) i afegeix el conjur al quadre de text amb clic o teclat (`↑`/`↓` i `Enter`).
  * **Conjurs fora de la classe (excepcions):** permet incloure conjurs d'altres classes o dominis amb la sintaxi `Nom del conjur / motiu de l'excepció nivell` (per exemple, `curar ferides lleus / Domini de curació 1`), detectant el número final sense necessitat de posar `#` davant (tot i que `#` continua sent compatible).
* **Format estàndard (63 × 88 mm) tipus *Magic: The Gathering*:** cartes de `6,3 × 8,8 cm` amb `2,5 mm` de marge blanc exterior, marc interior amb el color de l'escola de màgia (endinsat `1 mm`) i vista interactiva en pantalla on pots fer clic (o prémer `Enter`/`Espai`) per girar cada carta.
* **Paginació automàtica i reversos intel·ligents:**
  * Si la descripció cap a l'anvers, el revers mostra l'emblema i les dades de l'escola.
  * Si no hi cap, s'afegeix l'indicador `...` a l'anvers, el contingut continua al revers i s'adapta la mida de lletra i l'interlineat perquè hi càpiga millor.
* **Previsualització, portada, llegendes i contraportada:**
  * Selector d'estil de tapes amb **previsualització** de portada i contraportada i caselles per activar o desactivar portada i contraportada per separat.
  * **Portada:** mostra l'SVG seleccionat amb l'etiqueta de la classe; al revers inclou la fórmula de **Dificultat de salvació (DC)** (`10 + nivell del conjur + bonus de característica`), la llegenda de les **9 escoles de màgia** i la guia de **components** (`V`, `S`, `M`, `F`, `DF` i dobles `F/DF` o `M/DF`).
  * **Contraportada:** mostra l'SVG `<nom>_contra.svg` i, al revers, el nom del propietari, nivell/classe, caselles de **Conjurs al dia** (`Cantrips` amb rombes i `Nivell 1–9` amb caselles i càlcul de `DC` segons el bonus de característica) i fins a **3 contadors addicionals** (amb nom, màxim i nota).
* **Orientació configurable, calibratge i marques de tall:**
  * Suport per a **A4 apaïsat** (`4 × 2` cartes, `25,2 × 17,6 cm` de graella, mirall horitzontal) i **A4 vertical** (`2 × 3` cartes, `12,6 × 26,4 cm` de graella, mirall horitzontal), amb marques de tall als marges.
  * Ajust d'**escala d'impressió (%)** i **compensació del revers en X i Y (mm)** per corregir desplaçaments o escalats de la impressora.
  * Botó **Imprimir guies de calibratge** amb regles, quadrícula de referència i un quadrat de `5,0 × 5,0 cm` per comprovar les mides reals abans d'imprimir el joc complet.

## Estructura de fitxers esperada

Perquè el generador carregui totes les dades i il·lustracions correctament, cal mantenir aquesta estructura relativa respecte a `index.html`:

```text
.
├── index.html
├── descarregar_conjurs.py
├── dades-conjurs/
│   ├── index.json
│   └── <id-conjur>.json
└── assets/
    ├── escoles/
    │   ├── abjuracio.svg
    │   ├── conjuracio.svg
    │   ├── encantament.svg
    │   ├── endevinacio.svg
    │   ├── evocacio.svg
    │   ├── ilusio.svg
    │   ├── nigromancia.svg
    │   ├── transmutacio.svg
    │   └── universal.svg
    └── portades/
        ├── <estil>.svg
        └── <estil>_contra.svg
```

## Format JSON dels conjurs

Les dades dels conjurs es divideixen en dos tipus de fitxers dins la carpeta `dades-conjurs/`: l'índex general (`index.json`) i el fitxer detallat de cada conjur (`<id-conjur>.json`).

### 1. Índex de conjurs (`./dades-conjurs/index.json`)

Conté la llista base per cercar conjurs per identificador (`s` / `id`), nom (`n` / `nom`) o nom en anglès (`e`), i per comprovar el nivell disponible per a cada classe (`v`). Pot ser un array directe d'objectes o un objecte amb la clau `spells` / `conjurs` / `data`.

Exemple d'entrada a `index.json`:

```json
[
  {
    "s": "detectar-magia",
    "n": "Detectar màgia",
    "e": "Detect Magic",
    "esc": "endevinació",
    "sub": "",
    "d": [],
    "f": "core",
    "v": {
      "bard": 0,
      "cleric/oracle": 0,
      "druid": 0,
      "sorcerer/wizard": 0,
      "witch": 0
    }
  }
]
```

* **`s` / `id`:** identificador únic del conjur (ha de coincidir amb el nom del fitxer `<id-conjur>.json`).
* **`n` / `nom`:** nom del conjur en català.
* **`e`:** nom original en anglès (opcional).
* **`esc`:** escola de màgia (per assignar color i icona).
* **`sub`:** subescola (opcional).
* **`d`:** array de descriptors (opcional, per exemple `["foc"]` o `["afecta la ment"]`).
* **`f`:** font o manual de referència (opcional, per exemple `"core"` o `"apg"`).
* **`v`:** objecte que associa el nom de la classe (en anglès, tal com apareix al selector) amb el nivell del conjur per a aquella classe (`0` per a cantrips, `1`–`9` per a nivells).

### 2. Fitxer de detall del conjur (`./dades-conjurs/<id-conjur>.json`)

Quan un conjur és vàlid per a la classe seleccionada (o s'inclou com a excepció), es carrega el seu fitxer JSON individual per omplir els camps tècnics i la descripció de la carta.

Exemple de `<id-conjur>.json`:

```json
{
  "s": "detectar-magia",
  "n": "Detectar màgia",
  "e": "Detect Magic",
  "esc": "endevinació",
  "sub": "",
  "d": [],
  "f": "core",
  "c": {
    "temps": "1 acció estàndard",
    "components": "V, S",
    "abast": "60 peus",
    "objectiu": "Àrea - emanació en forma de con",
    "durada": "concentració, fins a 1 min./nivell (D)",
    "tirada": "cap",
    "resistencia": "no"
  },
  "desc": [
    "<p>Detectes auras màgiques. La quantitat d'informació que obtens depèn del temps que estudiis una àrea o un subjecte concret.</p>",
    "<p><strong>1r assalt:</strong> presència o absència d'auras màgiques.</p>"
  ]
}
```

* **`c` (camps mecànics):**
  * `temps`: temps de llançament.
  * `components`: components requerits (`V`, `S`, `M`, `F`, `DF`, etc.).
  * `abast`: abast del conjur.
  * `objectiu`: objectiu, efecte o àrea (pot ser un text o un array de textos que es concatenen amb ` — `).
  * `durada`: durada del conjur.
  * `tirada`: tirada de salvació.
  * `resistencia`: resistència a la màgia.
* **`desc` (descripció):** array de fragments HTML (com ara `<p>`, `<ul>`, `<table>`, etc.) o text pla. El generador distribueix aquests elements entre l'anvers i el revers segons l'espai disponible i ajusta la mida de lletra si cal.

## Descàrrega de conjurs i ús en local

### Descarregar o actualitzar les dades dels conjurs

Pots omplir o actualitzar la carpeta `dades-conjurs/` executant l'script de Python inclòs (`descarregar_conjurs.py`), que descarrega `index.json` i els fitxers JSON de cada conjur (ometent els que ja existeixen i registrant possibles errors a `dades-conjurs/errors_descarrega.log` si n'hi ha):

```bash
python3 descarregar_conjurs.py
```

### Executar el generador en local

Com que `index.html` carrega fitxers JSON i SVG mitjançant `fetch()`, cal servir-lo des d'un servidor HTTP local (obrir el fitxer directament amb `file://` pot provocar bloquejos per CORS):

```bash
# Amb Python 3
python3 -m http.server 8000
```

Després obre `http://localhost:8000` al navegador, configura la classe, la llista de conjurs (amb el cercador, l'àrea de text o excepcions del tipus `conjur / motiu nivell`) i les opcions de tapes, comptadors i orientació, prem **Generar cartes** i fes servir **Imprimir cartes** (o **Imprimir guies de calibratge**) per exportar a PDF o imprimir en A4.

## Consells d'impressió en PDF

* Tria **A4** i selecciona l'orientació desitjada tant al selector del generador com al diàleg d'impressió: **apaïsat** (`4 × 2` cartes per full) o **vertical** (`2 × 3` cartes per full).
* Fes primer una prova amb **Imprimir guies de calibratge** i mesura el quadrat de `5,0 × 5,0 cm` amb un regle; si cal, ajusta l'**Escala d'impressió (%)** i la **compensació del revers en X/Y (mm)** abans d'imprimir el joc sencer.
* Revisa que l'escala del diàleg d'impressió estigui al **100%** (o segons el teu calibratge) perquè les cartes mantinguin la mida estàndard de *Magic: The Gathering* (**63 × 88 mm**).
* Utilitza la impressió a **doble cara** i guia't per les marques de tall exteriors de cada bloc de cartes.