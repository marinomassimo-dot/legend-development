# Atlante scientifico WWOX

Per orientarsi all'inizio di una ricerca, chiedere prima quali prove, decisioni e incertezze sono collegate alla domanda. Il grafo si ricava dalla revisione corrente di Git. Una nuova sessione può tornare allo stesso risultato conoscendo la revisione e l'identificativo del nodo.

```bash
python3 framework/scripts/scientific_graph.py overview
python3 framework/scripts/scientific_graph.py search perampanel --kind 'compound comparison'
python3 framework/scripts/scientific_graph.py open comparison:perampanel
python3 framework/scripts/scientific_graph.py path compound:perampanel PMID:35654603
python3 framework/scripts/scientific_graph.py impact PMID:35654603 --hops 2
python3 framework/scripts/scientific_graph.py search myelin --context oligodendrocyte
python3 framework/scripts/scientific_graph.py search Q230P
python3 framework/scripts/scientific_graph.py search recall --kind tool
```

Ogni scheda indica fonte, posizione, identità e stato disponibili. Le frecce mostrano il verso dichiarato, anche quando le si percorre a ritroso. Il simbolo ! indica un collegamento esplicitamente contrario e ≈ una precisazione. Questi collegamenti compaiono per primi nella scheda. Il riepilogo per tipo conta anche quelli oltre il limite di visualizzazione. `UNTYPED` designa un rimando fra claim. Un percorso può includere citazioni, domande e ipotesi. Soltanto le relazioni qualificate dalle fonti hanno significato biologico. I risultati che provengono dallo stesso esperimento richiedono una verifica di indipendenza. La distanza o il numero di percorsi non sono criteri di efficacia. Le condizioni sperimentali e le prove contrarie sono consultabili nel nodo e nella fonte integra. Un'informazione mancante resta ignota.

**Ingresso dei ricercatori.** SCI e SCI_CODEX possono partire dalla domanda e dal suo sottoinsieme di risultati. Per una sintesi o una decisione aprire i record completi, inclusi risultati negativi e condizioni di riapertura. Per una prima lettura indipendente aprire il grafo soltanto dopo aver fissato le osservazioni sulla fonte. Per una verifica globale estendere lo sguardo a modello e registri integrali. Il comando `registry_records.py get` continua a recuperare i record dalla copia di lavoro, anche quando il grafo è indisponibile.

**Mappa locale.** I due comandi seguenti offrono una vista aggiornata a ogni ricaricamento o una copia autonoma apribile nel browser. La ricerca, i dettagli e i collegamenti funzionano nella copia HTML anche offline. I rimandi alla revisione sul repository e a PubMed richiedono rete.

```bash
python3 framework/scripts/scientific_graph.py serve
python3 framework/scripts/scientific_graph.py map files/atlante-wwox.html
python3 framework/scripts/scientific_graph.py diff HEAD^
python3 framework/scripts/scientific_graph.py map files/atlante-variazioni.html --since HEAD^
```

La vista locale in ascolto su `127.0.0.1:8765` segnala una nuova revisione durante la consultazione. Il confronto fra revisioni distingue nodi aggiunti, rivisti e rimossi e riporta le relazioni cambiate. Un cambiamento di riga, da solo, non è una revisione scientifica. Ogni comando ordinario accetta `--rev`, `--limit` e `--json` prima del sottocomando. La ricerca indica quanti risultati restano fuori dall’anteprima. Il grafo deriva solo da file regolari versionati. Per riprodurre una decisione conservare lo SHA, la domanda, gli identificativi e i riferimenti alla fonte. La cache locale si rigenera al cambiamento degli input o del lettore.

**Graduatorie del laboratorio.** La vista pubblicabile dei dati versionati e i punteggi di lavoro privati hanno provenienze diverse. Il comando seguente legge l'ultimo snapshot numerato presente nel laboratorio e ne riporta giro e digest. È possibile indicare una directory di snapshot con `--directory`. Per una copia locale con le graduatorie usare il secondo comando. L'indice del medesimo giro collega ciascuna molecola ai dossier che SCI_CODEX le associa espressamente, anche quando il nome è tradotto. Il digest del catalogo e la riga dichiarata accompagnano il collegamento. Quando manca un’associazione, il nome resta ricercabile; un nome normalizzato viene unito direttamente solo se univoco. Il file HTML risultante contiene i punteggi privati.

```bash
python3 framework/scripts/scientific_graph.py rankings Perampanel --goal crisi
python3 framework/scripts/scientific_graph.py map files/atlante-interno.html --with-working-rankings
```

**Copertura.** Il riepilogo conta separatamente registri, dossier, schede, confronti per endpoint, finestre biologiche dichiarate, questioni aperte, prove con locator, ipotesi e strumenti. Le sezioni dei dossier offrono un estratto per orientarsi e un rinvio al testo. Le affermazioni sperimentali mantengono i campi disponibili per contesto, direzione, profondità della lettura e fonte. Gli strumenti fanno capo alla tabella di routing e alle skill che li citano. Le relazioni senza destinazione risolta sono contate per tipo. Il materiale di altre directory e le ricerche private non ancora integrate possono contenere ulteriori prove.

**Uso nel tempo.** `python3 framework/scripts/scientific_graph.py usage` mostra numero di consultazioni CLI, tempi e byte mediani per operazione in questa copia di lavoro. Il log locale conserva data, operazione, durata e dimensione della risposta. `--measure` riporta la singola misura. I token richiedono la telemetria effettiva del modello. Per valutare la comprensione, confrontare decisioni di ricerca nel tempo con i dossier originali e verificare se il ricercatore ha riconosciuto prove contrarie, età o modelli incompatibili e l'esperimento discriminante. Una consultazione o un record visualizzato non attestano lettura scientifica.
