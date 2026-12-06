# Atlante scientifico WWOX

Lo Scientist sceglie il punto di partenza, le ipotesi e il percorso. La mappa offre un orientamento facoltativo in ogni fase della ricerca. Il grafo si ricava dalla revisione corrente di Git. Una nuova sessione può tornare allo stesso risultato conoscendo la revisione e l'identificativo del nodo.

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

La mappa iniziale raggruppa per dominio riconosciuto nel titolo o per tipo di record. Una linea fra gruppi apre le relazioni registrate e le rispettive fonti. Scegliendo un nodo si apre il suo intorno. Il + su un vicino mostra un ramo di relazioni registrate mantenendo il punto corrente. I rami aperti restano consultabili cambiando raggruppamento o passando alla vista d’insieme. «Cerca richiami laterali» cerca fuori da quel vicinato nei titoli, nei bersagli, nei contesti e negli esiti dichiarati, con rimando alla fonte. Un richiamo testuale orienta la ricerca e ha uno statuto distinto da una relazione registrata. I segnalibri permettono di riprendere una deviazione durante la visita. La direzione dell’esito proviene dal campo strutturato del record; un ciclo diretto può includere rimandi documentali.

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

## Curatore del grafo e atlante interno

Aprire `files/atlante-legend.html` per cercare nell'inventario del laboratorio. Da una fonte si possono seguire gli identificativi verso gli altri documenti, aprire le righe delle tabelle che dichiarano relazioni e raggiungere il grafo scientifico. Quest'ultimo offre prospettive per assi di ricerca, domini biologici, prove e contraddizioni, composti e interventi. Il lettore può seguire il verso di ogni arco e leggere la qualificazione registrata alla fonte.

Il censimento comprende l'albero della revisione Git richiesta, i cambiamenti nelle copie di lavoro registrate e gli archivi privati del laboratorio. I percorsi nuovi entrano alla scansione successiva. La cronologia Git resta consultabile per documento. Per gli allegati il catalogo distingue testo disponibile, indice di archivio, immagine, dato voluminoso e necessità di verifica. Il conteggio delle fonti include materiali censiti solo per percorso. Configurazioni con credenziali, cache, collegamenti esterni a directory e prodotti generati dal curatore sono esclusi. Archivi esterni possono essere aggiunti con `refresh --include nome=/percorso`.

Il curatore conserva revisioni, qualificazioni, contraddizioni e forza delle prove dichiarate dai responsabili. Una tabella di ipotesi conserva il suo stato anche quando espone colonne direzionali. La citazione condivisa permette di navigare tra documenti. La convalida scientifica richiede il registro e la fonte primaria.

Su un laboratorio Linux con servizi utente systemd, dalla copia con il codice aggiornato:

```bash
python3 framework/graph_curator/install.py --root /percorso/laboratorio --review-thread UUID_DEL_CURATORE
systemctl --user start legend-graph-curator.service
```

L'installazione copia il programma nella cartella privata `files/graph-curation/bin`, programma il censimento ogni dieci minuti e abilita la ricerca nel testo dal collegamento privato nell’atlante. Il servizio ascolta solo sull’interfaccia locale e richiede l’accesso aperto dal file del laboratorio. Il sito pubblico ha un ciclo di pubblicazione separato. La verifica delle 07:00 ora di Roma usa una sessione in sola lettura con il mandato del curatore e la sua memoria privata di verifiche. Il servizio conserva il verbale privato in `files/graph-curation/output/reviews/`. Il curatore ruota fra estratti nuovi e pregressi. Può proporre relazioni corredate di citazione letterale, versione e riga. Il grafo le mostra come annotazioni del curatore. Quando cambia la versione sorgente, le ritira dalla vista e conta quelle da riesaminare. Il primo controllo può essere svolto direttamente nella conversazione dedicata. `status.json` contiene revisione, ora, ambiti, copertura ed errori dell'ultimo ciclo completato. `history.jsonl` conserva il riepilogo nel tempo. Le variazioni di ogni fonte sono registrate nella tabella locale `change_log`.

Per controllare un aggiornamento, usare la ricerca per identificativo su una fonte nota e controllare la relativa scheda. Con il servizio web attivo è disponibile anche la ricerca nel contenuto. La vista aperta direttamente da file supporta la ricerca per nome, percorso e identificativo. Il comando `python3 framework/graph_curator/curator.py --root /percorso/laboratorio find "testo cercato"` restituisce riferimenti, righe ed estratti. La consultazione e l'estrazione automatica lasciano ai lettori scientifici la responsabilità di registrare le letture e di valutarne la forza.

### Atlante pubblicato e accesso per gli agenti

La dashboard apre l’[Atlante LEGEND](https://marinomassimo-dot.github.io/legend-development/atlante/). La pagina iniziale riunisce il modello corrente, filoni, catene delle prove, domande aperte, ipotesi riesaminate e le due classifiche SCI_CODEX. Il nome di un composto apre punteggio, barriera, decisione e fonte. La ricerca del catalogo accetta nomi, percorsi e identificativi. I record bibliografici degli allegati rimandano alla pubblicazione. Le note critiche ADV e le decisioni SCI_CODEX conservano la propria provenienza.

Per un agente, `atlante/orientamento.json` offre i punti di ingresso, `atlante/indice.json` identifica il file di ogni composto e `atlante/fonti/PMID<numero>.json` restituisce esempi di localizzatori e collegamenti qualificanti o contrari registrati. Ogni risposta porta la revisione. L’SDK Python MCP v2 esegue il server in sola lettura con `python framework/graph_curator/agent_access.py`. Le operazioni disponibili sono `legend_overview`, `legend_sources`, `legend_rankings`, `legend_compound`, `legend_dossier`, `legend_history` e `legend_evidence`. Con `legend_map` si può cercare un nome o un identificativo, oppure aprire un nodo e consultare i vicini, con verso, fonte e qualificazione. Passando insieme `node_id` e `query` si cercano richiami testuali al di fuori dei vicini diretti. `field` restringe la ricerca a `title`, `target`, `model` o `endpoint`. Il sito pubblica un indice dedicato in `atlante/mappa/indice.json` e file di adiacenza separati. La chiave a due cifre esadecimali di ciascun file deriva da SHA-256 dell'identificativo UTF-8 del nodo. Anche senza MCP, `python3 framework/graph_curator/agent_access.py --node RP-019` legge il vicinato pubblico, mentre `--query` e `--field` controllano la ricerca. Per leggere posizione, punteggio, qualificazione, limite e prova decisiva su entrambi gli obiettivi, usare `legend_compound` con `brief=true`. Dal composto si può seguire l’identificativo del dossier fino ai PMID citati. Per i documenti integrati il rimando porta alla riga della revisione consultata. Ogni studio indicizzato con una scheda di evidenza offre anche i riscontri e le qualificazioni disponibili. Il parametro opzionale `--atlas-dir` usa un sito costruito localmente. Il confronto con Graphify si può ripetere indicizzando i moduli del curatore con l’estrattore di codice locale e interrogandoli con il suo MCP.

Nel laboratorio con SDK MCP già installato, registrare il server Claude Code dalla radice del progetto con `claude mcp add --scope local --transport stdio legend_atlas -- /percorso/laboratorio/files/graph-curation/bin/public-atlas/venv/bin/python /percorso/laboratorio/files/graph-curation/bin/public-atlas/agent_access.py`. Una nuova finestra del laboratorio vede il server del progetto anche in un worktree collegato. `claude mcp get legend_atlas` mostra la connessione. Se la sessione usa una configurazione MCP isolata, è disponibile il comando Python.

La pubblicazione su Pages ricostruisce la mappa dalla revisione distribuita. Per ripristinare il servizio nel laboratorio che pubblica il sito, aggiungere `--publish-atlas` al comando di installazione. Il curatore controlla le fonti ogni dieci minuti e la sincronizzazione pubblica verifica i cambiamenti ogni ora. Sul laboratorio abilitato alla pubblicazione, `sync_pages.py` trasferisce le istantanee scientifiche e le annotazioni ancora valide attraverso il controllo pubblico del repository. Le modifiche allo stato di una fonte rendono superata la relativa annotazione. L’indice pubblico conserva le schede di ricerca, i riferimenti bibliografici e le fonti del repository. I testi integrali acquisiti dal laboratorio restano nel catalogo locale.

Il confronto di lettura si ripete con `python3 framework/graph_curator/compare_readings.py Ganaxolone --slot 1`. Lo stesso modello riceve le due righe già filtrate del registro, la scheda integrale e la sintesi in sessioni indipendenti. Otto campi vengono valutati per corrispondenza alla fonte. I tempi includono l’avvio della sessione. I conteggi del provider includono il contesto e distinguono i token in cache. La prova riguarda il recupero di campi dopo aver individuato i documenti.

Le schede dei composti e `legend_history` mostrano posizione, score e qualificazione separati per obiettivo e giro, dalle istantanee disponibili nel laboratorio. Periodi consecutivi con valori identici vengono raggruppati. Un giro mancante interrompe il periodo. Ogni istantanea ha un’impronta SHA-256 verificabile in `storia/fonti.json`.

Ogni studio indicizzato ha una scheda pubblica in `fonti/PMID<numero>.html` con tutti i passaggi registrati. `legend_evidence` accetta `status`, `offset` e `limit` per leggere una pagina di risultati oppure distinguere i passaggi indicati come trovati o soltanto cercati. Il tipo di superficie e il rapporto tra pannello e testo provengono dal registro.

Per cercare nelle fonti pubbliche usare `legend_sources(query, scope, limit)`. La pagina e il server MCP interrogano gli stessi dati con impronta di integrità. Ogni risultato specifica se deriva dal percorso o da un identificativo associato. Per una molecola assente dalla graduatoria, la risposta di `legend_compound` può includere i documenti ADV che la nominano nel percorso.

Per confrontare i contributi dei sei criteri e gli estremi plausibili riportati nella rubrica, aprire «Da cosa dipende il punteggio» nella scheda del composto. Nel server MCP, `legend_compound` accetta `scenarios=true` e `legend_rankings` accetta lo scenario `base`, `meccanismo_preclinico` o `accesso_e_fattibilita`. Entrambi gli obiettivi mantengono una graduatoria distinta.

Le pagine pubbliche confrontano la propria revisione con `revisione.json` all’apertura e ogni dieci minuti mentre la scheda è visibile. L’avviso permette di ricaricare conservando il percorso, la ricerca o il nodo indicati nell’indirizzo.
