# Changelog — Solis

> **Sezione:** Root | **Stato:** `[Core]` | **Fonti:** `CHANGELOG.md` (storico 1.0.0–1.1.7) + ristrutturazione v2.0.0–v3.1.0

## [3.1.0] — Portale Linguistico a 4 Pilastri, Voci Neurali Kokoro-82M e Dettato Interattivo (2026-11-28)

### Nuova architettura del portale web (`web/index.html`)
- Ricostruita [`web/index.html`](web/index.html) secondo l'architettura UX a **4 pilastri** (*1 · Scopri*, *2 · Impara*, *3 · Strumenti*, *4 · Biblioteca*), con ricerca universale **`Ctrl+K`**, temi **Chiaro / Seppia / Scuro**, **Comparatore Pan-Romanzo**, **Parola del Giorno**, **Percorso Guidato A1–B1 (6 unità)**, **Frasario Situazionale**, **Quiz v3.0 (10 domande)**, **Coniugatore Verbale Core v3.0** (diretto e inverso), **documentazione a 3 colonne** con indice destro e **pop-up click-any-word** su tutti i **36 testi** del corpus.

### Voci neurali naturali Kokoro-82M & Laboratorio Ascolto/Dettato
- Integrato il motore vocale neurale locale **Kokoro-82M** ([`solis_voice_server.py`](web/solis_voice_server.py) + [`avvia_solis_voce.bat`](web/avvia_solis_voce.bat)) con **7 voci romanze naturali a 24 kHz** (`if_sara`, `im_nicola`, `ef_dora`, `em_alex`, `ff_siwis`, `pf_dora`, `pm_alex`), zero chiavi API, streaming a frasi e cache WAV su disco/RAM.
- Pre-generato il pacchetto offline da **42 clip WAV** in [`web/audio-pack/manifest.json`](web/audio-pack/manifest.json) per l'ascolto istantaneo senza server.
- Aggiunto il laboratorio interattivo **`🎧 Ascolto & Dettato (12)`** in *2 · Impara* con accenti rapidi (`á é í ó ú à è ì ò ù`) e correzione intelligente sull'accento reale v3.0.

---

## [3.0.0] — Ratifica Norma Solis Core v3.0 e Portale Web Integrale (`web/index.html`) (2026-11-28)

### Decisioni linguistiche v3.0
- **Lettera `z`**: ratificata come **irregolarità storica immutabile** di Solis.
- **Accento grafico fonetico**: eliminazione delle doppie consonanti con accento acuto/grave sulla reale vocale tonica (*erór, camìn, comùn, intelìgent*), eliminando gli spostamenti artificiali sulle piane naturali (*belo, scrita, late, piza, roso, oso, inovation*).
- **Forme canoniche primarie**: `ver` (*avere*), `ez` (*essere*), `agua` (*acqua*), `purque` (*perché*) stabilite come forme ufficiali principali, con `aver`, `esser`, `aiga`, `perque` annotate come varianti secondarie.
- Rigenerati [`dizionario-solis.json`](04-lessico/dizionario/dizionario-solis.json), indici A–Z, [`report-normalizzazione.md`](04-lessico/dizionario/report-normalizzazione.md) e tutte le **11 sezioni** di [`04-lessico/dizionario/sezioni/`](04-lessico/dizionario/sezioni/README.md).

### Portale Web Integrale (`web/index.html`)
- Ricostruita da zero l'interfaccia [`web/index.html`](web/index.html) preservando la palette editoriale originale e integrando **tutto il contenuto di `solis/`** (Fonetica, 19 moduli di Grammatica, Sintassi, Dizionario interattivo con ricerca/filtri/flashcard sui **1140 lemmi**, Lessico & Idiomi, Storia & Varietà, Esercizi A2–B1, lettore completo dei **36 testi** del Corpus e Classici), completamente navigabile anche offline.
- Sincronizzati tutti i **110 PDF** in `solis pdf/`.

---

## [2.2.0] — Collana di Classici Famosi e Parafrasi in Solis (`08-corpus/classici/`) (2026-11-28)

- Creata la sezione [`08-corpus/classici/`](08-corpus/classici/README.md) con **8 riscritture letterarie + parafrasi semplici A2–B1** in **Solis Core v2.0** (Dante *Inferno I*, Leopardi *L'Infinito*, Manzoni *I Promessi Sposi*, Collodi *Pinocchio*, Machiavelli *Il Principe*, Esopo *La Cicala e la Formica*, Principi Diritti Umani con pronome neutro `zo`, Shakespeare *Amleto*).
- Aggiornati tutti gli indici (`08-corpus/README.md`, `README.md`, `STATO.md`) ed esportati tutti i **110 PDF** in `solis pdf/`.

---

## [2.1.1] — Eliminazione della cediglia (`ç → s`) (2026-11-28)

- Codificata la regola ortografica in [`CONVENZIONI.md`](CONVENZIONI.md) e [`01-fonetica/fonologia-e-ortografia.md`](01-fonetica/fonologia-e-ortografia.md): la lettera `ç` non esiste in Solis e viene sempre convertita in `s` (*glas, pres, fòrsa, plasa, comensar*).
- Convertite tutte le occorrenze residue in grammatica, lessico, dizionario canonico, 11 sezioni, corpus letterario, `web/index.html` e rigenerati i PDF in `solis pdf/`.

---

## [2.1.0] — Dizionario Canonico Solis Core v2.0 (`04-lessico/dizionario/`) (2026-11-28)

### Nuovo dizionario bidirezionale normalizzato
- Creata la cartella `04-lessico/dizionario/` con 5 artefatti: [`README.md`](04-lessico/dizionario/README.md), [`dizionario-solis-italiano.md`](04-lessico/dizionario/dizionario-solis-italiano.md) (A–Z), [`dizionario-italiano-solis.md`](04-lessico/dizionario/dizionario-italiano-solis.md) (A–Z), [`dizionario-solis.json`](04-lessico/dizionario/dizionario-solis.json) e [`report-normalizzazione.md`](04-lessico/dizionario/report-normalizzazione.md).
- Estratti e unificati **1133 lemmi canonici** da tutto il lessico del progetto (`dizionario-completo.md`, `campi-semantici.md`, moduli grammaticali e fonetici), corredati di categoria grammaticale, trascrizione IPA Core e note morfologiche.
- Applicate **81 normalizzazioni fonotattiche** (regole `-c` finale → `-k`/`-ico`, riduzione doppie con accento grave compensatorio `...V C V̀...`, suffisso `-tion`, divieto di cluster `C+r` finale nudo) con zero violazioni residue sui lemmi singoli.
- Suddivisi i **1133 lemmi** in **11 sezioni grammaticali** dedicate in `04-lessico/dizionario/sezioni/` (`01-sostantivi.md` … `11-interiezioni-e-onomatopee.md`).

---

## [2.0.0] — Convenzione editoriale, conversione PDF e ristrutturazione integrale in `solis/` (2026-11-28)

### Nuova architettura canonica (`solis/`)
- Creata la cartella unificata `solis/` con alberatura ordinata numericamente (`01-fonetica/` .. `08-corpus/`, `web/`), nomi file in *kebab-case* italiano senza spazi né accenti.
- Codificata la convenzione editoriale, strutturale e linguistica in [`CONVENZIONI.md`](CONVENZIONI.md) e la tracciabilità integrale in [`MAPPA-MIGRAZIONE.md`](MAPPA-MIGRAZIONE.md).

### Conversione e integrazione dei PDF
- Estratti e convertiti in Markdown pulito i contenuti di `lingua-solis (1).pdf` (21 pp.) e `le-solis-lessico-1.pdf` (16 pp., consolidando i tre PDF duplicati con identico SHA256).
- Creati nuovi moduli dedicati: `01-fonetica/onomatopee-e-suoni.md`, `02-grammatica/17-derivazione-e-radici.md`, `04-lessico/fraseologia-slang-e-idiomi.md`, `05-storia-e-cultura/mondo-e-cultura-solis.md`, `06-varieta/solis-fralis.md`, `06-varieta/solis-iberic.md`, `07-esercizi/esercizi-a2-b1.md`.
- Integrati nei moduli esistenti: dimostrativi a 3 gradi, pronomi combinati, verbi in `-RE`, doppio participio `vendu/vendut`, verbi "a doppia faccia", `rifar`, moltiplicativi/distributivi, periodo ipotetico a 4 tipi, dislocazioni sintattiche, lessici tematici estesi (animali, casa, cibi, istituzioni, tech, accessibilità).

### Correzioni di coerenza e qualità
- Eliminati i refusi cirillici (ex `orr[cirillico]il` → `oribil`; `entend[cirillico]`/`recomend[cirillico]` → latino `om`/`at`).
- Riordinato `02-grammatica/19-decisioni-codificate.md` (Decisioni 1–5 senza duplicati né esempi fuori posto).
- Riallineati gli esempi di `01-fonetica/fonologia-e-ortografia.md` alle regole v1.1.2–v1.1.6 (`je puod`, `-tion`).
- Unificato e deduplicato il dizionario (`04-lessico/dizionario-completo.md`: **784 voci** in **69 categorie**).
- Consolidato il corpus di **28 testi** in `08-corpus/` (rinominato `raccont-02-le-ultim-cafe.md`, escluso `.code-workspace`) e assorbite le cartelle vuote/stub (`nuovo-solo/`, `chicchere/`, `romanzi/`).

---

## [1.1.7] — Moduli di sintassi: proposizione e periodo (2026-05-26)

### Nuovi moduli HTML
- Creati `syntax/proposition.md` e `syntax/period.md`
- Copertura iniziale delle sezioni 4 e 5 dell'indice grammaticale modello
- Struttura coerente con i moduli esistenti: CSS inline, tabs locali, tabelle, blocchi `.rule`, `.note`, `.ex`

### Contenuti aggiunti
- **Sintassi della proposizione:** frase semplice, ordine SVO, frasi affermative/negative/interrogative/esclamative, predicato verbale e nominale, soggetto espresso/sottinteso/espletivo, attributo, apposizione, complemento oggetto, complementi indiretti, complementi predicativi
- **Sintassi del periodo:** definizione di periodo, coordinazione, asindeto/polisindeto, subordinate sostantive, relative, interrogative indirette, temporali, causali, finali, consecutive, concessive, condizionali, comparative, eccettuative, limitative, esclusive, discorso diretto e indiretto, concordanza dei tempi

### Documentazione aggiornata
- Aggiornati `README.md` e `STATUS.md` per includere la nuova cartella `syntax/`

### Estensione a fonologia e lessico teorico
- Creati `phonetics/phonology.md` e `lexicon/communication.md`
- **Fonologia e ortografia:** inventario grafemico, accento tonico, prosodia di frase, elisione, troncamento, punteggiatura, richiamo esplicito ad apocope dopo `je`, assenza di doppie e suffisso `-tion`
- **Comunicazione e lessico:** elementi della comunicazione, funzioni linguistiche, processi di formazione delle parole, relazioni semantiche, criteri lessicografici del dizionario Solis

## [1.1.6] — Regola 2 — formalizzazione posizione accento (2026-03-15)

### Regola precisa: dove cade l'accento compensatorio

**Formula:**
	...V CC V... → ...V C V̀...

L'accento grave cade sulla vocale immediatamente **successiva**
alla consonante ridotta (non su quella precedente).

**Dimostrazione su tutti i casi:**

| Etimologia     | Doppia | Riduzione | Accento su | Risultato   |
|--------------- |--------|-----------|------------|-------------|
| bello          | ll     | l         | o (dopo l) | belò        |
| commun         | mm     | m         | u (dopo m) | comùn       |
| errore         | rr     | r         | o (dopo r) | eròre       |
| intelligente   | ll     | l         | i (dopo l) | intelìgent  |
| differente     | ff     | f         | e (dopo f) | difèrent    |
| innovazione    | nn     | n         | o (dopo n) | inòvation   |
| scritta        | tt     | t         | a (dopo t) | scrità      |
| annunziar      | nn     | n         | u (dopo n) | anùnziar    |

**Motivazione fonetica:**
In italiano la doppia "copre" la sillaba precedente (vocale breve).
In Solis si elimina la doppia ma si marca la vocale seguente
con accento grave — spostando il segnale a destra invece che a sinistra.

## [1.1.5] — Regole fonotattiche: cluster finali, doppie, -tion (2026-03-15)

### Tre regole fonotattiche codificate

**Regola 1 — Nessun cluster C+r in posizione finale**
- Terminazioni C+r illecite: *podr* (nudo) → illecito.
- Valide: vocale+r → *amor*, *caminar*, *perder*, *ver*.
- I futuri sincopati esistono solo nelle forme flesse (*podré*, *podres*…),
	mai come forma isolata senza desinenza.
- *mesm* → **mesmo** (cluster -sm finale; ← PT mesmo)


**Regola 2 — Nessuna doppia consonante + accento grave compensatorio**
- La doppia diventa consonante singola; l'accento grave cade sulla vocale
	immediatamente successiva alla consonante ora singola.
- L'accento si aggiunge SOLO dove l'etimologia aveva una doppia.
- Esempi: *bello* → **belò** · *innovazione* → **inòvation**
	· *commun* → **comùn** · *annunziar* → **anùnziar**


**Regola 3 — Suffisso produttivo: -tion**
- Scritto *-tion*, pronunciato /sjon/ (come ES *-ción*).
- Sostituisce qualsiasi precedente uso di *-zion* nei sostantivi d'azione.
- Esempi: *inòvation*, *constrution*, *operation*, *investigation*

## [1.1.3] — Hotfix: revert wrong -c corrections (2026-03-15)
- kamp → camp (reverted: -mp ending, rule does not apply)
- pok → poc (reverted: core adverb, protected word)
- pek → pec (reverted: core adverb, protected word)
- No other wrong changes found
- lak→lak and porc→pork confirmed correct, kept

## [1.1.2] — Phonological rule: -c ending (2026-03-15)
### Nuova regola: nessuna parola Solis può terminare in -c
- Applicata la regola ufficiale: nessuna parola Solis può terminare in -c
	- Tutte le parole di 1–2 sillabe terminanti in -c → -k (eccetto eccezioni: muzik, kul, nuit)
	- Tutte le parole terminanti in -ic → -ico (eccetto eccezioni)
	- fresc/fresk eliminati e sostituiti da sorave (formale) e cul (slang)
	- Nuovi lemmi: sorave, cul
- Aggiornati e corretti:
	- dictionary.md (array ALL, badge, note, fresc/fresk eliminati, nuovi lemmi)
	- semantic-fields.md (tutte le tabelle)
	- index.html (paradigmi, tabelle)
	- grammar/comparatives.md, grammar/adverbs.md, grammar/numerals.md, grammar/reflexives.md, grammar/passive.md, grammar/decisions.md, grammar/aspect.md
	- STATUS.md
- Correzioni totali: 7
	- lak (lac), kamp (camp), pork (porc), pek (pec), pok (poc), sorave/cul (fresc/fresk)
- Nessuna traduzione o voce eliminata (eccetto fresc/fresk → sostituiti)
- Vedi file per dettagli

Tutte le modifiche significative al progetto Solis sono documentate in questo file.  
Formato: [Semantic Versioning](https://semver.org/). Ordine cronologico inverso.

---

## [1.1.1] — Apocope je-verbs (2026-03-15)
### Nuova regola: apocope dei verbi dopo "je"
- Applicata la regola ufficiale: dopo "je", i verbi perdono la vocale finale -a/-o/-e (solo 1ª sing.)
- Aggiornati paradigmi e tabelle in:
	- index.html (paradigmi regolari -AR: caminava→caminav, caminaré→caminar, camine→camin, camineria→caminari)
	- diachrony.md (je amaria→je amari)
- Correzioni totali: 5
- Nessuna traduzione o voce eliminata
- Vedi file per dettagli

## [1.1.0] — Lexicon merge and annotation (2026-03-15)
### Fusione lessico ufficiale (PDF) + esteso (progetto)
- Tutti i lemmi Solis sono stati unificati tra la fonte ufficiale (PDF, badge ⭐) e il lessico esteso del progetto (badge ·)
- In caso di conflitto, la forma PDF vince sempre (nessuna traduzione modificata, nessuna voce eliminata)
- Ogni lemma ora riporta badge e commento di provenienza: ⭐ = ufficiale, · = esteso
- Aggiornati: dictionary.md (array ALL), semantic-fields.md (tutte le tabelle)
- Correzioni fonologiche e annotazioni applicate ove necessario
 - Conteggio finale: 153 voci totali, di cui 120 ufficiali (⭐), 33 estese (·)
- Vedi file per dettagli e badge


## [1.0.1] — Phonological revision (2026-03-15)
### Correzioni fonologiche Solis
- scarps → scarpa (evita cluster finale, preferisce vocale finale)
- arbr → arbre (aggiunta vocale finale per fluidità)
- forquet → forqueta (aggiunta vocale finale per fluidità)
- cuilher → cuilhera (aggiunta vocale finale per fluidità)
- got → goto (aggiunta vocale finale per fluidità)

---

## [1.0.0] — 2025

### Prima versione pubblica

#### Grammatica — completato
- **Morfologia verbale regolare:** paradigmi completi per -AR, -ER, -IR su tutti i modi e tempi (presente, imperfetto, futuro, condizionale, congiuntivo presente e imperfetto)
- **Verbi irregolari:** tavole complete per 12 verbi fondamentali — *ez, aver, andar, venir, far, dir, estar, poder, voler, saber, tener, meter* — con tutti i tempi, forma composta, imperativo, note etimologiche e confronto pan-romanzo
- **Dittongazione accentuale:** regola e→ie / o→uo, lista produttiva (12 verbi e→ie, 12 verbi o→uo), eccezioni documentate, apofonia e→i come terzo pattern minore
- **Tempi composti:** passato prossimo (ver/ez), trapassato, futuro anteriore, condizionale passato — regola definitiva sull'ausiliare e sull'accordo della forma composta
- **Congiuntivo:** presente e imperfetto per tutte e tre le classi; linea Core italianizzante mediterranea documentata; irregolari aggiornati
- **Passiva:** sistema completo con *ez* (10 tempi) e con *se*; agente con *da/por*; regola definitiva sull'accordo della forma composta
- **Riflessivi e pronominali:** riflessivo proprio, reciproco, intransitivo pronominale, *se* passivante e impersonale
- **Aspetto verbale:** mappa completa — imminenza, inizio, progressivo, continuazione, fine; confronto con IT/ES/FR
- **Verbi modali:** *poder, voler, dever, tener que* + semi-modali (*saber, far, soler, osar, laissar*); modale + infinito passato
- **Comparativi e superlativi:** maggioranza/minoranza/uguaglianza; superlativo relativo e assoluto (*-isim*); irregolari latini (*meior, peior, maior, menor, superior, inferior*)
- **Avverbi:** sistema produttivo in *-ament*; avverbi di luogo, tempo, modo, grado; posizione nella frase
- **Numerali:** cardinali 0–miliardo, ordinali con suffisso *-esim*, frazionari, collettivi in *-ena*
- **Derivazione morfologica:** 9 prefissi produttivi (*re-, des-, in-/im-, pre-, sub-, super-, auto-, inter-, extra-*); 8 suffissi nominali; 5 suffissi aggettivali; tipi di composizione
- **Sintassi dell'accordo:** forma composta nei tempi composti, pronomi relativi completi, concordanza dei tempi nel discorso indiretto
- **Sistema nominale:** genere, numero, articoli determinativi e indeterminativi, preposizioni e contrazioni (*del, al*)
- **Pronomi:** sistema soggetto completo (incluso *zo* neutro), clitici OD/OI, ordine, relativi, riflessivi

#### Decisioni codificate
- **Condizionale:** *-aria/-eria/-iria* = Core standard (IT/ES/PT) · *-ev/-evs* = Solis Fralis esclusivo
- **Pronome neutro *zo*:** codificato come terza persona singolare neutra/non-binaria, simmetrico a *ez/za*
- **Accordo della forma composta:** invariabile nei tempi composti attivi e nella passiva (Core standard); obbligatorio solo in funzione aggettivale
- **ez vs estar:** distinzione facoltativa nel Core; raccomandata nello scritto formale; obbligatoria in Solis Iberic

#### Lessico
- Dizionario di 300+ voci con etimologia e traduzione italiano/inglese
- Organizzazione per campi semantici: saluti, cortesia, persone, famiglia, corpo, casa, natura, colori, cibo, emozioni, tecnologia, trasporti, sport, economia, politica, religione, arte, derivazione
- Modalità flashcard integrata
- Campi semantici dettagliati: corpo umano (con organi e parti del viso), casa, natura (paesaggio, animali, piante, meteo), tempo e calendario (giorni, mesi, stagioni)
- Regola esplicita per neologismi e calchi: radice latina/greca → calco interno → prestito adattato

#### Fonetica e prosodia
- Sistema dei 5 fonemi vocalici
- Consonanti speciali: J /j/, Z /ts/, G davanti a e/i /dʒ/, legatura vocalica
- Accento tonico: penultima sillaba per default; accento grafico per eccezioni
- Sandhi e fenomeni fonetici contestuali
- Adattamento dei prestiti alla fonologia Solis

#### Diacronia e filologia
- Linea del tempo: dal latino classico al proto-romanzo a Solis
- Evoluzione fonologica: perdita delle quantità vocaliche, consonanti finali, lenizione
- Evoluzione morfologica: perdita del sistema casuale, nascita dei tempi composti e dell'articolo
- Matrice delle scelte: fonte primaria per ogni fenomeno morfologico e fonologico
- Tavola comparativa di 20 lemmi fondamentali (LAT → IT/ES/FR/PT/CAT → Solis)
- Distanza lessicale rispetto alle sei lingue sorgente

#### Interfaccia web (`index.html`)
- Navigazione a sezioni: Grammatica, Verbi, Lessico, Fonetica, Storia
- Grammatica interattiva a schede: coniugazione, pronomi, articoli, comparativi, modali, numeri, avverbi, aspetto verbale, decisioni codificate
- Tavole dei verbi irregolari con navigazione per verbo
- Lessico con ricerca full-text, filtro per categoria, modalità tabella e flashcard
- Sezione fonetica con regole e IPA
- Sezione storia con timeline e tavola comparativa pan-romanza

---

## Decisioni aperte (da risolvere in v1.1)

- **Eventivo** — modo per azioni involontarie: marcatura `[Eventivo]` sul congiuntivo imperfetto vs paradigma autonomo; uso solo scritto formale vs anche orale
- **Grammatica Estesa v4** — documento unificato che incorpora tutti i supplementi prodotti

---

## Backlog

- Fonetica v2: sandhi avanzato, allofoni, prosodia del discorso, fonetica emotiva
- Grammatiche delle varietà regionali (Fralis, Iberic)
- Testi autentici in Solis (narrativa, poesia, prosa saggistica)
- Dizionario espanso (obiettivo: 1000+ voci)
- Audio pronuncia di riferimento
