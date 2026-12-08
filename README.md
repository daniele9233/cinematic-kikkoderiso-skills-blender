# Cinematic Kikkoderiso • Blender

Crea ambienti 3D modificabili in Blender partendo da una descrizione. La skill guida l’agente nella progettazione della scena, nella scrittura della geometria procedurale e nella revisione dei render. Le librerie Python contengono gli strumenti per costruire la scena. Blender esegue il lavoro 3D.

**Claude Code · Codex · Google Antigravity · OpenCode** · Windows, macOS e Linux con Python e Blender disponibili da terminale. Test di produzione eseguiti su Windows con Blender 5.3 e Cycles.

![Serra botanica con volta vetrata, archi in ghisa e ortensie](docs/serra.png)

*La serra botanica è un render Cycles generato dalla [ricetta inclusa](references/serra.py) con seme 17. Puoi ricrearla senza un account AI e senza scaricare il gioco originale.*

[Installazione](#installazione) · [Primo prompt](#primo-prompt) · [Altri prompt](docs/prompt.md) · [Esecuzione senza agente](#esecuzione-senza-agente) · [Metodo](references/metodo.md) · [Controllo qualità](references/qa.md)

## Installazione

Servono Git, Python 3.10 o successivo per l’installazione e Blender con Cycles per generare immagini. NumPy è incluso in Blender. Verifica che il comando `blender --version` funzioni oppure indica all’agente il percorso dell’eseguibile. Blender MCP è facoltativo. Node e npm servono solo per comprimere e controllare i GLB.

### Tutti e quattro gli agenti

Esegui questi comandi una sola volta nel terminale. Su macOS e Linux usa `python3` se `python` non è disponibile.

```bash
git clone https://github.com/daniele9233/cinematic-kikkoderiso-skills-blender.git
cd cinematic-kikkoderiso-skills-blender
python install.py --global
```

Apri una nuova sessione nel tuo agente. L’installatore copia solo la skill, gli script, i preset, le mappe e i riferimenti. OpenCode riconosce le cartelle condivise con Codex e Claude. Con l’installazione globale completa vengono quindi create tre copie, circa 230 MB in totale oltre al clone.

### Un solo agente oppure un solo progetto

Scegli una delle alternative. Sostituisci il percorso con la cartella già esistente del tuo progetto.

```bash
python install.py --global --agent claude
python install.py --global --agent codex
python install.py --global --agent antigravity
python install.py --global --agent opencode
python install.py --project "D:/Progetti/Film" --agent claude codex antigravity opencode
```

| Agente | Installazione nel progetto | Globale per singolo agente | Come richiamarla |
|---|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | `/cinematic-kikkoderiso-skills-blender` seguito dalla richiesta |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` | `$cinematic-kikkoderiso-skills-blender` seguito dalla richiesta |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | `~/.gemini/config/skills/` | Chiedi di usare la skill per nome |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/` | `~/.config/opencode/skills/` | Chiedi di caricarla con lo strumento `skill` |

Ogni percorso contiene la sottocartella `cinematic-kikkoderiso-skills-blender/` con [SKILL.md](SKILL.md) alla radice. Per OpenCode la cartella globale rispetta anche XDG_CONFIG_HOME. Se hai disabilitato la lettura delle skill esterne in OpenCode, esegui il comando dedicato a `--agent opencode`. Per gli agenti che condividono la stessa cartella basta una copia. Evita di installare contemporaneamente versioni diverse a livello globale e di progetto.

**Altri client** che supportano il formato Agent Skills possono usare l’intera cartella del repository nella propria directory delle skill. Se il client non riconosce il formato, chiedigli di leggere SKILL.md e usare i percorsi assoluti degli script. Deve poter eseguire comandi locali e vedere i PNG per effettuare la revisione visiva. Un agente remoto ha bisogno di Blender anche nel suo ambiente di esecuzione.

### Aggiornamenti

```bash
git pull --ff-only
python install.py --global --update
```

Ripeti gli stessi parametri di ambito e agente usati all’installazione. Con `--dry-run` puoi vedere le destinazioni senza scrivere. Se una copia è diversa, `--update` conserva la precedente in `skill-backups` accanto alla directory `skills`. Scrivi le tue ricette fuori dalla cartella installata.

## Primo prompt

Copia il testo in uno dei quattro agenti. Su Claude Code e Codex puoi anteporre il comando della tabella.

```text
Usa cinematic-kikkoderiso-skills-blender e crea una serra botanica di fine Ottocento.
Parti da references/serra.py e lavora su una copia nel mio progetto.
Costruisci una volta vetrata con archi in ghisa verde, giunti in ottone,
pietra consumata e ortensie. Lascia libero il passaggio centrale.
La luce del mattino attraversa le foglie e disegna ombre sulla panca.
Usa una camera bassa da 29 mm, formato 16:9 e seme 17.
Genera una prima prova in Cycles, apri il PNG e correggi gli elementi
che nascondono il soggetto o sembrano sospesi. Conserva entrambe le versioni.
Consegna il file .blend con texture incorporate, il PNG Full HD,
lo script riproducibile e un confronto commentato. Riapri il .blend per verificarlo.
```

Altre idee complete nel [ricettario dei prompt](docs/prompt.md), tra cui una stazione alpina, un laboratorio di orologeria, una scogliera vulcanica e una metropolitana futuristica.

## Come funziona

1. **Regia.** L’agente sceglie una scala in metri, il soggetto, la luce e la camera. Legge [SKILL.md](SKILL.md) e prepara una nuova ricetta Python con `compose(seed)`.
2. **Modellazione.** [Stage](scripts/stage.py) riunisce mesh, trasformazioni, piante e sorgenti luminose. Le funzioni NumPy generano profili, estrusioni, curve e superfici con normali pesate e UV metriche. Per un soggetto nuovo l’agente deve progettare i pezzi che mancano.
3. **Materiali e illuminazione.** [53 materiali](assets/materials.json), 91 mappe e [tre preset di luce](assets/light.json) controllano tinta, usura, rugosità, trasmissione e illuminazione indiretta. Le texture sono incluse nel clone.
4. **Revisione.** [produce.py](scripts/produce.py) genera prove da 864 × 486 e finali da 1920 × 1080. L’agente controlla i fotogrammi e modifica la ricetta. [verify.py](scripts/verify.py) riapre il file e verifica camera, UV, immagini e materiali.
5. **Esportazione facoltativa.** Il [percorso GLB](references/web.md) separa quattro contributi luminosi e usa Meshopt. Richiede gli shader di Our Little World per riprodurre lo stesso aspetto nel browser.

## Esecuzione senza agente

Dalla radice del clone, con Blender nel PATH, puoi generare una scena vera con questi comandi. La cartella di uscita viene creata automaticamente. Ripetere la stessa combinazione di nome e modalità sovrascrive i risultati omonimi.

```bash
blender -b --factory-startup --python-exit-code 1 -P scripts/produce.py -- references/serra.py out draft 17
blender -b --factory-startup --python-exit-code 1 -P scripts/produce.py -- references/serra.py out final 17
blender -b --factory-startup --python-exit-code 1 -P scripts/verify.py -- out/serra.blend
```

Su Windows, se Blender è fuori dal PATH, in PowerShell puoi richiamarlo così, adattando il percorso.

```powershell
$env:BLENDER_BIN = 'D:\programms\Blender\blender.exe'
& $env:BLENDER_BIN -b --factory-startup --python-exit-code 1 -P scripts/produce.py -- references/serra.py out final 17
```

Apri `out/serra.blend` per modificare le mesh e `out/serra-final.png` per vedere il render. Il JSON accanto al PNG riporta camera, seme e statistiche. Le altre ricette disponibili sono `forno`, `vigna`, `fonte` e `references/portico.py`. Sostituisci il primo argomento dopo `--` e cambia il nome del file da verificare.

**Blender MCP** · Con la variabile `BLENDER_MCP_ADDON` impostata sul percorso di un file affidabile `blender_mcp.py` che espone `BlenderMCPServer`, la generazione usa il gestore `execute_code` dell’add-on dentro Blender in background. Non serve un server di rete. Senza la variabile usa Python direttamente. Esegui solo ricette e add-on di cui conosci la provenienza.

## Dal riferimento al risultato

![Piazza di riferimento, prime prove e render corretti delle tre ambientazioni](docs/confronto.jpg)

Le colonne mostrano il riferimento web originale, una prova e il render corretto. I file Blender e le mappe di luce vengono generati localmente. Il repository contiene il codice, le texture e le anteprime. Le librerie derivano da [Our Little World](https://github.com/daniele9233/mini-world-3d) con [Blender Skills](https://github.com/arjun988/blender-skills) come riferimento di metodo. Consulta [provenienza e inventario delle texture](references/fonti.md). La licenza CC0 delle mappe Poly Haven non si estende automaticamente al codice.

I test eseguiti riguardano il formato della skill, l’installazione in cartelle di prova, la generazione Cycles, la riapertura dei file e la decodifica degli asset web. L’attivazione automatica dipende dalla versione e dalle impostazioni di ciascun client.
