# Convenzioni Editoriali e Norma Linguistica — Solis v3.0

> **Sezione:** Convenzioni e Norma Canonica | **Livello:** Riferimento Generale | **Stato:** `[Core]` | **Fonti:** `README.md`, `CHANGELOG.md` (v1.0.0–v1.1.7), `grammar/decisions.md`, `phonetics/phonology.md`, `phonetics/regole_fonetiche_definitive.md`, `lingua-solis (1).pdf`, `le-solis-lessico-1.pdf`

Questo documento definisce la **convenzione strutturale, editoriale e linguistica** adottata per la riorganizzazione integrale del progetto **Solis** nella cartella canonica [`solis/`](README.md).

---

## 1. Convenzione strutturale e di nomenclatura

Per garantire leggibilità, portabilità cross-platform (Windows/macOS/Linux/Git) e assenza di duplicati o cartelle vuote:

1. **Cartelle ordinate numericamente**: tutte le macro-aree della lingua usano prefissi a due cifre e nomi in italiano *kebab-case* (`01-fonetica/`, `02-grammatica/`, ..., `08-corpus/`, `web/`).
2. **Nomi file normalizzati**:
   - Solo caratteri ASCII minuscoli (`a-z`, `0-9`, `-`), estensione `.md` (o `.html` in `web/`).
   - Vietati spazi, maiuscole arbitrarie e lettere accentate nei percorsi dei file (es. `raccont-02-le-ultim-cafe.md`).
   - Ogni cartella contiene un file `README.md` con l'indice commentato e link relativi cliccabili ai documenti della sezione.
3. **Consolidamento delle fonti**:
   - I tre PDF identici (`le-solis-lessico-1.pdf`, `le-solis-lessico (1).pdf`, `le-solis-lessico (1) (1).pdf`) sono trattati come un'unica fonte lessicale/culturale.
   - Le cartelle vuote o stub del repository originario (`nuovo-solo/`, `chicchere/`, `romanzi/`) sono state assorbite nei moduli strutturati (`02-grammatica/`, `04-lessico/`, `08-corpus/`).
   - I file legacy (`archive/`) e i file di editor estranei (`.code-workspace`) sono esclusi dal flusso canonico e tracciati in [`MAPPA-MIGRAZIONE.md`](MAPPA-MIGRAZIONE.md).

---

## 2. Convenzione editoriale Markdown

Ogni documento normativo o descrittivo segue una struttura uniforme:

1. **Intestazione metadati** subito sotto il titolo `#`:
   ```markdown
   > **Sezione:** <Nome sezione> | **Livello:** <Base / Intermedio / Avanzato / Riferimento> | **Stato:** <Tag> | **Fonti:** <Elenco fonti>
   ```
2. **Tag di stato canonici**:
   - `[Core]` — Norma standard ufficiale del Solis.
   - `[PDF-Integrato]` — Contenuto recuperato, ripulito e armonizzato dai documenti PDF originali.
   - `[Proposta]` — Ipotesi o regola sperimentale in attesa di ratifica definitiva (es. riforma di `z`, Tempo Assoluto).
   - `[Fralis]` — Tratto specifico della varietà francofona **Solis Fralis**.
   - `[Iberic]` — Tratto specifico della varietà iberica **Solis Iberic**.
3. **Esempi bilingue standard**:
   - Nei paragrafi o elenchi:
     - **Solis:** *frase in Solis* — **IT:** *traduzione italiana* (eventuale nota).
   - Nelle tabelle comparative: intestazioni esplicite (`Solis`, `Italiano`, `Note / Etimologia`).
4. **Pulizia tipografica**:
   - Vietate più di 2 righe vuote consecutive.
   - Vietati caratteri spurii di estrazione PDF (`/g...`, apice `^3` usato al posto della freccia `→`, `9` usato come apostrofo) o sostituzioni cirilliche accidentali (`om`, `at`, `ib` in caratteri cirillici).

---

## 3. Norma fonetico-ortografica canonica (Solis Core v3.0)

Questa sezione consolida tutte le regole approvate fino alla v1.1.7 in un'unica specifica non contraddittoria:

| Principio | Regola Core `[Core]` | Esempi validi | Forme deprecate / vietate |
|---|---|---|---|
| **Vocali** | 5 vocali piene: `a` `/a/`, `e` `/e/~/ɛ/`, `i` `/i/`, `o` `/o/~/ɔ/`, `u` `/u/` | *pan, vent, vida, sol, luna* | riduzioni vocaliche opache |
| **Consonanti palatali** | `c + e/i` = `/tʃ/`, `g + e/i` = `/dʒ/`; `c/g + a/o/u` = `/k/`, `/g/`; `ch/gh + e/i` = `/k/`, `/g/` | *cena, gent, casa, gato, che* | — |
| **Semivocale `j` e `qu`** | `j` = `/j/` (in *Fralis* `/ʒ/`); `que` = `/ke/`, `qui` = `/kwi/`, `qua/quo` = `/kw.../` | *je, jorn, que, quatro* | — |
| **Lettera `z` (irregolarità immutabile v3.0)** | La doppia realizzazione della `z` (affricata `/ts/` di base + esiti sibilanti `/s/~/z/` contestuali) è codificata come **irregolarità storica immutabile** di Solis | *zo, azur, zona, graz* | — |
| **Divieto di `-c` finale (v1.1.2–1.1.3)** | Nessuna parola Solis termina in `-c`: monosillabi/bisillabi `-c` → `-k`; `-ic` → `-ico`; eccezioni protette: *poc, pec, camp* | *lak, pork, muzik, kul* | *lac, porc, fresc, fresk* (sostituiti da *sorave* / *cul*) |
| **Assenza della cediglia (`ç → s`)** | La lettera `ç` non esiste in Solis e viene sempre sostituita da `s` | *glas, pres, fòrsa, plasa, comensar* | *glaç, preç, fòrça, plaça* |
| **Divieto cluster `C+r` finale (v1.1.5)** | Vietato `C+r` nudo in fine parola; valido `V+r` (*amor, caminar, ver*). I futuri sincopati esistono solo con desinenza (*podré*) | *je puod, mismo/mesmo, arbre, scarpa* | *je podr, arbr, scarps, mesm* |
| **Nessuna doppia + accento fonetico reale (v3.0)** | Le doppie consonanti restano eliminate; l'accento grafico (acuto o grave) segue l'**accento tonico reale** (cadente), senza spostare artificialmente l'accento su finali atone | *erór, camìn, comùn, intelìgent, scafàl, belo, scrita, late, piza, inovation* | *bello, commun, eròre, belò, scrità, latè, pizà* |
| **Suffisso colto `-tion` (v1.1.5)** | Scritto `-tion`, pronunciato `/sjon/` (sostituisce precedenti `-zion`/`-cion` nei nomi d'azione) | *inòvation, nation, information, comunication* | *innovazion, nacion, informazion* |
| **Apocope dopo `je` (v1.1.1)** | Alla 1ª persona singolare dopo `je`, cade la vocale finale (`-a/-o/-e`), ove non violi la regola `C+r` | *je camin, je caminav, je caminar, je puod* | *je camino, je caminava, je podr* |
| **Accento grafico generale** | Penultima sillaba per default; accento acuto/grave (á/à, é/è, í/ì, ó/ò, ú/ù) sulle parole con reale caduta tonica diversa | *caminár, canción, erór, camìn, cafè* | — |

---

## 4. Norma grammaticale canonica (Solis Core v3.0)

1. **Articoli**: `le / la / los / las` (determinativi); `un / una / uns / unas` (indeterminativi). Preposizioni articolate: `del, al` (e forme estese `de los, a las`).
2. **Plurali**: regola generale `-s` (*libr → librs*, *femna → femnas*). Nota storica PDF su nomi in `-zò/-zà` documentata in [`02-grammatica/02-nomi.md`](02-grammatica/02-nomi.md).
3. **Pronome neutro `zo`**: terza persona singolare neutra/non-binaria simmetrica a `ez` (m.) e `za` (f.), con clitici condivisi `lo / li` e accordo base non marcato.
4. **Sistema verbale del Core**:
   - Tre classi regolari: `-AR` (*caminar*), `-ER` (*perder*), `-IR` (*partir*).
   - **Condizionale Core**: `-aria / -eria / -iria` (mentre `-ev / -evs` è esclusivo di `[Fralis]`).
   - **Congiuntivo Core**: linea italianizzante mediterranea (*camine / perda / parta*; *caminasse / perdesse / partisse*).
   - **Tempi composti**: ausiliari **`ver`** (forma canonica v3.0 per *avere*, con variante etimologica `aver`) per transitivi e la maggior parte degli intransitivi, ed **`ez`** (forma canonica v3.0 per *essere*) per verbi di moto/stato; **forma composta invariabile** nei tempi composti attivi e nella passiva Core (accorda solo in funzione aggettivale/resultativa).
   - **Assenza di passato remoto e trapassato remoto** nel Core standard (coperti da passato prossimo e trapassato prossimo).
5. **`ez` vs `estar`**: facoltativo nel parlato Core (`ez` copre tutto); `estar` raccomandato nello scritto formale per stato transitorio e posizione fisica; obbligatorio in `[Iberic]`.
6. **Forme canoniche uniche v3.0**: **`ver`** (*avere*, var. *aver*), **`ez`** (*essere*, var. *esser*), **`agua`** (*acqua*, var. *aiga*), **`purque`** (*perché*, var. *perque*).
7. **Modo `[Eventivo]`**: espresso mediante congiuntivo imperfetto + marcatura esplicita `[Eventivo]` solo nello scritto formale/letterario per azioni involontarie o inattese.

---

## 5. Criteri di risoluzione dei conflitti tra fonti

Quando i file storici del repository o i PDF presentano varianti divergenti:
- **Priorità 1**: Decisioni esplicite in [`CHANGELOG.md`](CHANGELOG.md) (v1.1.1–v1.1.7) e [`02-grammatica/19-decisioni-codificate.md`](02-grammatica/19-decisioni-codificate.md).
- **Priorità 2**: Moduli Markdown attivi (`01-fonetica/`..`05-storia-e-cultura/`).
- **Priorità 3**: Contenuti dei PDF (`lingua-solis (1).pdf` e `le-solis-lessico-1.pdf`), integrati come arricchimento con tag `[PDF-Integrato]` o `[Proposta]` quando introducono paradigmi alternativi (es. desinenze `-RE`, Tempo Assoluto Solisiano, regola `z`).
- **Priorità 4**: Dati storici in `web/index.html` (es. 637 voci lessicali), preservati nel dizionario completo con annotazione di provenienza.
