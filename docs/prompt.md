# Cinque prompt per ambienti diversi

Ogni blocco è una richiesta autonoma. La [serra](../references/serra.py) ha una ricetta già eseguibile. Gli altri quattro prompt chiedono all’agente di modellare nuovi elementi. Sono proposte creative, senza render precalcolati.

## 1. Stazione alpina dopo la nevicata

```text
Usa cinematic-kikkoderiso-skills-blender per costruire una piccola stazione
alpina alle 6:40, subito dopo una nevicata. L'unico punto caldo è la finestra
della sala d'attesa. La pensilina in larice poggia su mensole metalliche
rivettate. Costruisci le rotaie con sweep di un profilo reale, poi aggiungi
traversine, ghiaia, neve discontinua sotto la gronda e impronte verso la porta.
Inquadra da 1,45 m con un 35 mm. Le rotaie entrano da sinistra e conducono
alla luce. Mantieni il bosco sullo sfondo in tre piani di profondità.
Crea una ricetta Python originale, seme 41. Renderizza Cycles, esamina
le ombre di contatto, correggi le ripetizioni e confronta due versioni.
Consegna .blend impacchettato, script, PNG Full HD e prova di riapertura.
```

## 2. Il banco di un orologiaio

```text
Usa cinematic-kikkoderiso-skills-blender per un interno in scala reale.
Il protagonista è un orologio da tasca aperto, largo 48 mm, su un banco
di noce segnato dagli utensili. Modella cassa, cerniera, corona zigrinata
e ruote dentate con profili procedurali. Aggiungi una lente, pinzette
e un piccolo vassoio di viti. Mantieni il resto del piano sgombro.
Luce morbida da una finestra a sinistra e riflesso caldo di una lampada
in ottone. Usa un 85 mm a f/8, fuoco sulla corona. Verifica la scala
della venatura e che il metallo non sembri plastica. Se le mappe incluse
non reggono la macro, crea dettaglio procedurale alla scala necessaria.
Salva la prima prova, correggi il difetto più evidente, genera il render
finale e riapri il .blend. Includi la ricetta Python e il confronto.
```

## 3. Faro su una scogliera vulcanica

```text
Usa cinematic-kikkoderiso-skills-blender per un faro atlantico al tramonto.
Crea una costa nuova, senza importare paesaggi o modificare le dune esistenti.
Genera un campo di altezze NumPy, strati di basalto fratturato, pozze
di marea, schiuma attorno agli scogli e vegetazione piegata dal vento.
Costruisci la torre rastremata con lathe, balconata radiale, scala, parapetto
e lanterna di vetro. Il sale si deposita sul lato esposto al mare.
Usa un 32 mm basso, faro sul terzo destro, orizzonte diritto e luce radente.
Fai due prove con inquadratura identica, prima con luce naturale,
poi con la lanterna attiva. Controlla riflessi e silhouette. Consegna
la scena Blender modificabile, i render e il codice che li riproduce.
```

## 4. Metropolitana retrofuturista

```text
Usa cinematic-kikkoderiso-skills-blender per creare il binario vuoto
di una metropolitana retrofuturista alle due di notte. Progetta una sezione
modulare nuova con archi in cemento, pannelli di ceramica verde petrolio,
giunti in gomma, corrimano satinati e canaline. Un solo distributore acceso
illumina il pavimento bagnato. Niente scritte casuali o loghi.
Camera quasi simmetrica, 24 mm a 1,55 m, verticali dritte. Varia solo
crepe, umidità e sostituzioni di pannelli, mantenendo regolare la struttura.
Controlla una vista larga e un dettaglio ravvicinato. Correggi il tiling
e i riflessi bruciati. Salva il .blend con immagini incorporate,
le due viste finali, la prova iniziale e lo script Python.
```

## 5. Serra botanica riproducibile

```text
Usa cinematic-kikkoderiso-skills-blender. Esegui references/serra.py
con seme 17 in una nuova cartella e apri il PNG. Conserva la prima versione.
Copia la ricetta nel mio progetto come serra_sera.py, passa da honey a blue,
abbassa la camera a 1,05 m e guida lo sguardo verso la panca con tre lampade
opaline. Mantieni la stessa geometria di base. Controlla che il vetro
non diventi uno specchio nero e che i fiori restino leggibili.
Consegna entrambi i render, il .blend della variante e il confronto.
```

## Per scrivere un nuovo prompt

Indica il soggetto, la scala, l’ora, il punto di vista e la luce dominante. Descrivi due particolari costruttivi e un difetto da controllare. Concludi con il formato di consegna e una richiesta esplicita di aprire il render e correggerlo.
