# Controllo qualità ripetibile

## Preparazione

Scegliere una cartella nuova. Annotare versione di Blender, dispositivo, seme, focale, esposizione, posizione e bersaglio. Annotare per ogni riferimento il file, la luce e il particolare da giudicare. Usare una vista generale, una all'altezza degli occhi e un dettaglio quando si prepara una scena esplorabile. Un solo fotogramma documenta solo quell'inquadratura.

## Ciclo visivo

1. Eseguire produce.py in modalità draft. Aprire il PNG. Ridurlo a circa 300 px e verificare che la zona focale resti leggibile. Cercare pali, giunti o rami che tagliano il soggetto. Controllare le fughe prospettiche e lo spazio davanti alle sedute.
2. Tornare al 100%. Esaminare sotto i vasi, dietro le persiane, sul filo di gronda e negli angoli delle finestre. Cercare compenetrazioni, ripetizioni, spigoli in scala errata, normal map invertite, ombre nere interpolate e materiali mancanti. Confrontare la dimensione delle pietre con una soglia reale.
3. Separare i difetti della luce da quelli del materiale. Tenere fissa la camera, togliere temporaneamente le sorgenti locali in una copia, controllare cielo e rimbalzi. Ripristinare le lampade e leggere il dettaglio nelle alte luci. Controllare il fogliame in controluce e l'appoggio di ogni sedia.
4. Registrare un difetto visibile con posizione, ipotesi e cambiamento. Eseguire proof, proof2 e successive versioni con lo stesso seme. Affiancare riferimento, prova e risultato. Se il problema resta, cambiare la causa geometrica o luminosa prima di aumentare i campioni.
5. Produrre final. Verificare a piena risoluzione e riaprire il file in una nuova sessione. Conservare il PNG iniziale, il finale, il JSON delle metriche e la ricetta esatta. Dichiarare i limiti riscontrati.

## Prove automatiche

Dalla radice del pacchetto, con Blender nel PATH, eseguire i comandi seguenti. In Windows si può sostituire blender con l'eseguibile completo preceduto da & in PowerShell.

```text
blender -b --factory-startup --python-exit-code 1 -P scripts/check_presets.py
blender -b --factory-startup --python-exit-code 1 -P scripts/verify.py -- OUT/forno.blend OUT/vigna.blend OUT/fonte.blend
```

La prima prova carica le immagini e verifica il collegamento dell'uscita di ogni materiale. La seconda riapre senza script incorporati e controlla camera, Cycles, mesh, UV, tint, slot di materiale e immagini incorporate. I controlli non misurano il gusto artistico. Se manca una mappa, correggere il percorso, ricaricarla, impacchettare e riaprire. Se Blender segnala memoria esaurita, provare CPU e dividere la scena in settori. Se l'add-on MCP non si registra, controllare la versione e la presenza di BlenderMCPServer, dichiarando esplicitamente qualsiasi esecuzione Python diretta.

## Verifica web

Eseguire il percorso di [esportazione](web.md), poi aprire il risultato in un ambiente di prova con gli shader OLW. Confrontare silhouette, ombre, vetri e accensione delle finestre a camera fissa. Misurare tempi di caricamento, frame time, draw call e memoria sul dispositivo obiettivo. Segnalare le prove eventualmente non eseguite. Non pubblicare né sostituire i file originali durante il controllo.
