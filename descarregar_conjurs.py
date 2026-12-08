import json
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

BASE_URL = "https://enrolats.cat/dades-conjurs/"
INDEX_URL = f"{BASE_URL}index.json"
DESTINACIO = Path("dades-conjurs")
RETARDS_SEGONS = 0.05
MAX_REINTENTS = 3
USER_AGENT = "SpellcardsDownloader/1.0"


def obtenir_json(url: str, reintents: int = MAX_REINTENTS):
    req = Request(url, headers={"User-Agent": USER_AGENT})
    for intent in range(1, reintents + 1):
        try:
            with urlopen(req, timeout=20) as resposta:
                return json.loads(resposta.read().decode("utf-8"))
        except HTTPError as e:
            if e.code == 404:
                raise FileNotFoundError(f"No s'ha trobat (404): {url}") from e
            if intent == reintents:
                raise RuntimeError(f"Error HTTP {e.code} a {url}") from e
        except (URLError, TimeoutError, json.JSONDecodeError) as e:
            if intent == reintents:
                raise RuntimeError(f"Error de xarxa o JSON a {url}: {e}") from e
        time.sleep(0.5 * intent)


def extreure_ids_conjurs(raw_index) -> list[str]:
    if isinstance(raw_index, list):
        elements = raw_index
    elif isinstance(raw_index, dict):
        elements = (
            raw_index.get("spells")
            or raw_index.get("conjurs")
            or raw_index.get("data")
            or []
        )
    else:
        raise ValueError("Format d'índex no reconegut.")

    ids = []
    vistos = set()
    for item in elements:
        if isinstance(item, str):
            spell_id = item.strip()
        elif isinstance(item, dict):
            spell_id = str(item.get("s") or item.get("id") or "").strip()
        else:
            continue

        if spell_id and spell_id not in vistos:
            vistos.add(spell_id)
            ids.append(spell_id)

    return ids


def descarregar_conjurs(sobreescriure: bool = False) -> None:
    DESTINACIO.mkdir(parents=True, exist_ok=True)

    print(f"Descarregant índex des de {INDEX_URL}...")
    raw_index = obtenir_json(INDEX_URL)
    index_path = DESTINACIO / "index.json"
    index_path.write_text(
        json.dumps(raw_index, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    ids_conjurs = extreure_ids_conjurs(raw_index)
    print(f"S'han trobat {len(ids_conjurs)} conjurs a l'índex.")

    descarregats = 0
    oemesos = 0
    errors = []

    for idx, spell_id in enumerate(ids_conjurs, start=1):
        out_file = DESTINACIO / f"{spell_id}.json"
        if out_file.exists() and not sobreescriure:
            oemesos += 1
            continue

        url_conjur = f"{BASE_URL}{quote(spell_id, safe='')}.json"
        try:
            detall = obtenir_json(url_conjur)
            out_file.write_text(
                json.dumps(detall, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            descarregats += 1
            if idx % 25 == 0 or idx == len(ids_conjurs):
                print(f"[{idx}/{len(ids_conjurs)}] Processats ({descarregats} nous, {oemesos} ja existents)")
        except Exception as e:
            errors.append((spell_id, str(e)))
            print(f"[{idx}/{len(ids_conjurs)}] ERROR amb '{spell_id}': {e}")

        if RETARDS_SEGONS > 0:
            time.sleep(RETARDS_SEGONS)

    print("\nResum:")
    print(f"  - Nous descarregats: {descarregats}")
    print(f"  - Ja existents (omesos): {oemesos}")
    print(f"  - Errors: {len(errors)}")
    if errors:
        log_errors = DESTINACIO / "errors_descarrega.log"
        log_errors.write_text(
            "\n".join(f"{sid}\t{msg}" for sid, msg in errors) + "\n",
            encoding="utf-8",
        )
        print(f"  - Detall d'errors guardat a: {log_errors}")


if __name__ == "__main__":
    descarregar_conjurs(sobreescriure=False)