"""Confere/acha o atraso entre arquivos pelo som (correlação cruzada).
Uso: sincronizar.py referencia.(wav|mp4) outro1.mp4 [outro2.mp4 ...]
Imprime, para cada arquivo, quantos segundos ele está ATRASADO (+) ou ADIANTADO (-) em relação à referência."""
import subprocess, sys, numpy as np

SR = 2000  # taxa baixa: rápido e suficiente para alinhar (precisão ~1 ms após refino)

def envelope(path, sr=SR, dur=600):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-t", str(dur), "-ac", "1", "-ar", str(sr),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    x = np.abs(x - x.mean())
    k = max(1, sr // 100)  # suaviza ~10 ms: microfones diferentes têm timbres diferentes, o envelope é parecido
    x = np.convolve(x, np.ones(k) / k, "same")
    return (x - x.mean()) / (x.std() + 1e-9)

def atraso(ref, outro, sr=SR):
    n = 1 << int(np.ceil(np.log2(len(ref) + len(outro))))
    c = np.fft.irfft(np.fft.rfft(outro, n) * np.conj(np.fft.rfft(ref, n)), n)
    lag = int(np.argmax(c)); lag = lag - n if lag > n // 2 else lag
    conf = float(c.max() / (np.sqrt((ref**2).sum() * (outro**2).sum()) + 1e-9))
    return lag / sr, conf

ref = envelope(sys.argv[1])
for f in sys.argv[2:]:
    s, conf = atraso(ref, envelope(f))
    status = "OK (já sincronizado)" if abs(s) < 0.04 else ("atrasado" if s > 0 else "adiantado")
    print(f"{f}: {s:+.3f} s  {status}  confiança={conf:.2f}{'  (baixa! confira manualmente)' if conf < 0.3 else ''}")
