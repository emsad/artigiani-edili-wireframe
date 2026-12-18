# Pagine interne v2: stesso stile della home (hero scura stessa altezza, sezioni premium). 17/12
SIGNS_G = [("Gocciola dalle giunture", "Quando piove l'acqua esce dove i pezzi si uniscono."), ("Si è staccata o piega", "Le staffe hanno ceduto e la grondaia non scarica più bene."),
           ("Trabocca", "È piena di foglie o il tubo è chiuso: l'acqua scende sul muro."), ("Macchie sulla facciata", "Muffa, intonaco rovinato, umidità in casa: spesso la colpa è della grondaia.")]
SIGNS_T = [("Macchie sul soffitto", "Aloni o muffa nelle stanze sotto il tetto."), ("Coppi rotti o spostati", "Si vedono anche da terra, dopo il vento o la neve."),
           ("Gocce quando piove", "L'acqua entra in soffitta o in camera."), ("Muschio e sporco", "I coppi trattengono acqua e si rovinano prima.")]

def signs(kicker, title, lead, items, okidx=-1):
    sg = "".join(f'<div class="card sgn rv d{i}">{ph("FOTO · " + a.lower(), "4/3", "ok" if i==okidx else "miss")}<span class="sn">0{i+1}</span><h3>{a}</h3><p class="mut">{b}</p></div>' for i, (a, b) in enumerate(items))
    return f'<section class="sec soft"><div class="wrap"><div class="head rv hsplit"><div>{K(kicker)}<h2 style="margin:0">{title}</h2></div><p class="lead">{lead}</p></div><div class="grid g4 signs">{sg}</div></div></section>'

def checksec(kicker, title, items, img, note="", soft=False, flip=False):
    txt = f'<div class="rv vc">{K(kicker)}<h2>{title}</h2><ul class="check">{"".join(f"<li>{w}</li>" for w in items)}</ul>{note}</div>'
    pic = f'<div class="rv d1 fill">{ph(img, "auto", "miss")}</div>'
    return f'<section class="sec{" soft" if soft else ""}"><div class="wrap grid g2 bal">{pic + txt if flip else txt + pic}</div></section>'

def stepsec(title="Come funziona", items=STEPS, soft=False):
    return f'<section class="sec{" soft" if soft else ""}"><div class="wrap"><div class="head rv">{K("Passo dopo passo")}<h2>{title}</h2></div>{steps(items)}</div></section>'

def chi2():
    tl = [("2008", R("Il primo cantiere: inizio come muratore a Trieste.")), (R("20XX"), R("Metto su la mia squadra e inizio a lavorare su tetti e grondaie.")),
          (R("20XX"), R("Arrivano i lavori in casa: bagni, pavimenti, pittura, cartongesso.")), ("2027", "Nasce Artigiani Edili: il mio nome e la mia faccia su ogni lavoro.")]
    t = "".join(f'<li class="rv"><b>{a}</b><span>{b}</span></li>' for a, b in tl)
    pr = [("Seguo io ogni cantiere", "Dal primo sopralluogo all'ultimo giorno di lavoro: il tuo riferimento sono io."),
          ("Dico quello che serve davvero", "Se basta riparare, non ti propongo di rifare tutto."),
          ("Rispetto la tua casa", R("Proteggiamo mobili e pavimenti, e alla fine puliamo.")),
          ("Parlo chiaro", "Ti spiego il lavoro con parole semplici, e il prezzo lo sai prima.")]
    return (dhero("Chi è Mario", 'Sono Mario.<br><span class="acc">Da 18 anni</span><br>sistemo case', "Tetti, grondaie e lavori in casa a Udine, Trieste e Gorizia. Quando chiami, rispondo io. Quando lavoriamo a casa tua, ci sono io.",
                  "FOTO DI SFONDO · ritratto di Mario in cantiere, orizzontale, zona scura a sinistra per il testo",
                  "Mario Campilongo, titolare", f"{O('Niente centralini')} e niente ditte esterne: al telefono, al sopralluogo e in cantiere trovi sempre lui.") +
            vidsec("Il video", "Ciao, sono Mario.<br>Ti racconto chi sono.", "In un minuto e mezzo: i miei 18 anni di lavoro, dove lavoro e cosa posso fare per casa tua.", "Video principale: chi è Mario, i suoi 18 anni, dove lavora, i tre servizi") +
            f'''<section class="sec soft"><div class="wrap grid g2 bal"><div class="rv vc">{K("La mia storia")}<blockquote class="q">{R("«Frase di Mario sul perché fa questo lavoro.»")}</blockquote>
<p>{R("Qui va la storia di Mario in 2-3 paragrafi: come ha iniziato, cosa ha imparato in 18 anni, perché ha deciso di mettere il suo nome e la sua faccia su ogni lavoro. Testo da scrivere con i suoi vocali.")}</p>
<p>Oggi lavoro con la mia squadra nelle province di Udine, Trieste e Gorizia. Facciamo tetti e grondaie, e lavori in casa: bagni, pavimenti, piastrelle, cartongesso, pittura e demolizioni.</p></div>
<div class="rv d1 vc"><ol class="tl">{t}</ol></div></div></section>''' +
            darknums("Come lavoro", "Le mie quattro regole,<br>in ogni casa.", pr, "FOTO · Mario al lavoro, verticale", ("Chiama Mario", TELH)) +
            checksec("La mia squadra", "Una squadra sola, la mia.", [R("Siamo in X persone: muratori, piastrellisti, pittori. Lavoriamo insieme da anni."), O("Lavori in quota con linea vita e dispositivi di sicurezza"), R("Assicurazione per i danni durante il lavoro"), O("Garanzia scritta sui lavori")],
                     "FOTO · Mario con la squadra in cantiere, con il furgone e il nuovo logo", flip=True) +
            jcar([("Ada Covassi", "Gorizia", "Tetto", "ok"), ("Giuliana", "Pocenia (UD)", "Tetto", "ok"), ("Sergio Micheli", "Monfalcone", "Tetto", "ok"), ("Germana", "Gradisca d'Isonzo", "Tetto", "ok")], "Cosa dicono di me<br>i clienti.", "Clienti") +
            testi() + zonemap() + formb("Vuoi conoscermi? Scrivimi."))

def grondaie2():
    what = ["Ripariamo le giunture che perdono", "Cambiamo solo il pezzo rovinato", "Sistemiamo o cambiamo le staffe", "Puliamo grondaie e pluviali", "Montiamo grondaie nuove, quando serve davvero"]
    usp = [("Non la cambiamo tutta", "Se è rotto un pezzo, cambiamo quel pezzo. Non ti chiediamo di rifare tutto se non serve."),
           ("Ponteggio solo dove serve", "Lo montiamo solo nella zona da riparare. Così spendi meno."),
           (O("Garanzia 20 anni"), O("Sulla sigillatura usiamo un sistema brevettato: la riparazione è garantita 20 anni.")),
           ("Prezzo chiaro, pratiche a noi", "Nessuna sorpresa sul prezzo. Le pratiche le prepariamo noi.")]
    jobs = [("Dina", R("paese?"), "Grondaia", "ok"), ("Cliente", R("nome e paese?"), "Grondaia", "ok")] + [(n, R("paese?"), "Grondaia", "ok") for n in ["Daniela", "Pietro", "Alberto", "Elvino", "Emilia"]] + [("Nuovo lavoro", "Udine o Trieste", "Grondaia", "miss")]
    return (dhero("Riparazione grondaie · Udine, Trieste, Gorizia", 'La grondaia perde?<br><span class="acc">La ripariamo</span><br>senza cambiarla', "Cambiamo solo il pezzo rovinato e montiamo il ponteggio solo dove serve. Così l'acqua torna a scendere dove deve, e tu spendi meno.",
                  "FOTO DI SFONDO · Mario su una grondaia, con la linea vita, orizzontale",
                  "6 clienti raccontano il lavoro in video", "Ripariamo grondaie nelle case di Udine, Trieste e Gorizia. Il sopralluogo lo fa Mario.", (O("20 anni"), "di garanzia")) +
            vidsec("Il video", "Guarda come ripariamo<br>una grondaia.", "Mario ti mostra il lavoro, passo per passo.", "Video grondaie: come Mario ripara una grondaia (da rigirare: il video attuale dice Salva Grondaie)", "redo") +
            signs("I segnali", "Ti succede una di queste cose?", "Se la grondaia non scarica bene, l'acqua rovina muri e facciata. Prima la sistemi, meno spendi.", SIGNS_G) +
            checksec("Cosa facciamo", "Sistemiamo la grondaia,<br>pezzo per pezzo.", what, "FOTO · Mario al lavoro su una grondaia, con la linea vita", nR("Materiali che usa Mario (lamiera, rame, PVC?) e se interviene anche d'urgenza.")) +
            darknums("Perché chiamare Mario", "Ripariamo, non<br>cambiamo tutto.", usp, "FOTO · dettaglio di una grondaia riparata, verticale") +
            stepsec(soft=True) +
            jcar(jobs, "Grondaie riparate,<br>clienti contenti.") + callband() +
            testi() + zonemap() +
            faq([("Quanto costa riparare una grondaia?", "Dipende da quanto è lunga e da cosa si è rotto. Vengo a vedere e ti faccio un preventivo chiaro, senza impegno."),
                 ("Serve per forza il ponteggio?", "No. Lo montiamo solo nella parte da riparare, e a volte non serve proprio."),
                 ("Quanto tempo ci vuole?", R("Una riparazione di solito si fa in un giorno.")),
                 ("Venite anche d'urgenza, quando piove?", R("Sì, se possibile veniamo a vedere nei giorni successivi alla chiamata.")),
                 ("Conviene riparare o cambiare la grondaia?", "Quasi sempre conviene riparare. Te lo dico al sopralluogo, guardando la grondaia.")]) +
            formb("Grondaia rotta? Scrivi a Mario", "Grondaie", soft=True))

def tetti2():
    packs = [("A secco", "Cambiamo i coppi rotti e fissiamo le tegole con la schiuma.", "12 anni", "2 controlli", False),
             ("A scacchiera", "Cambiamo i coppi rotti e fissiamo con la schiuma le file di coppi sopra e sotto.", "20 anni", "4 controlli", True),
             ("Super", "Cambiamo tutti i coppi rotti e fissiamo con la schiuma ogni singolo coppo.", "25 anni", "5 controlli", False)]
    pk = "".join(f'<div class="pack rv d{i}{" top" if t else ""}">{"<span class=tg>La più scelta</span>" if t else ""}<span class="sn">0{i+1}</span><h3>{n}</h3><p class="mut">{d}</p><ul><li>Per tetti da 70 a 140 mq</li><li>{O("Garanzia " + g)}</li><li>{O(c + " negli anni dopo il lavoro")}</li></ul><a class="btn {"p" if t else "s"}" href="#modulo">Chiedi un preventivo</a></div>' for i, (n, d, g, c, t) in enumerate(packs))
    why = [("Senza ponteggi", O("Lavoriamo in sicurezza con linea vita e imbragature: niente ponteggi intorno a casa.")),
           ("Casa protetta anche se piove", O("Durante i lavori il tetto resta coperto: in casa non entra acqua.")),
           ("Pochi giorni di lavoro", O("Iniziamo entro 5-8 giorni lavorativi dal sì e finiamo in 3-5 giorni.")),
           ("Un solo referente", "Ti segue Mario dall'inizio alla fine. Non devi chiamare nessun altro.")]
    jobs = [("Ada Covassi", "Gorizia", "Tetto", "ok"), ("Sergio Micheli", "Monfalcone", "Tetto", "ok"), ("Germana", "Gradisca d'Isonzo", "Tetto", "ok"),
            ("Giuliana", "Pocenia (UD)", "Tetto", "ok"), ("Antonio", R("paese?"), "Tetto", "ok"), ("Cristina", R("paese?"), "Tetto", "ok")]
    return (dhero("Riparazione tetti · Udine, Trieste, Gorizia", f'Tetto sistemato<br><span class="acc">in {O("5 giorni")}</span><br>{O("senza ponteggi")}', f"Ti entra acqua dal tetto? Cambiamo i coppi rotti e li fissiamo bene, per fermare le infiltrazioni. Senza rifare tutto il tetto: {O('risparmi fino al 70%')}.",
                  "FOTO DI SFONDO · Mario sul tetto, orizzontale, zona scura a sinistra",
                  "9 clienti con foto prima e dopo", f"Tetti sistemati a Gorizia, Monfalcone, Gradisca e Pocenia. {O('Lavoro finito in 3-5 giorni.')}", (O("25 anni"), "di garanzia, fino a")) +
            vidsec("Il video", "Guarda come lavoriamo<br>sul tetto.", "Mario ti mostra il lavoro da vicino, sul tetto.", "Video tetti: come Mario lavora sul tetto (da rigirare: il video attuale dice Salva Tetto)", "redo") +
            signs("I segnali", "I segnali da non ignorare", "Un coppo rotto oggi è un soffitto da rifare domani. Prima intervieni, meno spendi.", SIGNS_T, 1) +
            f'<section class="sec"><div class="wrap"><div class="head rv hsplit"><div>{K("Le soluzioni")}<h2 style="margin:0">Tre modi per sistemare<br>il tuo tetto</h2></div><p class="lead">Al sopralluogo Mario ti dice quale serve davvero. Il prezzo lo sai prima di firmare e non cambia.</p></div><div class="packs">{pk}</div><p class="mut rv" style="margin-top:24px">Il tetto è più grande di 140 mq? {O("Il costo non raddoppia: per un tetto da 150 a 300 mq sale dal 12% al 17%.")}</p></div></section>' +
            darknums("Perché chiamare Mario", "Un tetto sistemato,<br>senza pensieri.", why, "FOTO · Mario sul tetto con la linea vita, verticale") +
            checksec("Per chi è", "È il lavoro giusto per te se…", ["Il tetto ha bisogno di manutenzione, non va rifatto da zero", "Sei il proprietario di casa, o decidi tu insieme alla famiglia", "Vuoi sapere il prezzo prima, bloccato e tutto incluso", O("Vuoi iniziare entro 5-8 giorni lavorativi dal tuo sì")], "FOTO · tetto finito visto dall'alto (c'è nelle 9 foto dopo)", soft=True, flip=True) +
            jcar(jobs, "Tetti sistemati,<br>clienti contenti.") + callband() +
            testi() + zonemap() +
            faq([("Come calcolo i metri quadri del mio tetto?", "Basta moltiplicare la lunghezza per la larghezza della casa. Per una misura più precisa ci pensa Mario al sopralluogo."),
                 ("Se il tetto è il doppio, costa il doppio?", O("No. Per un tetto da 150 a 300 mq il costo sale dal 12% al 17%.")),
                 ("Serve rifare tutto il tetto?", "Spesso no. Se la struttura è buona, basta cambiare i coppi rotti e fissarli."),
                 ("Posso avere le detrazioni fiscali?", O("Sì, per alcuni lavori. Te lo diciamo al sopralluogo.")),
                 ("Cosa succede se piove durante i lavori?", O("Il tetto resta sempre coperto: in casa non entra acqua."))]) +
            formb("Problemi al tetto? Scrivi a Mario", "Tetto", soft=True))

def casa2():
    srv = [("Bagni", "Rifacciamo il bagno da zero o cambiamo solo quello che serve."), ("Pavimenti e piastrelle", "Posa di pavimenti nuovi, dentro e fuori casa."),
           ("Pittura", f"Pareti interne e facciate, {R('con prodotti a basso odore')}."), ("Cartongesso e controsoffitti", "Pareti, nicchie e controsoffitti su misura."),
           ("Demolizioni", "Togliamo muri, pavimenti e rivestimenti vecchi."), (O("Impianti idraulici ed elettrici"), O("Li facciamo noi o con chi?"))]
    sv = "".join(f'<div class="card sgn rv d{i%3}">{ph("FOTO · lavoro finito: " + html.escape(a if "<" not in a else "impianti"), "4/3", "miss")}<span class="sn">0{i+1}</span><h3>{a}</h3><p class="mut">{b}</p></div>' for i, (a, b) in enumerate(srv))
    key = [("Un solo referente", "Ti segue Mario. Muratori, piastrellisti e pittori li coordiniamo noi."), ("La nostra squadra", "Lavori fatti dalla nostra squadra, non da ditte prese al momento."),
           ("Preventivo dettagliato", "Costi concordati prima. Ogni modifica la facciamo solo se la approvi tu."), (O("Le pratiche le seguiamo noi"), O("Permessi e documenti: ci pensiamo noi."))]
    jobs = [("Cliente", "paese", "Bagno", "miss"), ("Cliente", "paese", "Pavimento", "miss"), ("Cliente", "paese", "Pittura", "miss"), ("Cliente", "paese", "Cartongesso", "miss")]
    return (dhero("Lavori in casa · Udine, Trieste, Gorizia", 'Bagno, pavimenti<br><span class="acc">o pareti</span><br>da rifare?', "Ci pensa Mario, chiavi in mano. Un solo referente per tutto il lavoro: ti dico cosa facciamo, quanto costa e quando finiamo.",
                  "FOTO DI SFONDO · bagno o soggiorno rifatto, orizzontale, zona scura a sinistra",
                  "Chiavi in mano", "Bagni, pavimenti, piastrelle, pittura, cartongesso e demolizioni. Tu non devi coordinare nessuno.", ("1 solo", "referente: Mario")) +
            f'<section class="sec" style="padding-bottom:0"><div class="wrap"><p class="alert">Questa pagina dipende dal piano strategico: se scegliamo 2 o 3 lavori su cui puntare (per esempio bagni e pavimenti), la pagina si concentra su quelli. Oggi non abbiamo foto né video dei lavori in casa.</p></div></section>' +
            vidsec("Il video", "Guarda un nostro<br>cantiere.", "Mario ti porta dentro un lavoro vero, dall'inizio alla fine.", "Video lavori in casa: Mario racconta un bagno o un pavimento rifatto") +
            f'<section class="sec soft"><div class="wrap"><div class="head rv hsplit"><div>{K("Cosa facciamo")}<h2 style="margin:0">Cosa facciamo in casa</h2></div><p class="lead">Scegli il lavoro: lo facciamo con la nostra squadra, dall\'inizio alla fine.</p></div><div class="grid g3">{sv}</div></div></section>' +
            darknums("Chiavi in mano", "Chiavi in mano<br>vuol dire che…", key, "FOTO · Mario e la squadra durante un lavoro in casa, verticale") +
            stepsec(soft=True) +
            jcar(jobs, "Lavori in casa,<br>prima e dopo.") + callband("Vuoi rinnovare casa?") +
            testi() + zonemap() +
            faq([("Quanto tempo ci vuole per rifare un bagno?", R("Di solito tra 1 e 2 settimane, dipende dal lavoro.")),
                 ("Posso stare in casa durante i lavori?", R("Sì, nella maggior parte dei casi. Organizziamo il lavoro per darti meno fastidio possibile.")),
                 ("Fate anche lavori piccoli, come una sola stanza?", R("Sì. Anche una parete da pitturare o un pavimento di una stanza.")),
                 ("Pensate voi alle pratiche?", O("Sì, permessi e documenti li seguiamo noi.")),
                 ("Ci sono bonus per questi lavori?", R("Per alcuni lavori sì. Te lo diciamo al sopralluogo."))]) +
            formb("Vuoi rinnovare casa? Scrivi a Mario", "Bagno", soft=True))

def lavori2():
    withba = [j for j in JOBS if j[5]]
    def card(n, place, c, t, vid, bef):
        pl = place or R("paese?"); tl = TN.get(t) if t else R("che lavoro?")
        out = '<span class="note tbc" style="margin:0">Fuori zona: lo teniamo?</span>' if c == "altro" else ""
        return f'<article class="job lite" data-t="{t or "nd"}" data-c="{c}">{ba(n, pl, tl)}{out}</article>'
    cards = "".join(card(*j) for j in withba)
    cards += f'<article class="job lite miss" data-t="casa" data-c="ts"><div>{ph("MANCANO · nuovi lavori a Trieste e lavori in casa (bagni, pavimenti, pittura, cartongesso)", "4/3", "miss")}</div></article>'
    vids = [phone(n, p or R("paese?"), TN.get(t) if t else R("che lavoro?")) for n, p, c, t, v, b in JOBS if v]
    ft = "".join(f'<button data-f="t" data-v="{v}" aria-pressed="{str(v=="tutti").lower()}">{l}</button>' for v, l in [("tutti", "Tutti i lavori"), ("tetti", "Tetti"), ("grondaie", "Grondaie"), ("casa", "Lavori in casa")])
    fc = "".join(f'<button data-f="c" data-v="{v}" aria-pressed="{str(v=="tutte").lower()}">{l}</button>' for v, l in [("tutte", "Tutte le zone"), ("ud", "Udine"), ("ts", "Trieste"), ("go", "Gorizia")])
    return (dhero("Lavori fatti e recensioni", 'Lavori veri,<br><span class="acc">clienti veri.</span>', "Ogni lavoro con le foto prima e dopo, scattate dallo stesso punto, e il cliente che racconta com'è andata. Scegli il lavoro o la zona.",
                  "FOTO · un lavoro finito bello (tetto o grondaia), orizzontale",
                  "Foto prima e dopo, dallo stesso punto", "Trascina la linea per vedere la differenza. Premi play per sentire il cliente.", ("17", "clienti in video"), '<a class="btn p" href="#lavori">Guarda i lavori</a>') +
            f'<section class="sec" id="lavori"><div class="wrap"><div class="head rv hsplit"><div>{K("Prima e dopo")}<h2 style="margin:0">Scegli il lavoro o la zona</h2></div><div><div class="filters" role="group" aria-label="Tipo di lavoro">{ft}</div><div class="filters" role="group" aria-label="Zona">{fc}</div></div></div>'
            f'<div class="jobs lim" style="margin-top:8px">{cards}</div><p style="text-align:center;margin-top:36px"><button class="btn s" data-more>Mostra altri lavori</button></p>{nR("Ogni mese qui si aggiungono i lavori nuovi. 8 clienti senza paese: da chiedere a Mario.")}</div></section>' +
            f'<section class="sec dark"><div class="wrap"><div class="head rv hsplit"><div>{K("Videotestimonianze")}<h2 style="margin:0">Ascolta i clienti.</h2></div><p class="lead">Premi play: ogni cliente racconta in un minuto com\'è andato il lavoro a casa sua.</p></div>{phones(vids)}</div></section>' +
            reviews("Cosa dicono i clienti su Google", f'<p style="margin-top:18px"><a class="btn s" href="#">Lascia una recensione a Mario</a></p>') +
            formb("Il prossimo lavoro può essere a casa tua"))

CITY2 = {
    "udine": dict(
        lead="A Udine e in provincia piove tanto: grondaie e tetti lavorano più che altrove. Chiami, vengo a vedere e ti dico cosa serve e quanto costa.",
        card=("Udine città e provincia", "Dalla pianura alla collina. Il sopralluogo lo faccio io, a casa tua."),
        svc=["Grondaie piene o che perdono: le ripariamo senza cambiarle tutte.", "Coppi rotti dopo temporali e neve: fermiamo le infiltrazioni.", "Bagni, pavimenti, pittura e cartongesso, chiavi in mano."],
        probs=[("Grondaie che traboccano", "Con tanta pioggia, foglie e sporco chiudono grondaie e pluviali. L'acqua scende sul muro e rovina la facciata."),
               ("Acqua in casa dopo i temporali", "I temporali forti spostano i coppi. L'acqua entra piano piano e te ne accorgi quando vedi la macchia sul soffitto."),
               ("Neve e gelo in collina", "Il peso della neve e il gelo rompono i coppi e piegano le grondaie."),
               ("Muri umidi nelle case vecchie", "Muffa e intonaco che si stacca: spesso la colpa è l'acqua che non scarica bene.")],
        img="FOTO · grondaia piena o coppi rotti dopo un temporale (foto vera, da scattare)",
        local_t="Conosciamo le case<br>del Friuli.",
        local="Lavoriamo a Udine città e nei paesi della provincia: case in centro, villette, case di campagna. Abbiamo già sistemato il tetto di Giuliana a Pocenia, e lei lo racconta in video.",
        faq=[("Lavorate anche nelle case di campagna?", R("Sì, anche case vecchie e rustici. Vengo a vedere e ti dico cosa serve.")),
             ("Quando conviene controllare grondaie e tetto?", "Prima dell'autunno, quando arrivano le piogge forti. E dopo ogni temporale grosso, se vedi coppi spostati o macchie sul soffitto.")]),
    "trieste": dict(
        lead="A Trieste la bora sposta i coppi e stacca le grondaie. Chiami, vengo a vedere e ti dico cosa serve e quanto costa. In città e sul Carso.",
        card=("Trieste città e Carso", "Palazzi in centro, case sul Carso, villette vicino al mare: conosco i problemi di ognuna."),
        svc=["Grondaie staccate dalla bora: le fissiamo e cambiamo solo il pezzo rotto.", "Coppi spostati dal vento: li rimettiamo a posto e li fissiamo bene.", "Bagni, pavimenti, pittura e cartongesso, chiavi in mano."],
        probs=[("Coppi spostati dalla bora", "Dopo una giornata di bora forte i coppi si muovono e lasciano passare l'acqua."),
               ("Grondaie staccate dal vento", "Il vento tira le grondaie e piega le staffe. Se non le sistemi subito, si staccano del tutto."),
               ("Salsedine vicino al mare", "L'aria di mare rovina più in fretta grondaie, staffe e lamiere."),
               ("Tetti alti in centro", "Palazzi alti e strade strette: serve chi sa lavorare in sicurezza, con la linea vita.")],
        img="FOTO · tetto di Trieste con coppi spostati, o grondaia staccata (foto vera, da scattare)",
        local_t="Conosciamo le case<br>di Trieste.",
        local="Trieste ha case diverse da tutte le altre: palazzi vecchi in centro, case sul Carso, villette vicino al mare. Ogni casa ha i suoi problemi, e noi sappiamo come sistemarli.",
        faq=[("Lavorate anche nei condomini del centro?", R("Sì. Se serve, parliamo noi con l'amministratore del condominio.")),
             ("Dopo la bora, quanto in fretta venite?", R("Di solito entro pochi giorni. Se ti entra acqua in casa, cerchiamo di venire prima."))]),
    "gorizia": dict(
        lead="A Gorizia, Monfalcone e Gradisca abbiamo già sistemato tanti tetti. Chiami, vengo a vedere e ti dico cosa serve e quanto costa.",
        card=("Gorizia, Isontino e Monfalcone", "Dal Collio fino al mare. Qui abbiamo già tanti clienti contenti."),
        svc=["Grondaie piene di foglie o che perdono: le ripariamo senza cambiarle tutte.", "Coppi vecchi e rotti: li cambiamo e fermiamo le infiltrazioni.", "Bagni, pavimenti, pittura e cartongesso, chiavi in mano."],
        probs=[("Coppi vecchi che si rompono", "Tante case della zona hanno tetti di molti anni fa. Con il tempo i coppi diventano fragili e si rompono."),
               ("Acqua in casa dopo i temporali", "Basta un coppo spostato e l'acqua entra in soffitta o in camera."),
               ("Grondaie piene di foglie", "Vicino a colline, alberi e vigneti, le foglie chiudono grondaie e pluviali."),
               ("Muschio sul tetto", "Nelle zone umide il muschio trattiene l'acqua e rovina i coppi prima del tempo.")],
        img="FOTO · tetto di Ada a Gorizia, prima del lavoro (c'è già)",
        local_t="Abbiamo già lavorato<br>vicino a te.",
        local="A Gorizia, Monfalcone e Gradisca d'Isonzo abbiamo già sistemato diversi tetti. Ada, Sergio, Germana e Flaviano raccontano in video com'è andata.",
        faq=[("Lavorate anche nel Collio e a Grado?", "Sì, in tutta la provincia di Gorizia, dal Collio fino al mare."),
             ("Avete già lavorato vicino a me?", "Guarda i lavori qui sopra: Gorizia, Monfalcone e Gradisca d'Isonzo. Se abiti vicino, Mario ti può mostrare altre foto.")]),
}

def city2(key):
    d = CITIES[key]; c = CITY2[key]; n = d["name"]
    sv = [("riparazione-grondaie.html", "Grondaie"), ("riparazione-tetti.html", "Tetti"), ("ristrutturazioni.html", "Lavori in casa")]
    svc = "".join(f'<a class="card sgn rv d{i}" href="{h}" style="text-decoration:none">{ph("FOTO · " + t.lower(), "4/3", "miss")}<span class="sn">0{i+1}</span><h3>{t} a {n}</h3><p class="mut">{c["svc"][i]}</p><u>Scopri di più →</u></a>' for i, (h, t) in enumerate(sv))
    jobs = [(a, b, cc, s) for a, b, cc, s in d["jobs"]] + [("Nuovo lavoro", n, "Tetto, grondaia o casa", "miss") for _ in range(d["need"])]
    if key == "gorizia": jobs.insert(0, ("Flaviano", "Gorizia", R("che lavoro?"), "ok"))
    have = len(d["jobs"]) + (1 if key == "gorizia" else 0)
    return (dhero(f"Impresa edile a {n}", f'Tetti, grondaie<br><span class="acc">e lavori in casa</span><br>a {n}', c["lead"],
                  f"FOTO DI SFONDO · scorcio riconoscibile di {n} o un cantiere della zona, orizzontale",
                  c["card"][0], c["card"][1]) +
            f'<section class="sec"><div class="wrap"><div class="head rv hsplit"><div>{K("Cosa facciamo")}<h2 style="margin:0">Cosa facciamo a {n}</h2></div><p class="lead">Tetti, grondaie e lavori in casa. Scegli il lavoro: ti spieghiamo come lo facciamo, con le foto dei lavori veri.</p></div><div class="grid g3">{svc}</div></div></section>' +
            darknums(f"I problemi di {n}", f"I problemi più comuni<br>a {n}.", c["probs"], c["img"]) +
            f'''<section class="sec"><div class="wrap grid g2 bal"><div class="rv vc">{K("Un artigiano della zona")}<h2>{c["local_t"]}</h2><p class="lead">{c["local"]}</p><ul class="check"><li>Arriviamo prima per il sopralluogo</li><li>Conosciamo le case e il clima della zona</li><li>Se serve, torniamo a controllare il lavoro</li></ul></div>
<div class="rcard rv d1">{K(f"Dove lavoriamo in {d['prov']}")}<h3 style="font-size:24px">I comuni dove andiamo più spesso</h3><p>{R(d["comuni"])}</p>{nR("Elenco dei comuni dove lavora Mario, da confermare.")}</div></div></section>''' +
            jcar(jobs, f"Lavori fatti in {d['prov']}.", lead=f"Clienti della tua zona, con le foto prima e dopo. Premi play per sentirli." + (f" {R(f'Oggi ne abbiamo {have}: servono lavori nuovi girati a {n}.')}" if d["need"] else "")) + callband(f"Abiti a {n} o vicino?") +
            testi() + zonemap(f"Lavoriamo a {n}, e non solo.", here=key) +
            faq(c["faq"] + [(f"Venite anche nei paesi intorno a {n}?", f"Sì, in tutta la {d['prov']}. {R('Nei comuni più lontani il sopralluogo è comunque gratuito.')}"),
                 (f"In quanto tempo venite a vedere a {n}?", R("Di solito entro pochi giorni dalla chiamata.")),
                 ("Fate anche lavori piccoli?", R("Sì, anche una grondaia che gocciola o qualche coppo rotto.")),
                 ("Chi viene a fare il lavoro?", "La squadra di Mario, e il cantiere lo segue lui.")], f"Domande da {n}") +
            formb(f"Chiedi un preventivo a {n}", soft=True))

def contatti2():
    cards = [("Chiama Mario", TEL, TELH, "Rispondo io."), ("Scrivi su WhatsApp", O("numero da confermare"), WA, "Puoi mandarmi anche le foto del problema."), ("Email", R("info@dominio-nuovo.it"), "#", "Se preferisci scrivere con calma.")]
    cc = "".join(f'<a class="card sgn rv d{i}" href="{h}" style="text-decoration:none"><div class="ico">ICONA</div><span class="sn">0{i+1}</span><h3>{a}</h3><p style="font-size:22px;font-weight:700">{b}</p><p class="mut">{c}</p></a>' for i, (a, b, h, c) in enumerate(cards))
    return (dhero("Contatti", 'Parla<br><span class="acc">direttamente</span><br>con Mario', f"{O('Niente centralino.')} Chiamami, scrivimi su WhatsApp o compila il modulo: ti richiamo io.",
                  "FOTO DI SFONDO · Mario al telefono in cantiere, orizzontale",
                  f"Chiama {TEL}", "Al telefono rispondo io. Se sono sul tetto, ti richiamo appena scendo.", (O("24 ore"), "per richiamarti"), f'<a class="btn p" href="{TELH}">Chiama Mario</a>') +
            f'<section class="sec"><div class="wrap"><div class="head rv hsplit"><div>{K("Come preferisci")}<h2 style="margin:0">Tre modi per<br>parlare con Mario</h2></div><p class="lead">Scegli quello più comodo per te. Rispondo sempre io.</p></div><div class="grid g3">{cc}</div></div></section>' +
            formb("Chiedi un preventivo senza impegno", soft=True) +
            f'''<section class="sec"><div class="wrap grid g2 bal"><div class="rv vc">{K("Dove siamo")}<h2>Sede a Trieste,<br>lavoriamo in tre province.</h2><p>{O("Sede: Trieste, indirizzo da scegliere (Via della Cereria 12 o Via del Veltro 21)")}</p><p>{R("Orari: lunedì–venerdì 8–18, sabato 8–12")}</p><p>Lavoriamo nelle province di Udine, Trieste e Gorizia.</p></div>
<div class="rv d1 fill">{ph("MAPPA · sede e zone servite", "auto")}</div></div></section>''')

def grazie2():
    return dhero("Richiesta inviata", 'Grazie!<br><span class="acc">Ti richiamo</span><br>io.', f"Ho ricevuto la tua richiesta. Ti chiamo {O('entro 24 ore')} per capire cosa ti serve e fissare il sopralluogo.",
                 "FOTO DI SFONDO · Mario sorridente (una delle foto da solo), orizzontale",
                 "Intanto guarda i lavori fatti", "Pagina fuori dalle 10: serve per contare le richieste che arrivano dagli annunci.", (O("24 ore"), "per richiamarti"), '<a class="btn p" href="lavori-e-recensioni.html">Guarda i lavori</a>', straddle=False)

for _slug, _f in [("chi-e-mario.html", chi2), ("riparazione-grondaie.html", grondaie2), ("riparazione-tetti.html", tetti2), ("ristrutturazioni.html", casa2),
                  ("lavori-e-recensioni.html", lavori2), ("contatti.html", contatti2), ("grazie.html", grazie2)]:
    PAGES[_slug] = (PAGES[_slug][0], PAGES[_slug][1], _f)
for _k in CITIES:
    _s = f"impresa-edile-{_k}.html"
    PAGES[_s] = (PAGES[_s][0], PAGES[_s][1], (lambda k=_k: city2(k)))
