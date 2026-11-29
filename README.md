# SIFT video studio
1. Apri questa cartella con Claude Code (`cd sift-video-studio && claude`). Legge `CLAUDE.md` e sa gia' regole, stato e comandi.
2. Copia `EFFETTI` e `EFFETTI LYNX` dentro `effetti/` (o imposta `SIFT_EFFETTI`, `SIFT_EFFETTI_LYNX`).
3. Installa: `pip install playwright pillow numpy scipy && playwright install chromium`, e `ffmpeg`.
4. Prova: `python tools/studio.py shot video2 0.2 8.5 20` e `python tools/studio.py build video2 v15`.
