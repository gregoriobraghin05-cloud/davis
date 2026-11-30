# SIFT video studio

Spazio di lavoro per la serie di 16 video educativi SIFT su "leggere tra le righe" (leggere un'azienda prima di parlarle). Obiettivo commerciale: chi guarda contatta SIFT. SIFT e' una startup B2B con ARGUS (aggrega la lista), LYNX (approfondisce) e Collab. Sito: sifttechnology.com. Claim: "Tra le righe, oltre la lista." Frase fissa per i video successivi: "Il vantaggio non è scrivere prima. È scrivere sapendo."

Davis (Gregorio) scrive in italiano, tono diretto e casuale. Niente trattini lunghi (em-dash), italiano naturale, scrivi l'ora corrente in fondo a ogni risposta. Non fargli i complimenti, segnala subito errori e rischi, dichiara quanto sei sicuro su cio' che affermi.

## Come si lavora
Ogni video e' una cartella (`video1/`, `video2/`, ...) con:
- `scene.html`: tutta la grafica, pilotata da `window.setT(t)` (deterministica sul tempo, 1080x1350, 4:5, 30 fps).
- `video.json`: `boundaries` (tempi in cui spezzare i file scena) e `total`.
- `mix.py`: elenco degli eventi sonori `(t, wav, gain_db[, opzioni])`, usa `tools/mix_tools.py`.

Comandi (dalla radice):
- `python tools/studio.py shot video2 0.2 5 13.5` crea `video2/frames/sheet.png`, una striscia di fotogrammi da guardare PRIMA di ogni render.
- `python tools/studio.py build video2 v15` fa render, mix e `loudnorm`, scrive `video2/out/video2_v15.mp4`.
- Un solo render completo per richiesta. Se cambi solo il suono usa `mix` e poi `build` oppure rimuxa con `-c:v copy`.

Requisiti: Python 3, `playwright` (`pip install playwright pillow numpy scipy` e `playwright install chromium`), `ffmpeg`. Gli effetti sono le librerie di Davis: cartelle `EFFETTI` e `EFFETTI LYNX` in `effetti/`, oppure variabili `SIFT_EFFETTI` e `SIFT_EFFETTI_LYNX`, oppure `~/Desktop/COLLAB/` (vedi `tools/config.py`). Il font Inter e' incluso in `assets/fonts`.

Non puoi ascoltare l'audio: la sincronia degli effetti e' calcolata sui tempi di `setT`, non verificata a orecchio. Dillo sempre. Prima di consegnare un video importante fai ricontrollare i fotogrammi da un subagent (layout, tempi di lettura, testi, effetti allineati), poi applica le correzioni.

## Regole grafiche (approvate da Davis)
- Palette: carta `#F4F5F3`, inchiostro `#1E2321`, verde `#0B3D33` (verde2 `#0F5143`), menta `#5FD0B4`, corallo `#FF5A3C`. Font Inter. Sfondo a righe da quaderno (`.rules`, `.rules.g` su verde).
- Simboli in `assets/`: `SIFT_simbolo_verde.png` su carta, `SIFT_simbolo_bianco_su_nero.png` con `mix-blend-mode:screen` su verde. Card finale: simbolo 320 px, sito 40 px, tagline "leggere un’azienda prima di parlarle" 32 px.
- Testo dentro i box: parte da sinistra e il blocco e' centrato sull'asse verticale, non sull'orizzontale. Etichette e timbri dentro i bordi.
- Chat: messaggi del cliente a SINISTRA (bolle bianche), di chi scrive a DESTRA (verde). Sfondo a puntini, barra contatto alta 170 px (avatar, nome, "online"), barra di scrittura alta 160 px, chip delle date, orario dentro la bolla, doppia spunta disegnata come grafica (due spunte sovrapposte, menta quando letta, una grigia quando inviata).
- Margini minimi 50 px, testi informativi almeno 40 px (orari e spunte 30 px sono decorazione).
- Un elemento alla volta, con tempo per leggere: circa 0,3 s a parola piu' 0,6 s. Meglio un video piu' lungo che illeggibile. Il primo fotogramma deve gia' far capire il meccanismo.
- Transizioni pulite: wipe verde, dissolvenze, nessun taglio secco, nessun flash di sfondo. Il processo non si "spiattella": prima una pagina o una domanda, poi la spiegazione.

## Regole editoriali
- Niente voce (decisione di Davis): solo grafica ed effetti sonori. Usa SEMPRE gli effetti gia' presenti nelle sue librerie, mai suoni nuovi.
- Eccezione (Davis 30/11, video 3): ammessi anche suoni generati con earshot, salvati in `effetti/EARSHOT/` (nel repo). I 5 suoni di Davis caricati il 30/11 stanno in `effetti/PROVVISORI/` (non nel repo). Video 3 usa `mix_provvisorio.py`.
- Mappa effetti: chat = "Soft chat message bubble"; puntini che scrivono = "Very soft typing indicator" (anche per il testo scritto a macchina); date = "Giorno segnato"; tessere/carte = "Single card flip"; fusione/risucchio = "Papers rapidly sucked"; interfaccia che si apre = "Soft computer window"; wipe = EFFETTI 15; elemento che sale = 13; micro-elementi = 11 "tiny"; accenti = 12 "punch"; evidenziazione/riga che si accende = 17 "mark"; finale = 19 + 18 "glass".
- Nessun nome di azienda reale. I casi inventati portano la dicitura "esempio illustrativo". SIFT non e' presentato come intelligenza artificiale. Nessun prezzo. Non scrivere "dati non ricercabili sul web": e' falso. Il vero concetto e' "non stanno in nessuna lista".
- Ogni video chiude con la card "TRA LE RIGHE, OLTRE LA LISTA." e il sito.

## Stato dei video
- `video1/`: FINALE (v13, 54,5 s, solo effetti), approvato da Davis. Flusso lista, ARGUS, LYNX, aggancio. I percorsi sono come nel video 2.
- `video2/`: IN LAVORAZIONE (v14, 55 s). Sequenza: pagina di apertura "Un solo messaggio di aggancio per iniziare un rapporto commerciale." (4 s) → chat con un solo messaggio ("Ampliamento①, certificazione② e due nuove posizioni③: state cambiando i controlli di qualità?", cliente: "Ma ci conosci già?") → wipe verde con "Da dove arrivano queste informazioni?", "Qual è la linea che le unisce?", tre punti numerati uniti da una linea nel simbolo SIFT e "SIFT, con i suoi software, aggrega e arricchisce i dati che corrispondono alle tue esigenze." con ARGUS aggrega / LYNX arricchisce → scheda "Aldrovi Imballaggi" con "Quello che trovi ovunque" (3 righe grigie) e "Quello che nessuna lista ha" (3 fonti: permesso di ampliamento, albo del comune, 4 novembre; certificazione avviata, comunicato dell’azienda, 9 novembre; due posizioni aperte, pagina lavoro dell’azienda, 13 novembre; "esempio illustrativo") → schermata "Tre giorni dopo" → chat (tu: "No, ho letto quello che avete pubblicato."; cliente: "Capisco. Sì, è un tema che stiamo guardando."; tu: "E quando partirà?"; cliente: "Da gennaio. Se vuoi ne parliamo.") → "Stessa azienda. / Cambia cosa sai prima di scrivere." → card finale.

## Dal piano editoriale (PDF 23/11/2026)
- Fasi: 1-4 il vuoto (far sentire cosa manca, non spiegare il prodotto, chiudere con una domanda); 5-8 cosa si legge e cosa cambia; 9-12 approfondimenti; 13-16 dal caso all'abitudine.
- Ogni informazione mostrata ha fonte e data. La persona sbaglia per mancanza di informazione, mai di mestiere. Ogni apertura diversa. Si dice "noi" o "i nostri sistemi". Le esigenze sono ipotesi da verificare, mai intenzioni certe.
- La frase "Il vantaggio non è scrivere prima. È scrivere sapendo." compare la prima volta nel video 8.
- Dinamicità (decisione di Davis, 29/11): viene dal cambio di schermate (una ogni 2,5-3,5 s), non dalla velocità del testo.
- Il PDF e' superato su voce, sottotitoli e durate: vale questo file. Non aggiornare il PDF finche' Davis non lo chiede.
- Fonti coperte dal prodotto (confermate da Davis 30/11): autorizzazioni edilizie (albo), offerte di lavoro, comunicati aziendali, flussi doganali, organigramma e ruoli chiave, nuovi mercati esteri, nuovi clienti/partner dichiarati, movimenti dei concorrenti, recensioni e reputazione. Difficolta' (procedure, cassa integrazione): in attesa di decisione. Altri segnali (visure, bilanci, marchi, brevetti, certificazioni, aiuti pubblici, gare, fiere, impianti energia) NON confermati: non usarli.
- Persone: mostrare solo il ruolo, mai il nome (GDPR).
- Come lavora SIFT oggi (Davis 30/11): import/export (doganali), OpenAPI (ricerche puntuali sulle aziende, verificate con banche dati), segnali dinamici dal web raccolti con scraping. OpenAPI copre anche visure e bilanci (cambi amministratori, soci, sedi, fatturato): usabili. Recensioni e organigramma: NON mostrare la fonte (eccezione alla regola fonte+data: mostrare solo la data o niente). Si parte da dati di qualita'; l'interpretazione la fa il nostro algoritmo (a schermo: 'i nostri sistemi', mai IA). La forza vera e' l'INTERPRETAZIONE, non il dato: i video devono mostrare segnali -> lettura -> ipotesi da verificare.
- Video 3 e 4 sono rinforzo dei video 1-2 ma non devono sembrare ripetizione: punto di vista, apertura e dispositivi diversi (tabella in `testi/video3_video4.md`).

## Da fare, in ordine
1. Video 2: equilibrare l'uso dello spazio nella chat. Nella prima scena il messaggio sta in alto e resta un vuoto grande sopra la barra di scrittura: ricentrare verticalmente il blocco messaggio, chip e risposta. Proponi 3 varianti dello stesso fotogramma in un'unica striscia (`shot`) e fai scegliere a Davis prima del render.
2. Verificare che "Aldrovi Imballaggi" non sia un nome reale. Le fonti del permesso e della certificazione sono inventate: confermare con Davis (un avvio pratica di certificazione di rado e' pubblico, ora e' attribuito a un comunicato aziendale).
3. Il video 2 dura 55 s, sopra i 25-35 s inizialmente fissati: chiedere a Davis dove tagliare (righe grigie della scheda, conversazione finale).
4. Testo LinkedIn del video 2 (stile 4 righe, senza "Se ti interessa", l'invito sta nel post). Poi aggiornare il piano editoriale (md, Docs, Slides, PDF) al video 1 definitivo e al video 2.
5. Testi video 3 e 4 in `testi/video3_video4.md` (bozza 3): da approvare. Video 3 e successivi: partire da una copia di `video2/` (la chat e i componenti sono riutilizzabili), una cartella nuova per ogni video.

## Errori da non ripetere
- Non riempire il primo secondo: una sola idea per schermata.
- Non cambiare posizione solo per assecondare Davis: se una richiesta peggiora il video dillo, con motivo e alternativa.
- Non inventare date o fatti non coerenti (13 novembre 2026 e' un venerdi', 16 un lunedi', 19 un giovedi').
