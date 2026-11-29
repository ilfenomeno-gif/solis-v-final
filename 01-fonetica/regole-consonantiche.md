# Regole Consonantiche (s, z, c, g, q/qu, k)

> **Sezione:** Fonetica | **Livello:** Riferimento | **Stato:** `[Core]` + `[Proposta]` | **Fonti:** `phonetics/regole_fonetiche_definitive.md`, `CHANGELOG.md`

Questo documento raccoglie in formato `.md` una proposta organica di regole fonetiche per Solis, con attenzione speciale a `s`, `z`, `c`, `g`, `q/qu/que` e `k`.

## Nota di coerenza v3.0 — Irregolarità immutabile della lettera `z`

In **Solis Core v3.0**, la doppia natura fonetica della lettera `z` (valore di base `/ts/` con esiti sibilanti `/s/~/z/` nei contesti ereditati o intervocalici) è ratificata come **irregolarità storica immutabile** e tratto identitario della lingua, proprio come le irregolarità naturali delle lingue romanze. Le due descrizioni qui raccolte documentano quindi la compresenza dei due registri di pronuncia della `z` in Solis.

## 1. La lettera S

### Regola generale

La lettera `s` ha due realizzazioni fonetiche:

- `/s/` sorda
- `/z/` sonora

La `s` si sonorizza e diventa `/z/` solo tra due vocali nelle parole native di Solis. In tutti gli altri casi resta sorda `/s/`.

| Contesto | Suono | IPA | Esempio Solis | Confronto italiano |
|---|---|---|---|---|
| `s` iniziale di parola seguita da vocale | sorda | `/s/` | `sale`, `sera`, `sole` | come in `sale` |
| `s` dopo consonante | sorda | `/s/` | `pensar`, `verso`, `fals` | come in `pensare` |
| `s` tra due vocali | sonora | `/z/` | `casa`, `rosa`, `pesar` | come in `rosa` |
| `s` finale di parola | sorda | `/s/` | `caminas`, `librs`, `plus` | s finale sorda |
| `ss` | sorda lunga | `/ss/` | `passar`, `ossa` | come in `passare` |

### Formula riassuntiva

`V + s + V -> /z/`

Altrove: `s -> /s/`

## 2. La lettera Z

### Proposta di sistema

Secondo questa proposta, la `z` ha lo stesso comportamento fonetico della `s` italiana sonora o sorda, e non quello di `/ts/` gia presente nel Core attuale.

| Contesto | Suono | IPA | Esempio Solis | Nota |
|---|---|---|---|---|
| `z` iniziale di parola | sorda | `/s/` | `zona`, `zelo`, `zero` | come `s` sorda |
| `z` tra due vocali | sonora | `/z/` | `azur`, `pozar`, `rizoma` | come in `rosa` |
| `z` dopo consonante | sorda | `/s/` | `manza`, `forza` | sorda |
| `z` finale di parola | sorda | `/s/` | `graz`, `voz`, `pez` | finale sorda |
| `zz` | affricata intensa | `/tts/` | `pizza`, `razzion` | solo dove davvero voluta |

### Nota decisiva

Se questa proposta viene accettata, `z` non e' piu la lettera dedicata a `/ts/` nel Core. In quel caso bisogna aggiornare di conseguenza:

- [fonologia-e-ortografia.md](fonologia-e-ortografia.md)
- [CHANGELOG.md](../CHANGELOG.md)
- eventuali esempi lessicali che oggi presuppongono `z = /ts/`

### Alternativa conservativa

Se si vuole mantenere la coerenza col Core attuale, l'alternativa piu solida e':

- `z = /ts/` come regola standard
- `s = /s/` o `/z/` per la sibilante semplice

In termini di stabilita' del progetto, questa resta la scelta meno distruttiva.

## 3. La lettera C

La lettera `c` segue il modello italiano classico.

| Contesto | Suono | IPA | Esempio |
|---|---|---|---|
| `c` + `a`, `o`, `u`, consonante | dura | `/k/` | `casa`, `cosa`, `cuna`, `clau` |
| `c` + `e`, `i` | dolce | `/tʃ/` | `cena`, `cibo`, `facil` |
| `ch` + `e`, `i` | dura | `/k/` | `che`, `chi` |

### Regola riassuntiva

- davanti a `e/i`: `c -> /tʃ/`
- altrove: `c -> /k/`
- `ch` serve a conservare il valore duro davanti a `e/i`

## 4. La lettera G

La lettera `g` segue una distribuzione parallela a quella di `c`.

| Contesto | Suono | IPA | Esempio |
|---|---|---|---|
| `g` + `a`, `o`, `u`, consonante | dura | `/g/` | `gatto`, `gola`, `grande` |
| `g` + `e`, `i` | dolce | `/dʒ/` | `gelo`, `gino`, `gent` |
| `gh` + `e`, `i` | dura | `/g/` | `ghe`, `ghi` |

### Regola riassuntiva

- davanti a `e/i`: `g -> /dʒ/`
- altrove: `g -> /g/`
- `gh` conserva il valore duro davanti a `e/i`

## 5. La lettera Q e la sequenza QU

### Principio generale

La sequenza `qu` ha due comportamenti distinti:

- in `que`, la `u` e' muta e la parola si pronuncia `/ke/`
- davanti ad altra vocale, `qu` si pronuncia `/kw/`

| Sequenza | Suono | IPA | Esempio | Nota |
|---|---|---|---|---|
| `que` | `che` | `/ke/` | `que` | congiunzione, `u` muta |
| `qui` | `qui` | `/kwi/` | `qui` | `u` semivocalica |
| `qua`, `quo`, `qua-`, `quo-` | labiovelare | `/kw/` | `quale`, `quota`, `quatro` | comportamento regolare |

### Regola pratica

- `que = /ke/`
- `qui = /kwi/`
- `qua/quo/qu + altra vocale = /kw.../`

Questa e' una convenzione grafico-fonetica utile per mantenere la leggibilita' romanza della forma `que`, gia molto centrale nella grammatica di Solis.

## 6. La lettera K

### Funzione in Solis

La lettera `k` non appartiene alla grafia romanza nativa classica, ma in Solis e' stata introdotta per ragioni ortografiche precise, soprattutto dopo la decisione del changelog `1.1.2`.

I suoi usi principali sono:

- parole brevi che non possono terminare in `-c`
- alcuni prestiti adattati
- alcune forme stabilizzate per evitare ambiguita' grafiche

| Contesto | Suono | IPA | Esempio | Nota |
|---|---|---|---|---|
| `k` in parole native adattate | duro | `/k/` | `lak`, `pok`, `pork` | sostituisce `-c` finale |
| `k` in prestiti | duro | `/k/` | `muzik` | adattamento ortografico |

### Regola definitiva

La `k` ha un solo valore fonetico:

- `k = /k/`

Non ha due suoni. Se in una formulazione precedente si e' detto che la `k` ha due suoni, la lettura corretta e' un'altra:

- e' la lettera `c` ad avere due valori, `/k/` e `/tʃ/`
- la lettera `k` serve invece proprio a eliminare questa ambiguita' in alcuni contesti specifici

## 7. Tabella riassuntiva

| Lettera | Suono o suoni | Regola di distribuzione |
|---|---|---|
| `s` | `/s/`, `/z/` | sonora solo tra vocali; sorda altrove |
| `z` | `/ts/` + `/s/`, `/z/` | **Irregolarità immutabile v3.0**: valore di base `/ts/` con esiti sibilanti contestuali |
| `c` | `/k/`, `/tʃ/` | davanti a `e/i` dolce; altrove dura |
| `g` | `/g/`, `/dʒ/` | davanti a `e/i` dolce; altrove dura |
| `q` / `qu` | `/k/`, `/kw/` | `que = /ke/`; `qu` davanti ad altra vocale = `/kw/` |
| `k` | `/k/` | sempre dura |

## 8. Norma consolidata (v3.0)

Con **Solis Core v3.0**:

1. `s` mantiene l'opposizione contestuale `/s/ ~ /z/` tra vocali;
2. `c` e `g` seguono la distribuzione palatale davanti a `e/i` e velare altrove;
3. `que = /ke/` e `qu + altra vocale = /kw/`;
4. `k = /k/` sempre;
5. `z` conserva la propria **irregolarità storica immutabile** (`/ts/` di base + esiti sibilanti `/s/~/z/` nei contesti ereditati), riconosciuta come tratto identitario del Solis.