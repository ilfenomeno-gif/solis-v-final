# Fonologia e Ortografia

> **Sezione:** Fonetica | **Livello:** Base | **Stato:** `[Core]` + `[PDF-Integrato]` | **Fonti:** `phonetics/phonology.md`, `CHANGELOG.md` (1.1.1–1.1.6), `lingua-solis (1).pdf`

## Suons e letras

### Sistema fonologic de base

Formula: 5 vocales + consonants romanze transparents

Solis mira a una lettura stabile: in linea generale si pronuncia come si scrive, con poche convenzioni speciali già codificate nel Core.

### Vocales

| Grafema | Valore | Esempio Solis | IT |
| --- | --- | --- | --- |
| a | /a/ | **pan** | pane |
| e | /e ~ e aperta contestuale/ | **vent** | vento |
| i | /i/ | **vida** | vita |
| o | /o ~ o aperta contestuale/ | **sol** | sole |
| u | /u/ | **luna** | luna |

Nota: Le opposizioni di apertura non sono segnate sistematicamente in grafia. L'accento grafico serve soprattutto a marcare la sillaba tonica non regolare e gli effetti compensatori già codificati.

### Consonants e grafemas special

| Grafema | Valore base | Esempio | Nota |
| --- | --- | --- | --- |
| c + a/o/u | /k/ | casa | come IT/ES |
| c + e/i | /tʃ/ | cena, citat | come IT *cena* |
| g + a/o/u | /g/ | gato | velare |
| g + e/i | /dʒ/ | gent, gir | come IT *gente* |
| j | /j/ | je, jorn | semivocale palatale |
| z | /ts/ | zo, razion | come IT *pizza* |
| x | /ks/ o /gz/ contestuale | text, exam | valore latino-internazionale |
| ll | non distintivo | assente nel Core | nessuna doppia fonologica |

## Ortografia

### Ortografia de Solis

Formula: una letra = una forma stabile, con ecceziuns limitades

L'ortografia evita ridondanze inutili e conserva solo ciò che aiuta leggibilità, etimologia o distinzione grammaticale.

### Principi ortografici

| Principio | Regola | Esempio Solis | IT |
| --- | --- | --- | --- |
| doppie e accento tonico | assenza di doppie; accento sulla reale vocale tonica | belo, erór, comùn, intelìgent | bello, errore, comune, intelligente |
| dittongazione | e → ie, o → uo sotto accento radicale | pierd, truova | perdo, trova |
| suffisso colto | -tion | nation, tradition | nazione, tradizione |
| plurale | -s finale | librs, femnas | libri, donne |
| apocope dopo je | caduta della vocale finale alla 1a sing. | je camin, je ver, je puod | io cammino, io ho, io posso |

### Sequenze frequenti

- Solis: **que, qui, gui** mantien la leggibilitat romanze.
 IT: Le sequenze *que, qui, gui* mantengono leggibilità romanza.

- Solis: **tion** final resta pien e stabil: **information, comunication**.
 IT: Il suffisso *-tion* resta pieno e stabile: informazione, comunicazione.

Nota: L'ortografia non reintroduce doppie italiane né riduzioni francesi opache. Le grafie colte restano accettate quando aumentano trasparenza panromanza.

## Accento e prosodia

### Accento tonic

| Schema | Esito | Esempio | IT |
| --- | --- | --- | --- |
| regola generale | penultima sillaba | ca**mi**na, na**tion** | camina, nazione |
| eccezione marcata | accento grafico | camin**ár**, canci**ón** | camminare, canzone |
| compensazione | accento per perdita di doppia | bel**ò**, intel**ì**gent | bello, intelligente |

### Prosodia de frase

- Solis: La frase declarativa descend a la fin: **Je veni ora.**
 IT: La frase dichiarativa scende alla fine.

- Solis: La interrogativa total monta sul nuclè final: **Te veni ora?**
 IT: L'interrogativa totale sale sul nucleo finale.

- Solis: La enumerazion usa pause breves: **pan, vin, fruta e sal**.
 IT: L'enumerazione usa pause brevi e regolari.

Nota: In lettura sorvegliata, Solis evita forti riduzioni vocaliche. La prosodia ideale resta sillabica e regolare, piu vicina a IT/ES/CAT che al francese moderno.

## Elision, troncament, puntuazion

### Elision e legatura vocalic

| Fenomeno | Uso | Esempio | IT |
| --- | --- | --- | --- |
| legatura | unione grafica facoltativa per evitare iato forte | le-om, je-ez | l'uomo, io sono |
| elision limitata | soprattutto in stile rapido o poetico | l'ora, d'altr | l'ora, d'altro |
| troncamento lessicale | forme cristallizzate o alta frequenza | gran jorn, bon om | gran giorno, buon uomo |

Nota: Il Core preferisce grafie piene e leggibili. Elisione e troncamento sono ammessi quando non oscurano la forma base e quando la tradizione romanza li rende immediatamente riconoscibili.

### Apocope dopo je

- Solis: **Je parl**, **je ver**, **je part**.
 IT: Io parlo, ho, parto. — dopo *je* cade la vocale finale della 1a singolare, come già codificato nel progetto.

### Puntuazion

| Segno | Funzione | Esempio Solis |
| --- | --- | --- |
| , | separa incisi, subordinate iniziali, enumerazioni | Cuand le sol leva, noz partom. |
| : | introduce spiegazione o discorso diretto | Ez diz: «Noz vencem». |
| ; | lega due membri fortemente correlati | Le plan ez clar; l'execuzion manca. |
| ? | interrogazione | Dov vas te? |
| ! | esclamazione | Que jorn splendid! |

---

## Integrazioni fonetiche e ortografiche (v1.1.2–v1.1.6 e PDF) `[Core]` `[PDF-Integrato]`

### Regole fonotattiche codificate (v1.1.2–v1.1.6)
1. **Divieto di `-c` finale**: nessuna parola Solis termina in `-c`. Monosillabi/bisillabi passano a `-k` (*lak, pork, muzik, kul*), gli aggettivi in `-ic` passano a `-ico` (eccezioni protette: *poc, pec, camp*). *fresc/fresk* sono sostituiti da *sorave* (formale) e *cul* (slang).
2. **Divieto di cluster `C+r` finale nudo**: forme come *je podr* sono illecite; valido solo `V+r` (*amor, caminar, ver*). *mesm* → *mesmo/mismo*.
3. **Eliminazione delle doppie e accento fonetico reale (v3.0)**: le consonanti doppie vengono ridotte a consonante singola e l'accento grafico (acuto `á, é, í, ó, ú` o grave `à, è, ì, ò, ù`) cade **sulla reale vocale tonica**, seguendo fedelmente la pronuncia naturale (*erór, camìn, comùn, intelìgent, difèrent, scafàl*), senza spostare l'accento su finali atone nelle parole piane (*belo, scrita, late, piza, inovation*).
4. **Suffisso `-tion`**: scritto `-tion`, pronunciato `/sjon/` (*inovation, nation, information, comunication*).
5. **Assenza della cediglia (`ç → s`)**: in Solis la lettera `ç` non esiste e si scrive sempre `s` (*glas, pres, fòrsa, plasa, comensar*).

### Gruppi consonantici e vocalici `[PDF-Integrato]`
| Gruppo | Valore IPA | Esempio | Nota |
|---|---|---|---|
| `ch` / `gh` + e/i | `/k/`, `/g/` | *che, ghi* | Conserva suono velare duro |
| `gl` | `/ʎ/` o `/lj/` | *glor, familia* | Semplificato in *l/li* nel lessico Core (*melio*) |
| `gn` / `nh` | `/ɲ/` | *ogni, jatinho* | Palatale nasale (portoghese `nh` in diminutivi) |
| `sc` + e/i | `/ʃ/` | *sciensia, sces* | Sibilante palatale; davanti ad `a/o/u` vale `/sk/` (*scola*) |
| `ai, ei, oi, au, eu` | `/ai, ei, oi, au, eu/` | *aiudar, lei, oit, auto, euro* | Dittonghi discendenti trasparenti |
