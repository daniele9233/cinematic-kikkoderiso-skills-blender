# Dalla piazza a un ambiente nuovo

**Origine** · [Our Little World](https://github.com/daniele9233/mini-world-3d/tree/c63198a), revisione c63198a. Analisi di 108 file per 22.940 righe nelle aree richieste. [Blender Skills](https://github.com/arjun988/blender-skills/tree/904f095) ha fornito criteri di lavoro per ambiente, materiali, luce, camera e revisione. Il codice geometrico deriva dal progetto di Daniele. I due repository non sono necessari per generare i render.

## Come leggere la piazza

Nel fotogramma hero_t0 la curva dei giunti porta alla fontana, la luce radente stacca ogni pietra e l'ombra in primo piano dà profondità. La facciata al sole bilancia la massa più scura a sinistra. Si leggono tre scale anche riducendo l'immagine. Prima la silhouette delle case, poi battenti e cornici, infine l'erosione sotto i davanzali. Nelle immagini più tarde la scena resta riconoscibile anche quando si perde il dettaglio nell'ombra. Le sorgenti calde spiegano dove c'è vita.

| Sorgente | Decisione trasferibile | Implementazione |
|---|---|---|
| ART_DIRECTION.md | Scala umana, pigmenti spenti, accenti locali, sole basso a circa 27°, ombre fredde | Preset honey, sea, blue e ripresa dedicata |
| PROGRESS.md | Separare prove parziali, difetti osservati e repliche riuscite | Conservare fotogramma iniziale, modifiche e prove di riapertura |
| ASSET_MANIFEST.md | Separare asset propri, mappe CC0 e riferimenti privati | Solo geometria procedurale e mappe ridotte, nessuna foto o avatar personale |
| build_piazza.py e olw | Stabilire ancoraggi prima di costruire edifici e arredo, trasformare il blocco coerentemente | Stage, ricette Python indipendenti, esportatore statico |
| blender/materials e mats.py | Un contratto unico per scala, colore, maschere e normali | assets/materials.json, assets/maps e nodi Cycles |
| src/world e src/shaders/olw.ts | Separare contributi statici e sole dinamico | Attributi glTF e quattro termini di luce |
| tools | Confrontare scatti fissi, comprimere dopo il bake, controllare il risultato decodificato | verify.py, compress.mjs, verify-web.mjs |

## Costruzione

1. Disegnare una pianta antioraria in metri. L'asse Z sale, la facciata locale guarda verso −Y e X cresce verso destra. Posizionare subito soglie, accessi, linee di gronda, percorso e punto di vista. Una ricetta restituisce lo Stage e una tupla di luce, camera, bersaglio e focale. Usare un generatore NumPy per variazioni a seme fisso. Per evitare che una modifica alteri tutto, assegnare semi distinti ai gruppi critici.
2. **core.Geo** accumula vertici, facce quadrangolari o triangolari con quarto indice −1, UV per angolo, materiale per faccia e tinta per vertice. Unire le parti con T, Rz e S. Assemblare in memoria prima di creare oggetti Blender. Per modellare elementi nuovi usare grid con UV ad arco per stoffe e superfici deformate, sweep per modanature, lathe per vasi e profili, tube per ferri e steli, extrude per sezioni complesse. Regolare la suddivisione in funzione della distanza.
3. **arch e town** ricavano le aperture dalla parete. Costruire spallette e imbotti, arretrare il vetro di circa 16–20 cm, aggiungere davanzali, conci, stecche inclinate, cerniere e ombre sotto gli aggetti. Il riferimento usa muri da 35–45 cm e piccole deviazioni dell'ordine dei centimetri. Non deformare uniformemente infissi e vetri. Collegare tetto, coppi, canale e pluviale. Per ambienti diversi cambiare forma delle campate, materiali e giunti prima di aggiungere decorazioni.
4. **ground** genera celle con bordi, bombatura e inclinazione diversa per pietra sopra un letto di malta. Il tracciato radiale della piazza appartiene al luogo originale. Nelle demo le fughe seguono corsi lineari, con lastre chiare nel pergolato. Disegnare prima le linee dominanti e impedire che il fondo affiori.
5. Il bevel geometrico intercetta la luce al profilo. Le normali pesate per area, peso 60 con spigoli conservati e soglia di 38°, mantengono leggibili i piani ampi. Ridurre lo smusso se annulla lo spessore di un elemento. Verificare sempre una luce di taglio.
6. **plants** combina scheletri ramificati e modelli di foglie, infiorescenze e frutti. I rampicanti ricevono i rettangoli delle aperture da evitare. Usare masse di fogliame asimmetriche e lasciare passare luce sul soggetto. **props** include ferro curvato, cesteria, stoviglie, tessuti, arredo, illuminazione e acqua. Stage.add trasforma anche le posizioni delle luci restituite insieme alla geometria. Le istanze vegetali nelle demo vengono riunite per gruppo per poterle modificare in Blender. Per grandi estensioni usare istanze condivise e sagome semplificate per l'occlusione.
7. Le superfici conservano UV metriche. Il colore sRGB viene linearizzato, moltiplicato per la tinta e, nei set neutri, compensato. Le mappe di rugosità e normali sono dati lineari. Il canale alfa di tint cambia significato per famiglia. Negli intonaci due soglie morbide applicate alla maschera di danno scoprono fondo e laterizio. Una seconda scala produce colature. Evitare di distribuire usura identica su davanzali, zone riparate e muri bagnati. I vetri e l'acqua trasmettono luce, le lampade hanno sia emissione visibile sia una sorgente fisica.
8. **view e stage** impostano Cycles, AgX, profondità di campo a f/6, otto rimbalzi massimi e dodici passaggi trasparenti. Honey dà luce calda radente, sea produce ombre di foglie più verticali, blue separa cielo freddo e sorgenti calde. La camera del gioco a 3,4 m dal personaggio con FOV 46° è un vincolo diverso da una ripresa fissa. Il preset diurno aggiunge un test sulle foglie. Il cielo notturno del gioco non viene riprodotto nelle tre demo.

## Riutilizzo e provenienza

Lavorare su una copia di references/portico.py. Per una stazione sostituire le case con campate modulari e travi estruse, ricavare le nervature da sweep, usare la griglia del pavimento per guidare la vista e verificare la trasmissione delle coperture. Per un ambiente naturale partire da un campo di altezze con grid, stratificare affioramenti e piante secondo pendenza e umidità. Sono criteri di adattamento da verificare su nuovi render.

Il pacchetto contiene 53 definizioni di materiale e 91 file immagine. Le mappe sono derivate dal progetto, con dimensione massima di 1024 px per la versione portatile. Per macrofotografia verificare la densità di texel e recuperare i sorgenti ad alta risoluzione. La licenza CC0 delle texture Poly Haven non si estende automaticamente al codice del progetto. Consultare [le fonti](fonti.md).
