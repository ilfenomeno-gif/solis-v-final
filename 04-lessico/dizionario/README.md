# Dizionario Canonico della Lingua Solis (v3.0)

> **Sezione:** Lessico / Dizionario | **Livello:** Riferimento Ufficiale | **Stato:** `[Core]`

Questo repertorio raccoglie e normalizza il lessico completo del progetto Solis (**1140 lemmi canonici**) applicando sistematicamente le regole fonologiche, ortografiche e morfologiche di **Solis Core v3.0**.

## File del dizionario

| File | Descrizione | Formato |
|---|---|---|
| [dizionario-solis-italiano.md](dizionario-solis-italiano.md) | Dizionario alfabetico **Solis → Italiano (A–Z)** con IPA, categoria, morfologia ed etimologia | Markdown (1140 lemmi) |
| [dizionario-italiano-solis.md](dizionario-italiano-solis.md) | Dizionario inverso alfabetico **Italiano → Solis (A–Z)** | Markdown (1140 voci) |
| [sezioni/README.md](sezioni/README.md) | **Suddivisione per categoria grammaticale** in 11 sezioni (`01-sostantivi.md` … `11-interiezioni-e-onomatopee.md`) | 11 file Markdown |
| [dizionario-solis.json](dizionario-solis.json) | Base dati strutturata interrogabile da script e applicazioni | JSON UTF-8 |
| [report-normalizzazione.md](report-normalizzazione.md) | Registro trasparente delle **82 normalizzazioni** fonotattiche applicate | Markdown |

---

## Sezioni grammaticali (`sezioni/`)

| Abbreviazione | Sezione (link diretto) | Lemmi |
|---|---|---|
| `n.` | [01 · Sostantivi](sezioni/01-sostantivi.md) | 698 |
| `v.` | [02 · Verbi](sezioni/02-verbi.md) | 119 |
| `loc.` | [03 · Locuzioni e Frasi Idiomatiche](sezioni/03-locuzioni.md) | 98 |
| `agg.` | [04 · Aggettivi](sezioni/04-aggettivi.md) | 67 |
| `avv.` | [05 · Avverbi](sezioni/05-avverbi.md) | 59 |
| `num.` | [06 · Numerali](sezioni/06-numerali.md) | 34 |
| `pron.` | [07 · Pronomi e Articoli](sezioni/07-pronomi-e-articoli.md) | 20 |
| `aff.` | [08 · Affissi e Radici Derivazionali](sezioni/08-affissi.md) | 15 |
| `cong.` | [09 · Congiunzioni e Connettivi](sezioni/09-congiunzioni.md) | 13 |
| `prep.` | [10 · Preposizioni](sezioni/10-preposizioni.md) | 10 |
| `inter.` | [11 · Interiezioni e Onomatopee](sezioni/11-interiezioni-e-onomatopee.md) | 7 |

---

## Regole Solis Core v3.0 applicate

1. **Divieto di `-c` finale (v1.1.2–v1.1.3)**: monosillabi/bisillabi in `-c` convertiti in `-k` (*lak, pork, fok, park, suk, muzik*), suffisso `-ic` convertito in `-ico` (*mecanico, publico, antibiotico*), preservate le eccezioni protette (*poc, pec, camp*), e sostituiti *fresc/fresk* con *sorave* / *cul*.
2. **Nessuna doppia consonante + accento fonetico reale (v3.0)**: le doppie vengono ridotte a consonante singola e l'accento grafico (acuto o grave) cade sulla **reale vocale tonica** (*erór, camìn, comùn, intelìgent, scafàl, maròn, corènt*), lasciando piane naturali le parole come *belo, scrita, late, piza, roso, oso, inovation*.
3. **Forme canoniche uniche (v3.0)**: **`ver`** (*avere*), **`ez`** (*essere*), **`agua`** (*acqua*), **`purque`** (*perché*).
4. **Suffisso `-tion` (v1.1.5)**: allineamento dei nomi d'azione in `-zion/-cion` verso `-tion` (*emotion, estation, revolution, investigation, operation*).
5. **Divieto di cluster `C+r` finale nudo (v1.1.5)**: appoggio vocalico sui lemmi troncati (*capra, cambre, teatre, gendre, sacro, quatro, quadro, arbre, mentre*).
6. **Assenza della cediglia (`ç → s`)**: conversione sistematica di eventuali residui con `ç` in `s` (*glas, pres*).
7. **Lettera `z` (irregolarità immutabile v3.0)**: valore `/ts/` di base con esiti sibilanti contestuali come irregolarità storica permanente.

---

## Statistiche per categoria grammaticale

| Abbreviazione | Categoria | Conteggio |
|---|---|---|
| `n.` | Sostantivi | 698 |
| `v.` | Verbi | 119 |
| `loc.` | Locuzioni e frasi idiomatiche | 98 |
| `agg.` | Aggettivi | 67 |
| `avv.` | Avverbi | 59 |
| `num.` | Numerali | 34 |
| `pron.` | Pronomi e articoli | 20 |
| `aff.` | Prefissi e suffissi derivazionali | 15 |
| `cong.` | Congiunzioni | 13 |
| `prep.` | Preposizioni | 10 |
| `inter.` | Interiezioni e onomatopee | 7 |
