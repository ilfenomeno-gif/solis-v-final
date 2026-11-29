# ✦ Solis — Lingua Romanza Pianificata (v3.0)

> *Solis est donat a tots ki aman las lengas romansas.*

**Solis** è una lingua romanza pianificata, progettata per essere naturale, fluida ed espressiva. Si fonda sul patrimonio lessicale e grammaticale di **italiano, spagnolo, francese, portoghese, catalano e occitano**, conservandone la vitalità organica — irregolarità storiche comprese — in una norma trasparente e immediatamente leggibile in tutta l'area romanza.

Questa cartella contiene i **sorgenti Markdown dell'edizione canonica v3.0**, il dizionario normalizzato diviso in 11 sezioni, la collana dei classici con parafrasi e il portale web integrale ([`web/index.html`](web/index.html)). I PDF originali sono tenuti separati in [`solis-pdf/`](solis-pdf/), così da distinguere chiaramente i documenti sorgente dalle relative edizioni PDF.

---

## Documenti di riferimento generale

| Documento | Scopo |
|---|---|
| [`CONVENZIONI.md`](CONVENZIONI.md) | Convenzione strutturale, editoriale e norma fonetico-grammaticale canonica **Solis Core v3.0** |
| [`STATO.md`](STATO.md) | Stato di avanzamento v3.0, metriche reali e decisioni ratificate |
| [`CHANGELOG.md`](CHANGELOG.md) | Storia completa delle versioni (`1.0.0` → `1.1.7` → `2.0.0`) |
| [`MAPPA-MIGRAZIONE.md`](MAPPA-MIGRAZIONE.md) | Corrispondenza 1-a-1 da tutti i file del workspace originale alla nuova struttura |

---

## Struttura completa del progetto (`solis/`)

```text
solis/
├── README.md                              — questo portale
├── CONVENZIONI.md                         — norma linguistica ed editoriale Solis v3.0
├── STATO.md                               — stato di avanzamento e copertura
├── CHANGELOG.md                           — storia delle decisioni e release
├── MAPPA-MIGRAZIONE.md                    — tracciamento dal workspace originario
│
├── 01-fonetica/                           — suoni, ortografia, consonanti, onomatopee
├── 02-grammatica/                         — 19 moduli (articoli → decisioni codificate)
├── 03-sintassi/                           — proposizione, complementi, periodo, ipotetico
├── 04-lessico/                            — dizionario canonico (1140 lemmi), campi semantici, slang, idiomi
├── 05-storia-e-cultura/                   — diacronia dal latino + mondo e cultura Solis
├── 06-varieta/                            — varietà regionali: Solis Fralis e Solis Iberic
├── 07-esercizi/                           — esercizi guidati A2 → B1 con soluzioni
├── 08-corpus/                             — 36 testi (dialoghi, fabule, fiabe, poesie, racconti, romanzi, classici e parafrasi)
└── web/                                   — portale web a 4 pilastri (index.html), voci neurali Kokoro-82M e audio-pack
```

### Indice navigabile delle sezioni

- **01 · Fonetica**: [Indice sezione](01-fonetica/README.md) · [Fonologia e ortografia](01-fonetica/fonologia-e-ortografia.md) · [Regole consonantiche](01-fonetica/regole-consonantiche.md) · [Onomatopee e suoni](01-fonetica/onomatopee-e-suoni.md)
- **02 · Grammatica**: [Indice completo (19 moduli)](02-grammatica/README.md) · [Articoli](02-grammatica/01-articoli.md) · [Verbi regolari](02-grammatica/07-verbi-regolari.md) · [Verbi irregolari](02-grammatica/08-verbi-irregolari.md) · [Dittongazione](02-grammatica/09-dittongazione.md) · [Derivazione e radici](02-grammatica/17-derivazione-e-radici.md) · [Decisioni codificate](02-grammatica/19-decisioni-codificate.md)
- **03 · Sintassi**: [Indice sezione](03-sintassi/README.md) · [Proposizione e complementi](03-sintassi/01-proposizione-e-complementi.md) · [Periodo e subordinate](03-sintassi/02-periodo-e-subordinate.md)
- **04 · Lessico**: [Indice sezione](04-lessico/README.md) · [Dizionario Canonico A–Z (1140 lemmi)](04-lessico/dizionario/README.md) · [Solis → Italiano](04-lessico/dizionario/dizionario-solis-italiano.md) · [Italiano → Solis](04-lessico/dizionario/dizionario-italiano-solis.md) · [Campi semantici](04-lessico/campi-semantici.md) · [Fraseologia, slang e idiomi](04-lessico/fraseologia-slang-e-idiomi.md)
- **05 · Storia e Cultura**: [Indice sezione](05-storia-e-cultura/README.md) · [Diacronia e filologia](05-storia-e-cultura/diacronia-e-filologia.md) · [Mondo e cultura Solis](05-storia-e-cultura/mondo-e-cultura-solis.md)
- **06 · Varietà**: [Indice sezione](06-varieta/README.md) · [Solis Fralis](06-varieta/solis-fralis.md) · [Solis Iberic](06-varieta/solis-iberic.md)
- **07 · Esercizi**: [Indice sezione](07-esercizi/README.md) · [Esercizi A2 → B1](07-esercizi/esercizi-a2-b1.md)
- **08 · Corpus**: [Indice completo (36 testi)](08-corpus/README.md) · [Classici e parafrasi](08-corpus/classici/README.md) · [Dialoghi colloquiali](08-corpus/dialoghi/colloquiali/README.md) · [Dialoghi formali](08-corpus/dialoghi/formali/README.md) · [SMS](08-corpus/dialoghi/sms/README.md) · [Fabule](08-corpus/testi/fabule/README.md) · [Fiabe](08-corpus/testi/fiabe/README.md) · [Poesia](08-corpus/testi/poesia/README.md) · [Racconti](08-corpus/testi/racconti/README.md) · [Romanzi](08-corpus/testi/romanzi/README.md)
- **Web**: [Portale web interattivo v3.1](web/index.html) · [Avvio con voci neurali Kokoro-82M](web/avvia_solis_voce.bat)

---

## Panoramica rapida di Solis Core

### Principi fondativi
1. **Naturalezza sopra la regolarità meccanica**: irregolarità storicamente radicate (*ez, andar, venir, far, dir, rifar*) convivono con paradigmi regolari trasparenti.
2. **Massima intercomprensione pan-romanza**: priorità alle forme riconoscibili in almeno tre lingue romanze, con occitano e catalano come cardine centrale.
3. **Fonotassi e accentazione (v3.0)**: niente `-c` finale (*lak, pork, muzik*), niente `ç` (`ç → s`), niente `C+r` finale nudo (*je puod*, non `*je podr`), nessuna doppia consonante con accento acuto/grave sulla **reale vocale tonica** (*erór, camìn, comùn, intelìgent*; piane naturali *belo, scrita, late, piza*), suffisso `-tion`, apocope alla 1ª sing. dopo *je* (*je camin*), e `z` come irregolarità fonetica immutabile.
4. **Forme canoniche primarie (v3.0)**: **`ver`** (*avere*), **`ez`** (*essere*), **`agua`** (*acqua*), **`purque`** (*perché*).

### Sintesi grammaticale essenziale
- **Articoli**: `le / la / los / las` · `un / una / unos / unas`
- **Plurale**: `-s` (*le libr → los librs*, *la femna → las femnas*)
- **Pronomi soggetto**: `je, te, ez / za / zo, noz, voz, lor` (`zo` = neutro/non-binario)
- **Verbi regolari**: `-AR` (*caminar → caminat*), `-ER` (*perder → perdut*), `-IR` (*partir → partit*)
- **Dittongazione a ferro di cavallo**: `e → ie` (*pierd / perdom*), `o → uo` (*puod / podom*)
- **Tempi composti**: `ver` (transitivi) / `ez` (moto e riflessivi) + forma composta **invariabile**
- **Condizionale Core**: `-aria / -eria / -iria` (mentre `-ev` è esclusivo di **Solis Fralis**)
- **Congiuntivo Core**: linea italianizzante mediterranea (*camine / perda / parta*; *caminasse / perdesse / partisse*)

---

## Come iniziare

1. Leggi [`CONVENZIONI.md`](CONVENZIONI.md) per avere la norma canonica v3.0 in un colpo d'occhio.
2. Apri [`web/index.html`](web/index.html) per il portale interattivo offline a 4 pilastri (oppure avvia [`web/avvia_solis_voce.bat`](web/avvia_solis_voce.bat) per attivare anche le 7 voci neurali live Kokoro-82M).
3. Segui il percorso progressivo: [`01-fonetica/`](01-fonetica/README.md) → [`02-grammatica/`](02-grammatica/README.md) → [`03-sintassi/`](03-sintassi/README.md) → [`04-lessico/`](04-lessico/README.md).
4. Mettiti alla prova con [`07-esercizi/esercizi-a2-b1.md`](07-esercizi/esercizi-a2-b1.md) e leggi i testi originali in [`08-corpus/`](08-corpus/README.md).
