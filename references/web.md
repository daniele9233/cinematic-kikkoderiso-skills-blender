# Baking e GLB per Our Little World

La scena Blender usa illuminazione Cycles diretta e indiretta. L'esportatore calcola separatamente il contributo diffuso per angolo della mesh, senza imprimere l'albedo nel risultato. I GLB ottenuti richiedono i materiali e gli shader OLW per ricostruire il look.

## Esecuzione isolata

Usare una copia di lavoro del pacchetto. Serve Node con npm per comprimere e controllare. Da questa copia eseguire i comandi seguenti con OUT_WEB sostituito da una nuova cartella riservata ai GLB.

```text
npm install --prefix scripts --ignore-scripts --no-audit --no-fund
blender -b --factory-startup --python-exit-code 1 -P scripts/web.py -- bistro OUT_WEB test sphere
blender -b --factory-startup --python-exit-code 1 -P scripts/web.py -- vigna OUT_WEB draft sphere 17
node scripts/compress.mjs OUT_WEB
node scripts/verify-web.mjs OUT_WEB/vigna.glb OUT_WEB/vigna_trans.glb
```

Sostituire vigna con forno, fonte o il percorso di una ricetta Python fidata. Omettere sphere per uno spazio piano. L'opzione sphere curva vertici e luci su un raggio di 90 m intorno all'origine locale. Il sole di bake è fisso. Per cambiare la direzione coordinare SUN con il motore. Il file _trans viene creato solo quando sono presenti vetro, lampade o acqua. compress.mjs riscrive in posto i GLB idonei nella cartella indicata. Non puntarlo alla produzione.

| Passaggio | Test / bozza / alta qualità, campioni | Dato trasportato |
|---|---|---|
| Cielo uniforme | 4 / 48 / 256 | RGB con rimbalzi |
| Lobo direzionale | 4 / 32 / 160 | Intensità scalare verso il sole |
| Sole indiretto | 6 / 64 / 384 | RGB senza diretto, ricostruito a runtime |
| Sorgenti locali | 8 / 96 / 512 | RGB di lampade e interni |

Usare test, draft e full rispettivamente. Il bake stima l'albedo dei riflettori dalla tinta lineare e dal colore medio dei materiali. Si separano GLASS, WATER, POOL e LAMP con coefficienti costanti. Un BVH identifica gli angoli coperti della muratura, da 4 mm lungo la normale per 9 cm. Il riempimento dai vicini e la media fra normali simili limitano le strisce nere sotto cornici e davanzali. Verificare che il filtro non cancelli le ombre di contatto.

Il file passa da (x,y,z) a (x,z,−y). La zona centrale entro 8,5 m e i sei spicchi esterni si suddividono per materiale. _TINT conserva sRGB e maschera. _BA codifica radice di cielo/1,5 e radice del lobo, _BB la radice del rimbalzo, _BC la radice della luce locale/4. Il decoder eleva al quadrato e ripristina i fattori. Meshopt quantizza posizione a 16 bit e normali a 8 bit, mantenendo UV metriche float e attributi di luce. verify-web.mjs decodifica i buffer e verifica indici, lunghezze e valori finiti.

## Confine di integrazione

Il gioco originale campiona anche sonde su griglia di 1,5 m, nove livelli e sei direzioni, propaga i valori validi, usa istanze binarie e sostituti semplificati per l'occlusione del fogliame. Il runtime combina cielo, lobo, sole, luci e ombre dinamiche, poi applica occlusione ambientale, bloom, AgX e vignettatura. Gli strumenti del progetto gestiscono anche KTX2 e misurazioni a camera fissa.

Qui si esportano settori statici e trasparenze, con foglie espanse in geometria. Le sonde globali, gli asset del pianeta, le collisioni, le istanze animate, le texture KTX2 e i getti dinamici appartengono all'integrazione nel gioco. Per distribuire un nuovo luogo creare un caricatore separato, collegare la tabella materiali e rigenerare le sonde nel contesto corretto. Evitare di sovrascrivere piazza.glb o le dune.
