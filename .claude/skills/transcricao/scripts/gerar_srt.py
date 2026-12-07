"""Gera legendas .srt (pt e en) a partir de trabalho/<nome>_transcricao.json já traduzido.
Uso: gerar_srt.py trabalho/<nome>_transcricao.json"""
import json, sys, pathlib
p = pathlib.Path(sys.argv[1]); d = json.loads(p.read_text(encoding="utf-8"))
def t(s):
    ms = round(s * 1000); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"
for lang in ("pt", "en"):
    faltando = [b["id"] for b in d["legendas"] if not b.get(lang)]
    if faltando: print(f"aviso: {lang} sem texto nos blocos {faltando[:10]}...")
    srt = "\n".join(f"{b['id']}\n{t(b['inicio'])} --> {t(b['fim'])}\n{b.get(lang,'')}\n" for b in d["legendas"])
    out = p.with_name(p.stem.replace("_transcricao", "") + f"_legenda_{lang}.srt"); out.write_text(srt, encoding="utf-8"); print(out)
