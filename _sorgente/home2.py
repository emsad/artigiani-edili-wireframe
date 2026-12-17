# Nuova home: impaginazione presa dal template di riferimento (solo struttura, in wireframe)

def tabs_block():
    T = [
        ("grondaie", "Grondaie", "La grondaia perde o si è staccata?", "La ripariamo senza cambiarla tutta: sostituiamo solo il pezzo rovinato e montiamo il ponteggio solo dove serve.",
         ["Riparazione delle giunture", "Cambio del pezzo rovinato", "Pulizia di grondaie e pluviali"], "riparazione-grondaie.html", ph("FOTO · grondaia riparata (c'è: foto dopo di Dina)", "16/9", "ok"),
         ("Dina", R("paese?"), "ok")),
        ("tetti", "Tetti", "Ti entra acqua dal tetto?", f"Cambiamo i coppi rotti e li fissiamo con la schiuma, per fermare le infiltrazioni. {O('Senza ponteggi')} e senza rifare tutto il tetto.",
         ["Cambio dei coppi rotti", "Fissaggio con la schiuma", O("Controlli negli anni dopo il lavoro")], "riparazione-tetti.html", ph("FOTO · tetto finito (ci sono 9 foto dopo)", "16/9", "ok"),
         ("Ada Covassi", "Gorizia", "ok")),
        ("bagni", "Bagni", "Il bagno è vecchio o scomodo?", "Lo rifacciamo da zero o cambiamo solo quello che serve. Ti segue Mario dall'inizio alla fine.",
         ["Demolizione e smaltimento", "Piastrelle, sanitari e doccia", O("Impianto idraulico")], "ristrutturazioni.html", ph("FOTO · bagno rifatto", "16/9", "miss"), None),
        ("pavimenti", "Pavimenti", "Pavimenti rovinati o da cambiare?", "Posiamo pavimenti e piastrelle nuovi, dentro e fuori casa, con il fondo ben livellato.",
         ["Rimozione del vecchio pavimento", "Livellamento del fondo", "Posa e finiture"], "ristrutturazioni.html", ph("FOTO · pavimento posato", "16/9", "miss"), None),
        ("pittura", "Pittura", "Pareti macchiate o facciata scolorita?", "Pitturiamo interni e facciate con prodotti a basso odore. Alla fine la stanza è pulita e pronta.",
         ["Pareti interne", "Facciate esterne", "Protezione di mobili e pavimenti"], "ristrutturazioni.html", ph("FOTO · parete o facciata pitturata", "16/9", "miss"), None),
        ("cartongesso", "Cartongesso", "Ti serve una parete o un controsoffitto?", "Pareti, nicchie e controsoffitti in cartongesso su misura, fatti nei tempi previsti.",
         ["Pareti divisorie", "Controsoffitti", "Nicchie e mobili su misura"], "ristrutturazioni.html", ph("FOTO · controsoffitto finito", "16/9", "miss"), ("Alessandra", "recensione Google", "rev")),
    ]
    btns, pans = "", ""
    for i, (k, lab, h, p, chk, href, img, cli) in enumerate(T):
        sel = "true" if i == 1 else "false"
        btns += f'<button role="tab" id="tb-{k}" aria-controls="tp-{k}" aria-selected="{sel}" tabindex="{0 if i==1 else -1}"><span class="ico">ICONA</span>{lab}</button>'
        if cli and cli[2] == "rev":
            side = f'<div class="tcard"><p class="st">★★★★★</p><p>«La controsoffittatura è stata eseguita a regola d\'arte nei tempi previsti.»</p><p class="nm">Alessandra · Google</p></div>'
        elif cli:
            side = f'<div class="tcard">{ph("FOTO PRIMA/DOPO · " + cli[0], "4/3", "ok")}<p class="nm" style="margin-top:10px">{cli[0]}<br><span class="mut small">{cli[1]}</span></p><p class="st">★★★★★</p></div>'
        else:
            side = f'<div class="tcard">{ph("FOTO PRIMA/DOPO · cliente", "4/3", "miss")}<p class="nm hyp" style="margin-top:10px">Cliente · paese</p></div>'
        pans += f'''<div role="tabpanel" id="tp-{k}" aria-labelledby="tb-{k}" class="tpan"{"" if i==1 else " hidden"}>{img}
<div class="tgrid">{side}<div><p class="kicker">{lab}</p><h3 style="font-size:26px">{h}</h3><p class="mut">{p}</p><ul class="check">{"".join(f"<li>{c}</li>" for c in chk)}</ul><a class="btn s" href="{href}">Scopri come lavoriamo</a></div></div></div>'''
    return f'''<section class="sec soft"><div class="wrap"><div class="head rv" style="display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:end;max-width:none"><div><p class="kicker">Cosa facciamo</p><h2 style="margin:0">Di cosa ha bisogno la tua casa?</h2></div><a class="btn p" href="#modulo">Chiedi un preventivo</a></div>
<div class="vtabs rv"><div role="tablist" aria-label="Lavori" aria-orientation="vertical">{btns}</div><div class="tbody">{pans}</div></div></div></section>'''

def home2():
    av = "".join('<span class="av"></span>' for _ in range(4))
    topinfo = f'''<div class="topinfo"><div class="wrap"><span>Chiama Mario: <a href="{TELH}"><b>{TEL}</b></a></span><span>Lavoriamo a Udine, Trieste e Gorizia</span><span>{R("Lun–ven 8–18 · Sab 8–12")}</span></div></div>'''
    hero = f'''<section class="dhero straddle"><div class="bg">{ph("FOTO DI SFONDO · Mario sul tetto o in cantiere, orizzontale, nella metà destra (si sfuma verso il testo)", "auto", "miss")}</div>
<div class="wrap"><div class="htxt rv"><p class="kicker"><i class="tri"></i>Artigiani Edili · Mario Campilongo</p>
<h1>Tetti, grondaie<br><span class="acc">e lavori in casa</span><br>a Udine, Trieste e Gorizia</h1>
<div class="avs">{av}<span><b>17 clienti</b><br>raccontano il lavoro in video</span></div>
<p class="lead">Da 18 anni lavoro nelle case del Friuli Venezia Giulia. Vengo a vedere, ti dico cosa serve e quanto costa. Poi il lavoro lo seguo io, dall'inizio alla fine.</p><div class="ctas hcta"><a class="btn w" href="{TELH}">Chiama Mario · {TEL}</a><a class="btn o" href="{WA}">Scrivi su WhatsApp</a></div></div></div>
<div class="wrap hw"><div class="hcard rv d2"><div class="hrow"><a class="btn p" href="#modulo">Chiedi un preventivo</a><div class="yrs"><b>18 anni</b><span>di lavoro</span></div></div>
<h3>Li fa Mario, con la sua squadra</h3><p class="mut small">Niente centralini e niente ditte esterne: al telefono, al sopralluogo e in cantiere trovi sempre lui.</p></div></div></section>'''
    about = f'''<section class="sec"><div class="wrap grid g2 bal"><div class="rv vc"><p class="kicker"><i class="tri"></i>Chi è Mario</p><h2>Ciao, sono Mario.<br>Rispondo io.</h2>
<p class="lead">In un minuto ti racconto chi sono, dove lavoro e cosa posso fare per casa tua.</p>
<div class="bignum"><b data-count="18">18</b><span>anni di lavoro<br>nelle vostre case</span></div><a class="btn s" href="chi-e-mario.html">Conosci Mario</a></div>
<div class="rv d1 fill">{vbig("Video principale: Mario si presenta (max 1 min e mezzo), orizzontale", "miss")}</div></div></section>'''
    tick = '<div class="ticker it" aria-label="In breve"><div>' + "".join(f"<span>{t}</span>" for t in ["Grondaie", "Tetti", "Bagni", "Pavimenti", "Pittura", "Cartongesso", "Udine", "Trieste", "Gorizia"]) * 1 + '</div><div aria-hidden="true">' + "".join(f"<span>{t}</span>" for t in ["Grondaie", "Tetti", "Bagni", "Pavimenti", "Pittura", "Cartongesso", "Udine", "Trieste", "Gorizia"]) + '</div></div>'
    why = [("Rispondi direttamente a Mario", "Al telefono, al sopralluogo e in cantiere trovi sempre lui."),
           ("Ripariamo, non cambiamo tutto", "Se basta sistemare un pezzo, sistemiamo quel pezzo. Spendi solo per quello che serve."),
           ("Prezzo chiaro, senza sorprese", "Prima di iniziare sai cosa facciamo e quanto costa. Ogni cambio lo decidi tu.")]
    wy = "".join(f'<li class="rv d{i}"><span class="num">0{i+1}</span><div><h3>{a}</h3><p>{b}</p></div></li>' for i, (a, b) in enumerate(why))
    dark1 = f'''<section class="sec dark diag"><div class="wrap grid g2 bal"><div><p class="kicker rv"><i class="tri"></i>Perché chiamare Mario</p><h2 class="rv">Un artigiano vero,<br>non un'impresa anonima.</h2>
<ol class="nums">{wy}</ol><a class="btn w rv" href="chi-e-mario.html">Conosci Mario</a></div>
<div class="dimg rv d1">{ph("FOTO · Mario al lavoro su un tetto o in un bagno, verticale", "auto", "miss")}</div></div></section>'''
    jobs = [("Ada Covassi", "Gorizia", "Tetto", "ok"), ("Sergio Micheli", "Monfalcone", "Tetto", "ok"), ("Germana", "Gradisca d'Isonzo", "Tetto", "ok"),
            ("Giuliana", "Pocenia (UD)", "Tetto", "ok"), ("Dina", R("paese?"), "Grondaia", "ok"), ("Cliente", "paese", "Bagno", "miss"), ("Cliente", "Trieste", "Pavimento", "miss")]
    jc = "".join(f'<div class="jslide">{ba(n, p, j, s)}{phone(n, p, j, s)}</div>' for n, p, j, s in jobs)
    dark2 = f'''<section class="sec dark"><div class="wrap"><div class="head rv" style="text-align:center;margin:0 auto 36px"><p class="kicker"><i class="tri"></i>Lavori fatti</p><h2>Lavori veri, nelle case<br>di Udine, Trieste e Gorizia.</h2><p class="lead" style="margin:0 auto">Trascina per vedere prima e dopo. Premi play per sentire il cliente.</p></div>
<div data-car><div class="phones jrow" tabindex="0" aria-label="Lavori fatti">{jc}</div><div class="navs" style="justify-content:center"><button data-prev aria-label="Precedente">←</button><button data-next aria-label="Successivo">→</button></div></div>
<p style="text-align:center;margin-top:20px"><a class="btn w" href="lavori-e-recensioni.html">Guarda tutti i lavori</a></p></div></section>'''
    fq = faq([("Il sopralluogo si paga?", R("No, il sopralluogo e il preventivo sono gratuiti e senza impegno.")),
              ("In che zone lavorate?", "Nelle province di Udine, Trieste e Gorizia. In provincia di Pordenone no."),
              ("Fate anche lavori piccoli?", R("Sì. Anche una grondaia che gocciola o qualche coppo rotto: vengo a vedere lo stesso.")),
              ("Quanto tempo ci vuole per avere un preventivo?", R("Di solito te lo mando entro pochi giorni dal sopralluogo.")),
              ("Chi viene a fare il lavoro?", "La mia squadra, e il cantiere lo seguo io. Non mandiamo ditte esterne.")])
    return hero + about + tick + dark1 + tabs_block() + dark2 + callband() + testi() + zonemap() + formb() + fq

PAGES["index.html"] = ("Artigiani Edili · Mario Campilongo | Tetti, grondaie e lavori in casa a Udine, Trieste e Gorizia",
                       "Mario Campilongo, Artigiani Edili: riparazione grondaie e tetti, bagni, pavimenti, pittura e cartongesso a Udine, Trieste e Gorizia da 18 anni.", home2)
