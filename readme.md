# Generador de cartes de conjurs

Aplicació web estàtica (`index.html`) per generar i imprimir en **A4** un joc de cartes de conjurs a mida **63 × 88 mm** amb **1,5 mm de marge blanc exterior**, suport per a portada i contraportada personalitzades, càlcul de DC, seguiment de conjurs al dia i contadors addicionals.

## Característiques principals

* **Selecció per classe i conjurs:** permet triar la classe de personatge (amb mapeig a català) i introduir identificadors o noms de conjurs (un per línia) ordenats automàticament per nivell i nom.

* **Format estàndard de cartes (63 × 88 mm):** cada carta inclou un marge blanc de `1,5 mm` i un marc interior amb el color associat a l'escola de màgia.

* **Paginació automàtica i reversos intel·ligents:**

  * Si la descripció cap a l'anvers, el revers mostra l'emblema i les dades de l'escola.

  * Si el text no hi cap, s'afegeix l'indicador `...` i el contingut continua automàticament al revers.

* **Portada, llegendes i contraportada:**

  * **Portada:** mostra l'SVG seleccionat amb l'etiqueta de la classe; al revers inclou la fórmula de **Dificultat de salvació (DC)**, la llegenda de les **9 escoles de màgia** i la guia de **components** (`V`, `S`, `M`, `F`, `DF` i dobles `F/DF` o `M/DF`).

  * **Contraportada:** mostra l'SVG `<nom>_contra.svg` i, al revers, el nom del propietari, nivell/classe, caselles de **Conjurs al dia** (`Cantrips` amb rombes i `Nivell 1–9` amb caselles i valor de `DC`) i fins a **3 contadors addicionals** amb nota.

* **Impressió a doble cara i marques de tall:** genera blocs de **3 × 3 cartes** per pàgina en orientació vertical (`A4`), amb reversos reordenats per columnes per facilitar la impressió a doble cara per vora llarga i marques de tall als marges.

## Estructura de fitxers esperada

Perquè el generador carregui totes les dades i il·lustracions correctament, cal mantenir aquesta estructura relativa respecte a `index.html`:

```text
.
├── index.html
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

Quan un conjur és vàlid per a la classe seleccionada, es carrega el seu fitxer JSON individual per omplir els camps tècnics i la descripció de la carta.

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

## Ús en local

Com que `index.html` carrega fitxers JSON i SVG mitjançant `fetch()`, cal servir-lo des d'un servidor HTTP local (obrir el fitxer directament amb `file://` pot provocar bloquejos per CORS):

```bash
# Amb Python 3
python3 -m http.server 8000
```

Després obre `http://localhost:8000` al navegador, configura la classe, la llista de conjurs i les opcions de tapes/comptadors, prem **Generar cartes** i fes servir **Imprimir cartes** per exportar a PDF o imprimir en A4.

## Consells d'impressió en PDF

* Selecciona **A4** en orientació **vertical** (`portrait`).

* Desactiva o revisa l'escalat del navegador perquè es mantinguin les dimensions reals de **63 × 88 mm** per carta.

* Utilitza la impressió a **doble cara (vora llarga)** i guia't per les marques de tall exteriors de cada bloc de `3 × 3` cartes.