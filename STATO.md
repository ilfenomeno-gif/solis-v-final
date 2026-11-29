# Stato del Progetto — Solis v3.1

> **Sezione:** Root | **Livello:** Avanzamento | **Stato:** `[Core]` | **Aggiornato:** 2026-11-28

Stato aggiornato dopo la ratifica di **Solis Core v3.0**, l'aggiornamento **v3.1** del portale web a 4 pilastri (`web/index.html`) con motore vocale neurale **Kokoro-82M** e la ristrutturazione nella cartella canonica [`solis/`](README.md).

---

## Metriche della nuova struttura (`solis/`)

| Sezione | File | Contenuto principale | Stato |
|---|---|---|---|
| Root (`solis/`) | 5 | `README.md`, `CONVENZIONI.md`, `STATO.md`, `CHANGELOG.md`, `MAPPA-MIGRAZIONE.md` | ✅ Completo |
| `01-fonetica/` | 4 | Fonologia/ortografia, regole consonantiche, onomatopee e fonestemi | ✅ Completo |
| `02-grammatica/` | 20 | 19 moduli (articoli → decisioni codificate 1–6) + `README.md` | ✅ Completo |
| `03-sintassi/` | 3 | Proposizione e complementi, periodo, subordinate e ipotetico a 4 tipi | ✅ Completo |
| `04-lessico/` | 23 | **Dizionario Canonico (`dizionario/`, 1140 lemmi) + 11 sezioni grammaticali (`dizionario/sezioni/`)**, dizionario storico (784 voci), campi semantici, fraseologia/slang/idiomi, comunicazione, testi/abilità | ✅ Completo |
| `05-storia-e-cultura/` | 3 | Diacronia dal latino + mondo, geografia, cucina e cultura Solis | ✅ Completo |
| `06-varieta/` | 3 | Guide sistematiche per **Solis Fralis** e **Solis Iberic** | ✅ Completo |
| `07-esercizi/` | 2 | Esercizi guidati A2 → B1 con soluzioni e note di allineamento Core | ✅ Completo |
| `08-corpus/` | 46 | **36 testi** (28 originali: dialoghi, fabule, fiabe, poesie, racconti, romanzi + **8 classici famosi con parafrasi**) + 10 indici | ✅ Completo |
| `web/` | 54 | **Portale Web a 4 Pilastri v3.1** (`index.html`), **motore vocale neurale locale Kokoro-82M** (`solis_voice_server.py`, `avvia_solis_voce.bat`, 2 file modello ONNX/BIN, **42 clip WAV offline** + cache WAV), coniugatore verbale, ricerca su **1140 lemmi**, flashcard e laboratorio **Ascolto & Dettato (12)** | ✅ Completo |
| **Totale** | **163** | **Intero workspace consolidato + Solis Core v3.0/v3.1 + Portale 4 Pilastri & Audio Neurale** | ✅ Completo |

---

## Decisioni ratificate e traguardi v3.1

1. **Lettera `z` (ratificata v3.0)**: mantenuta come **irregolarità immutabile** di Solis (`/ts/` + esiti sibilanti contestuali).
2. **Accento grafico fonetico (ratificata v3.0)**: accento acuto/grave sulla reale vocale tonica (*erór, camìn, comùn, intelìgent*; piane naturali *belo, scrita, late, piza*).
3. **Forme canoniche primarie (ratificata v3.0)**: `ver` (avere), `ez` (essere), `agua` (acqua), `purque` (perché).
4. **Audio neurale di riferimento (completato v3.1)**: sintesi locale **Kokoro-82M** (7 voci romanze a 24 kHz senza chiavi API) + 42 clip WAV offline e laboratorio *Ascolto & Dettato*.
5. **Sviluppi futuri (`v3.x`)**: ulteriore espansione lessicale e nuovi testi letterari.
