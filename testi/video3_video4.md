# Testi video 3 e video 4 (bozza 1)

Obiettivo: molto più dinamici dei video 1 e 2 senza violare la regola di lettura (0,3 s a parola + 0,6 s).
La dinamicità viene da **meno parole per schermata e più schermate**, non da testi più veloci.

Misure sui video esistenti (ffmpeg, cambi di scena e silenzi oltre 1,5 s):

| | durata | cambi di schermata | tempo medio per schermata | silenzio |
|---|---|---|---|---|
| video 1 v13 | 54,5 s | ~10 | ~5 s | ~14 s (25%) |
| video 2 v15 | 55 s | ~8 | ~6-7 s | ~24 s (45%) |
| obiettivo 3 e 4 | 25-28 s | 9-11 | ~2,5 s | sotto il 15% |

Regole tenute: nessuna azienda reale (nomi inventati, vedi verifica in fondo), "esempio illustrativo", SIFT non presentato come IA, niente prezzi, "non stanno in nessuna lista", frase fissa, card finale.

---

## Video 3: "Due messaggi"

Formato: schermo diviso in due, sopra chi scrive subito, sotto chi scrive sapendo. Stessa azienda, stessa settimana.
Nota grafica: due chat intere non entrano in 1350 px (barre da 170 + 160 px ciascuna). Serve una chat ridotta per lo split: niente barra di scrittura, intestazione da 90 px. È una deroga alle regole chat approvate: da confermare.

| t (s) | schermata | testo | parole | effetto |
|---|---|---|---|---|
| 0,0-2,4 | split già visibile, nome al centro | sopra "Scrive subito" · sotto "Scrive sapendo" · centro "Lanfredi Serramenti" | 6 | 11 tiny sulle etichette |
| 2,4-5,7 | sopra: chip "Lun 30 novembre", puntini, bolla verde | "Buongiorno, siamo leader nell'automazione. Possiamo sentirci?" | 7 | typing + chat bubble |
| 5,7-7,5 | sopra: una spunta grigia, poi timbro corallo | "Nessuna risposta." | 2 | 12 punch |
| 7,5-9,3 | sotto si accende, carta 1 | "Nuovo capannone a Udine" | 4 | card flip |
| 9,3-10,8 | carta 2 | "Cercano 2 manutentori" | 3 | card flip |
| 10,8-12,9 | carta 3 | "Linea di verniciatura in arrivo" | 5 | card flip |
| 12,9-16,8 | sotto: chip "Mer 2 dicembre", puntini, bolla verde | "Per la nuova linea di Udine: chi seguirà la manutenzione?" | 10 | typing + chat bubble |
| 16,8-19,2 | sotto: risposta bianca, doppia spunta menta. Sopra resta "Nessuna risposta" | "Sono io. Sentiamoci giovedì." | 4 | chat bubble |
| 19,2-21,6 | wipe verde | "Il vantaggio non è scrivere prima." | 6 | 15 wipe |
| 21,6-23,1 | stessa pagina, riga menta | "È scrivere sapendo." | 3 | 12 punch |
| 23,1-26,5 | card finale | "TRA LE RIGHE, OLTRE LA LISTA." + sito | | 19 + 18 glass |

Durata: ~26,5 s. Didascalia "esempio illustrativo" in basso dalla carta 1 in poi.
Date: 30 novembre 2026 è lunedì, 2 dicembre mercoledì, giovedì è il 3 (verificato).

---

## Video 4: "Indovina"

Formato: gioco. Tre indizi, chi guarda prova a indovinare, poi la risposta. Può diventare un formato fisso della serie (un "Indovina" ogni 3-4 video).

| t (s) | schermata | testo | parole | effetto |
|---|---|---|---|---|
| 0,0-2,4 | tre carte coperte già visibili | "3 indizi. Indovina cosa sta facendo." | 6 | 11 tiny |
| 2,4-4,2 | carta 1 si gira | "Sito tradotto in tedesco" | 4 | card flip |
| 4,2-6,0 | carta 2 | "Cerca un responsabile export" | 4 | card flip |
| 6,0-8,4 | carta 3 | "Stand prenotato alla fiera di Colonia" | 6 | card flip |
| 8,4-9,9 | conto alla rovescia 3, 2, 1 | numeri grandi | | 11 tiny x3 |
| 9,9-11,7 | risposta, grande, menta su verde | "Sta aprendo alla Germania." | 4 | 12 punch + 17 mark |
| 11,7-14,4 | le carte si risucchiano in una riga grigia di lista | "Nella lista: Brollo Arredi, arredamento, Treviso." | 6 | papers sucked |
| 14,4-17,4 | | "Nessuno di questi indizi sta in una lista." | 8 | 13 sale |
| 17,4-20,7 | (opzionale, per l'obiettivo commerciale) | "ARGUS ti dà la lista. LYNX trova gli indizi." | 9 | soft computer window |
| 20,7-23,1 | wipe verde | "Il vantaggio non è scrivere prima." | 6 | 15 wipe |
| 23,1-24,6 | | "È scrivere sapendo." | 3 | 12 punch |
| 24,6-28,0 | card finale | | | 19 + 18 glass |

Durata: ~28 s con la riga ARGUS/LYNX, ~24,7 s senza.

---

## Verifiche ancora aperte
- "Lanfredi Serramenti" e "Brollo Arredi": una ricerca web non ha trovato aziende con questi nomi. Non è una verifica completa (registro imprese non consultato).
- Gli indizi non hanno la fonte scritta (nel video 2 c'era: "albo del comune · 4 novembre"). Toglierla rende tutto più veloce ma meno credibile. Alternativa: fonte a 30 px come decorazione, ma la regola dice che i testi informativi stanno a 40 px.
