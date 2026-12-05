"""Vérifie que chaque citation figure mot pour mot dans le texte extrait du support (à la page indiquée).
Usage : python tools/verify.py <dossier_des_textes_extraits>
Les textes extraits ne sont pas publiés (supports des enseignants)."""
import sys, re, importlib, pathlib, unicodedata
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from sources import SOURCES
from subjects import SUBJECTS

def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("\u00a0", " ").replace("\u2019", "'").replace("\u2018", "'")
    return re.sub(r"\s+", " ", s).strip().lower()

def pages(path):
    txt = path.read_text(encoding="utf-8", errors="ignore")
    parts = re.split(r"===== (?:PAGE|SLIDE|CELL) (\d+) =====", txt)
    d = {0: parts[0]}
    for i in range(1, len(parts) - 1, 2):
        d[int(parts[i])] = d.get(int(parts[i]), "") + parts[i + 1]
    return {k: norm(v) for k, v in d.items()}, norm(txt)

def main(txtdir):
    txtdir = pathlib.Path(txtdir)
    cache, bad, n = {}, 0, 0
    for subj in SUBJECTS:
        for q in subj["questions"]:
            for quote, key, page in q["cit"]:
                if key == "EXT":
                    continue
                n += 1
                fn = SOURCES[key][1]
                if fn not in cache:
                    cache[fn] = pages(txtdir / fn)
                pg, whole = cache[fn]
                nq = norm(quote)
                if page is not None and nq in pg.get(page, ""):
                    continue
                if page is None and nq in whole:
                    continue
                where = [p for p, t in pg.items() if nq in t]
                bad += 1
                print(f"[{q['id']}] {key} p.{page} -> trouvé p.{where or 'NULLE PART'} : {quote[:80]}")
    print(f"{n} citations vérifiées, {bad} problème(s).")
    return bad

if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1]) else 0)
