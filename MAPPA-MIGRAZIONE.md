# Mappa di Migrazione del Workspace Originale (`→ solis/`)

> **Sezione:** Root | **Livello:** Tracciabilità | **Stato:** `[Core]` | **Fonti:** Intero workspace originale (`novus-solis-main/` + PDF root)

Questa mappa documenta la corrispondenza **1-a-1** tra tutti i file presenti nel workspace originario (lasciati intatti per sicurezza) e la loro destinazione canonica nella nuova cartella [`solis/`](README.md).

---

## 1. Documenti PDF nella root del workspace

| Origine | Stato / Hash | Destinazione in `solis/` |
|---|---|---|
| `le-solis-lessico-1.pdf` (16 pp.) | Fonte attiva (SHA256 `93678505...`) | Convertito e distribuito in `04-lessico/campi-semantici.md`, `04-lessico/fraseologia-slang-e-idiomi.md`, `04-lessico/comunicazione-e-lessicologia.md`, `04-lessico/dizionario-completo.md`, `05-storia-e-cultura/mondo-e-cultura-solis.md`, `01-fonetica/onomatopee-e-suoni.md`, `02-grammatica/17-derivazione-e-radici.md`, `07-esercizi/esercizi-a2-b1.md` |
| `le-solis-lessico (1).pdf` | Duplicato binario esatto (`93678505...`) | Consolidato (stesso contenuto di `le-solis-lessico-1.pdf`) |
| `le-solis-lessico (1) (1).pdf` | Duplicato binario esatto (`93678505...`) | Consolidato (stesso contenuto di `le-solis-lessico-1.pdf`) |
| `lingua-solis (1).pdf` (21 pp.) | Fonte attiva (SHA256 `EF279FF7...`) | Convertito e distribuito in `01-fonetica/fonologia-e-ortografia.md`, `01-fonetica/onomatopee-e-suoni.md`, `02-grammatica/01..04, 07..08, 11..12, 16..18`, `03-sintassi/01..02`, `06-varieta/solis-fralis.md`, `07-esercizi/esercizi-a2-b1.md` |

---

## 2. File di root e portale web (`novus-solis-main/solis root/`)

| Origine | Destinazione in `solis/` | Azione eseguita |
|---|---|---|
| `novus-solis-main/README.md`, `.gitignore` | Non migrati nella lingua | Metadati minimali del repo Git originale |
| `solis root/README.md` | `README.md` | Rifatto con indice aggiornato v2.0 e link cliccabili |
| `solis root/STATUS.md` | `STATO.md` | Aggiornato con statistiche e avanzamento v2.0 |
| `solis root/CHANGELOG.md` | `CHANGELOG.md` | Preservato v1.0.0–v1.1.7 + aggiunta release v2.0.0 |
| `solis root/index.html` | `web/index.html` + `04-lessico/dizionario-completo.md` | Estratte 637 voci `LEX`; copiato portale in `web/` con fix cirillici |

---

## 3. Moduli di Fonetica, Sintassi, Lessico e Storia

| Origine (`solis root/...`) | Destinazione in `solis/` | Azione eseguita |
|---|---|---|
| `phonetics/phonology.md` | `01-fonetica/fonologia-e-ortografia.md` | Normalizzato + fix `je puod` / `-tion` + integrazioni PDF |
| `phonetics/regole_fonetiche_definitive.md` | `01-fonetica/regole-consonantiche.md` | Normalizzato + link aggiornati |
| `phonetics/Nuovo Documento di testo.md` | Assorbito in `02-grammatica/17-derivazione-e-radici.md` | Duplicato identico di `nuovo-solo/radici_pure.md` |
| `syntax/proposition.md` | `03-sintassi/01-proposizione-e-complementi.md` | Normalizzato + dislocazioni e legatura da PDF |
| `syntax/period.md` | `03-sintassi/02-periodo-e-subordinate.md` | Normalizzato + periodo ipotetico a 4 tipi da PDF |
| `lexicon/dictionary.md` | `04-lessico/dizionario-completo.md` | Fuso con `LEX` (637) + lemmi PDF (tot. 784 voci); fix `oribil` |
| `lexicon/semantic-fields.md` | `04-lessico/campi-semantici.md` | Esteso con animali, casa, cibi, istituzioni, tech, accessibilità PDF |
| `lexicon/communication.md` | `04-lessico/comunicazione-e-lessicologia.md` | Normalizzato + prestiti digitali adattati da PDF |
| `lexicon/texts-skills.md` | `04-lessico/testi-e-abilita.md` | Normalizzato |
| `history/diachrony.md` | `05-storia-e-cultura/diacronia-e-filologia.md` | Normalizzato + pulizia formattazione |

---

## 4. Moduli Grammaticali (`solis root/grammar/`)

| Origine | Destinazione in `solis/02-grammatica/` |
|---|---|
| `articles.md` | `01-articoli.md` (+ nota preposizioni articolate) |
| `nouns.md` | `02-nomi.md` (+ casi speciali plurale/genere/alterati) |
| `adjectives.md` | `03-aggettivi.md` (+ suffissi produttivi) |
| `pronouns.md` | `04-pronomi.md` (+ dimostrativi 3 gradi, combinati, relativi) |
| `prepositions.md` | `05-preposizioni.md` |
| `conjunctions.md` | `06-congiunzioni.md` |
| `verbs-regular.md` | `07-verbi-regolari.md` (+ forme non finite, `-RE`, `vendu/vendut`) |
| `verbs-irregular.md` | `08-verbi-irregolari.md` (+ `rifar`, verbi "a doppia faccia", `casaler/sgarrar/schater`) |
| `diphthongs.md` | `09-dittongazione.md` (fix cirillici su `om`/`at`) |
| `modals.md` | `10-modali.md` |
| `aspect.md` | `11-aspetto-verbale.md` (+ nota sperimentale `Absolutif`/`Existif`) |
| `passive.md` | `12-passiva.md` (+ forme impersonali e diatesi media) |
| `reflexives.md` | `13-riflessivi.md` |
| `comparatives.md` | `14-comparativi-e-superlativi.md` |
| `adverbs.md` | `15-avverbi.md` |
| `numerals.md` | `16-numerali.md` (+ moltiplicativi/distributivi) |
| `grammatica-viva.md` | `18-grammatica-viva.md` (+ registri e particelle modali) |
| `decisions.md` | `19-decisioni-codificate.md` (riordinato in Decisioni 1–5) |

---

## 5. Corpus Letterario e Dialogico (`solis root/romanzi e chiccere/`)

| Origine | Destinazione in `solis/08-corpus/` | Note |
|---|---|---|
| `dialoghi/dialoghi-colloquiali/*` (2 testi + README) | `dialoghi/colloquiali/` | Normalizzati con header e link |
| `dialoghi/dialoghi-formali/*` (2 testi + README) | `dialoghi/formali/` | Normalizzati con header e link |
| `dialoghi/sms/*` (5 testi + README) | `dialoghi/sms/` | Normalizzati con header e link |
| `testi/fabule/*` (3 testi + README) | `testi/fabule/` | Normalizzati con header e link |
| `testi/fiabe/*` (3 testi + README) | `testi/fiabe/` | Normalizzati con header e link |
| `testi/poesia/*` (5 testi + README) | `testi/poesia/` | Escluso `novus-solis-main.code-workspace` |
| `testi/racconti/*` (4 testi + README) | `testi/racconti/` | Rinominato `raccont-02-le-ultim-cafè.md` → `raccont-02-le-ultim-cafe.md` |
| `testi/romanzi/*` (4 testi + README) | `testi/romanzi/` | Normalizzati con header e link |

---

## 6. Cartelle Stub e Legacy Consolidate

| Origine | Stato | Destinazione / Motivo |
|---|---|---|
| `nuovo-solo/dizionario_metafore_idiomi.md` | Stub (194 B) | Sostituito da `04-lessico/fraseologia-slang-e-idiomi.md` |
| `nuovo-solo/esempi_conversazione.md` | Stub (175 B) | Sostituito da `04-lessico/testi-e-abilita.md` e `08-corpus/dialoghi/` |
| `nuovo-solo/grammatica_viva.md` | Stub (201 B) | Sostituito da `02-grammatica/18-grammatica-viva.md` |
| `nuovo-solo/guida_irregolarita.md` | Stub (186 B) | Sostituito da `02-grammatica/08-verbi-irregolari.md` |
| `nuovo-solo/radici_pure.md` | Stub (143 B) | Sostituito da `02-grammatica/17-derivazione-e-radici.md` |
| `chicchere/dialoghi/*` (3 file) | Stub (7–24 B) | Assorbiti in `08-corpus/dialoghi/` |
| `romanzi/testi/*` (5 file) | Stub (9–12 B) | Assorbiti in `08-corpus/testi/` |
| `archive/legacy-html/*` (13 HTML) | Legacy | Superati dai moduli Markdown; non replicati in `solis/` |
| `archive/legacy-source/index.md` | Legacy (HTML) | Copia storica di `index.html`; sostituita da `web/index.html` |
