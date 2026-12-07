"""Transcreve um vídeo/áudio com Whisper (pt) e salva frases com tempo em trabalho/."""
import json, sys, pathlib, whisper

def ts(s):
    h, r = divmod(s, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"

video = pathlib.Path(sys.argv[1]); saida = pathlib.Path(sys.argv[2]); modelo = sys.argv[3] if len(sys.argv) > 3 else "turbo"
saida.mkdir(parents=True, exist_ok=True)
r = whisper.load_model(modelo).transcribe(str(video), language="pt", word_timestamps=True, verbose=False)
frases = [{"inicio": round(s["start"], 2), "fim": round(s["end"], 2), "texto": s["text"].strip(),
           "palavras": [{"p": w["word"].strip(), "i": round(w["start"], 2), "f": round(w["end"], 2)} for w in s.get("words", [])]}
          for s in r["segments"]]
# Blocos de legenda: 3 a 6 palavras, quebrando em pausas e pontuação
def blocos(frases, max_pal=6, max_chars=34, pausa=0.4):
    out, cur = [], []
    pal = [w for f in frases for w in f["palavras"] if w["p"]]
    for i, w in enumerate(pal):
        cur.append(w)
        prox = pal[i + 1] if i + 1 < len(pal) else None
        texto = " ".join(x["p"] for x in cur)
        fim = (prox is None or len(cur) >= max_pal or len(texto) >= max_chars
               or (prox["i"] - w["f"]) > pausa or (w["p"][-1] in ".?!," and len(cur) >= 3))
        if fim:
            out.append({"id": len(out) + 1, "inicio": cur[0]["i"], "fim": w["f"], "pt": texto, "en": ""})
            cur = []
    return out

base = saida / f"{video.stem}_transcricao"
base.with_suffix(".json").write_text(json.dumps({"video": video.name, "frases": frases, "legendas": blocos(frases)}, ensure_ascii=False, indent=2), encoding="utf-8")
base.with_suffix(".txt").write_text("\n".join(f"[{ts(f['inicio'])} --> {ts(f['fim'])}] {f['texto']}" for f in frases), encoding="utf-8")
print(f"{len(frases)} frases -> {base}.txt / .json")
