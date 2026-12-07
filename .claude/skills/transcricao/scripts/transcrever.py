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
base = saida / f"{video.stem}_transcricao"
base.with_suffix(".json").write_text(json.dumps({"video": video.name, "frases": frases}, ensure_ascii=False, indent=2), encoding="utf-8")
base.with_suffix(".txt").write_text("\n".join(f"[{ts(f['inicio'])} --> {ts(f['fim'])}] {f['texto']}" for f in frases), encoding="utf-8")
print(f"{len(frases)} frases -> {base}.txt / .json")
