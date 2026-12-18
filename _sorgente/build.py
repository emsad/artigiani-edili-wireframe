#!/usr/bin/env python3
# Genera il wireframe del sito Artigiani Edili (10 pagine + grazie)
import os, html
OUT = os.path.dirname(os.path.abspath(__file__))

TEL = "345 00 54 895"; TELH = "tel:+393450054895"; WA = "https://wa.me/393450054895"

def O(t): return f'<span class="tbc">{t}</span>'
def R(t): return f'<span class="hyp">{t}</span>'
def nO(t): return f'<span class="note tbc">{t}</span>'
def nR(t): return f'<span class="note hyp">{t}</span>'

def ph(label, ratio="4/3", st="ok", cls=""):
    return f'<div class="ph {st} {cls}" style="aspect-ratio:{ratio}"><span>{label}</span></div>'

def vbig(label, st="ok", vert=False):
    v = ' v' if vert else ''
    return (f'<button class="vbig{v}" data-video="{html.escape(label)}" data-v="{1 if vert else 0}" aria-label="Guarda il video">'
            f'<span class="pl"></span>{ph("VIDEO · " + label, "auto", st)}</button>')

def phone(name, place, job, st="ok", sub=""):
    sub = sub or "Sottotitoli nel video"
    lab = f"Videotestimonianza verticale · {name}, {place} · {job}"
    return (f'<button class="phone {"miss" if st=="miss" else ""}" data-video="{html.escape(lab)}" data-v="1">'
            f'<span class="fr"><span class="scr"><span class="pl"></span><span class="sub">{sub}</span></span></span>'
            f'<span class="who">{name}<small>{place} · {job}</small></span></button>')

def phones(items, dark=False):
    return (f'<div data-car><div class="phones" tabindex="0" aria-label="Videotestimonianze">{"".join(items)}</div>'
            f'<div class="navs"><button data-prev aria-label="Precedente">←</button><button data-next aria-label="Successivo">→</button></div></div>')

def ba(name, place, job, st="ok"):
    m = st == "miss"
    cls = "miss" if m else ""
    pre = "FOTO PRIMA" if not m else "MANCA · FOTO PRIMA"
    post = "FOTO DOPO" if not m else "MANCA · FOTO DOPO"
    return (f'<div><div class="ba {cls}"><div class="ph {cls}"><span>{post} · {name}</span></div>'
            f'<div class="ph bf {cls}"><span>{pre} · {name}</span></div><span class="lab l1">PRIMA</span><span class="lab l2">DOPO</span>'
            f'<span class="hd"></span><input type="range" min="0" max="100" value="50" aria-label="Trascina per confrontare prima e dopo: {name}"></div>'
            f'<p class="ba-cap">{name}<small>{place} · {job}</small></p></div>')

def rev(text, name, place=""):
    return f'<div class="rev"><p class="st">★★★★★</p><p>«{text}»</p><p class="nm">{name}{" · " + place if place else ""} · Google</p></div>'

def revmiss():
    return f'<div class="rev miss"><p class="st">★★★★★</p><p>Recensione Google da importare dalla scheda di Mario</p><p class="nm">Nome · paese</p></div>'

REAL = [  # testi copiati alla lettera dalle schede Google (controllo del 18/12/2026)
    rev("Avevo un' infiltrazione di acqua in camera da letto, ho cercato in internet e ho trovato questa società, venuti in poco tempo, velocemente hanno sistemato il tetto. Personale competente e gentile, veloce e ottima qualità/prezzo. La consiglio.", "Angelo"),
    rev("La controsoffittatura e' stata eseguita a regola d'arte nei tempi previsti. Ottimi professionisti.", "Alessandra"),
    rev("[…] nonostante sia stato fatto in inverno e in un periodo piovoso l’interno dell’abitazione non ha avuto nessuna infiltrazione d’acqua e il lavoro e’ stato fatto a regola d’arte. […]", "Luca", "Jesolo"),
    rev("Da quando gli ho chiamati, sono stati veloci sia nel rispondermi che nella manutenzione delle grondaie, risolvendo il problema in pochi giorni. Consiglio assolutamente.", "Fabio"),
    rev("Ho richiesto servizio di pulizia grondaie. Grande professionalità, puntualità e qualità in tutte le fasi.", "Corrado"),
]

def reviews(title="Cosa dicono i clienti su Google", extra=""):
    items = REAL
    tr = "".join(items) * 2
    return (f'<section class="sec soft"><div class="wrap"><div class="head rv"><h2>{title}</h2>'
            f'<p class="lead">Recensioni vere, lasciate su Google da chi ha chiamato Mario. </p>{nR("Oggi le recensioni Google sono 6, tutte a 5 stelle, divise su 3 schede vecchie (Lavorazioni Edili, Salva Tetto, Salva Grondaie). La scheda Artigiani Edili non esiste ancora: va creata e le recensioni vanno riportate lì.")}{extra}</div></div>'
            f'<div class="marq"><div class="mtr">{tr}</div></div></section>')

def faq(items, title="Domande frequenti"):
    d = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f'<section class="sec"><div class="wrap grid g2"><div class="rv"><h2>{title}</h2><p class="lead">Le domande che i clienti fanno più spesso a Mario al telefono.</p>{nR("Ogni risposta qui avrà anche il video di Mario da 20-30 secondi (le 3 domande per servizio).")}</div><div class="faq rv d1">{d}</div></div></section>'

def steps(items, n5=False):
    li = "".join(f'<li class="rv d{i%4}"><h3>{a}</h3><p class="mut">{b}</p></li>' for i, (a, b) in enumerate(items))
    return f'<ol class="steps{" n5" if n5 else ""}">{li}</ol>'

STEPS = [
    ("Chiami o scrivi su WhatsApp", f"Rispondo io, Mario. Mi racconti il problema e, se puoi, mi mandi una foto."),
    ("Vengo a vedere", f"Fissiamo un giorno e vengo a casa tua. {R('Il sopralluogo è gratuito.')}"),
    ("Ricevi un preventivo chiaro", "Ti scrivo cosa va fatto e quanto costa. La cifra che firmi è quella che paghi."),
    ("Lavoriamo e puliamo", "Il cantiere lo seguo io dall'inizio alla fine. Quando andiamo via, la casa è pulita."),
]

def form(title="Chiedi un preventivo a Mario", lead="Compila il modulo: Mario ti richiama per capire cosa serve e fissare un sopralluogo.", job=""):
    opts = "".join(f'<option{" selected" if o==job else ""}>{o}</option>' for o in ["Scegli…", "Grondaie", "Tetto", "Bagno", "Pavimenti e piastrelle", "Pittura", "Cartongesso", "Altro lavoro in casa"])
    return f'''<section class="sec dark" id="modulo"><div class="wrap formwrap">
<div class="rv"><h2>{title}</h2><p class="lead">{lead}</p>
<p>Ti richiamo {O("entro 24 ore")}.</p>
<div class="quick"><a href="{TELH}"><i>ICONA</i><span>Chiama Mario<small>{TEL}</small></span></a><a href="{WA}"><i>ICONA</i><span>Scrivi su WhatsApp<small>{O("numero WhatsApp da confermare")}</small></span></a></div></div>
<div class="form rv d1"><form data-go="grazie.html">
<div class="two"><label>Nome<input autocomplete="given-name" required></label><label>Cognome<input autocomplete="family-name"></label></div>
<div class="two"><label>Telefono<input type="tel" autocomplete="tel" required></label><label>Paese o città<input autocomplete="address-level2" required></label></div>
<label>Che lavoro ti serve?<select>{opts}</select></label>
<label>Raccontaci il problema<textarea rows="3"></textarea></label>
<label class="file">Hai una foto del problema? Caricala qui (facoltativo)<input type="file" accept="image/*"></label>
<label class="row"><input type="checkbox" required> Ho letto l'informativa privacy e acconsento al trattamento dei dati.</label>
<button class="btn p" type="submit">Invia la richiesta</button>
<p class="small mut">Nel sito vero: campi nascosti per sapere da quale annuncio arriva la richiesta, collegamento al CRM.</p>
</form></div></div></section>'''

def zones(title="Lavoriamo a Udine, Trieste e Gorizia", lead="Tutti i lavori li facciamo nelle province di Udine, Trieste e Gorizia. Non lavoriamo in provincia di Pordenone."):
    pins = [("Udine", 28, 30), ("Pocenia", 34, 62), ("Gorizia", 64, 40), ("Gradisca", 58, 52), ("Monfalcone", 60, 66), ("Trieste", 78, 80)]
    p = "".join(f'<span class="pin" style="left:{x}%;top:{y}%;animation-delay:-{i*0.4}s"><b>{n}</b></span>' for i, (n, x, y) in enumerate(pins))
    cards = "".join(f'<a class="card rv d{i}" href="impresa-edile-{c.lower()}.html"><h3>{c}</h3><p class="mut">{t}</p><u>Lavori a {c} →</u></a>'
                    for i, (c, t) in enumerate([("Udine", "Città e provincia"), ("Trieste", "Città e Carso"), ("Gorizia", "Città, Isontino e Monfalcone")]))
    return f'''<section class="sec"><div class="wrap grid g2 ac zones"><div class="rv"><h2>{title}</h2><p class="lead">{lead}</p><div class="grid" style="margin-top:24px">{cards}</div></div>
<div class="rv d1"><div class="mapbox">{ph("MAPPA · clienti serviti (c'è già una mappa Google dei clienti su riparazionegrondaie.it)", "16/10")}{p}</div></div></div></section>'''

def band(t="Hai un problema in casa? Parlane con Mario.", l="Ti dico cosa serve e quanto costa, prima di iniziare."):
    return f'<section class="band"><div class="wrap"><h2 class="rv">{t}</h2><p class="lead rv">{l}</p><div class="ctas rv"><a class="btn w" href="{TELH}">Chiama {TEL}</a><a class="btn o" href="{WA}">Scrivi su WhatsApp</a></div></div></section>'

def hero(kicker, h1, lead, img, chips=None, floats=None, ctas=None):
    ch = f'<ul class="chips">{"".join(f"<li>{c}</li>" for c in chips)}</ul>' if chips else ""
    fl = "".join(f'<div class="float {k}">{t}</div>' for k, t in (floats or []))
    ct = ctas or f'<a class="btn p" href="{TELH}">Chiama Mario · {TEL}</a><a class="btn s" href="{WA}">Scrivi su WhatsApp</a>'
    return f'''<section class="hero"><div class="wrap grid">
<div class="rv"><p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p><div class="ctas">{ct}</div>{ch}</div>
<div class="hvis rv d2">{img}{fl}</div></div></section>'''

def ticker(items):
    s = "".join(f"<span>{i}</span>" for i in items)
    return f'<div class="ticker" aria-label="In breve"><div>{s}</div><div aria-hidden="true">{s}</div></div>'

MARIO_HERO = ph("FOTO · Mario in cantiere, vestiti da lavoro, guarda in camera e sorride. Verticale, spazio libero a sinistra", "4/5", "miss", "big")

NAV = [("riparazione-grondaie.html", "Grondaie"), ("riparazione-tetti.html", "Tetti"), ("ristrutturazioni.html", "Lavori in casa"),
       ("lavori-e-recensioni.html", "Lavori fatti"), ("chi-e-mario.html", "Chi è Mario")]

def topinfo(body):
    if not body.startswith('<section class="dhero'): return body
    return f'''<div class="topinfo"><div class="wrap"><span>Chiama Mario: <a href="{TELH}"><b>{TEL}</b></a></span><span>Lavoriamo a Udine, Trieste e Gorizia</span><span>{R("Lun–ven 8–18 · Sab 8–12")}</span></div></div>''' + body

def shell(slug, title, desc, body, ads=False):
    nav = "".join(f'<li><a href="{h}"{" aria-current=page" if h==slug else ""}>{t}</a></li>' for h, t in NAV)
    zone = "".join(f'<li><a href="impresa-edile-{c}.html">{c.capitalize()}</a></li>' for c in ["udine", "trieste", "gorizia"])
    nav += f'<li class="dd"><details><summary>Zone ▾</summary><ul>{zone}</ul></details></li><li><a href="contatti.html"{" aria-current=page" if slug=="contatti.html" else ""}>Contatti</a></li>'
    return f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Wireframe del sito di un artigiano edile: pagine con hero, servizi, foto prima e dopo da trascinare, videotestimonianze verticali in telefoni, recensioni e modulo preventivo. Bozza in bianco e nero con testi da confermare in arancione e materiali mancanti in rosso.">
<meta name="description" content="{desc}">{'<meta name="robots" content="noindex">' if ads else ""}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="assets/wf.css"></head><body>
<div class="wfbar"><b>WIREFRAME · bozza per Mario</b><span class="k"><i style="background:#16181c"></i>Testi pronti</span><span class="k"><i style="background:#d9730d"></i>Da confermare</span><span class="k"><i style="background:#d40000"></i>Manca o ipotizzato da noi</span>{'' if not ads else '<span class="k"><b>VERSIONE ADS</b>: senza menu e senza link, non indicizzata. Ci arriva solo chi clicca l\'annuncio.</span>'}</div>
<header class="top"><div class="wrap bar">
<a class="logo" href="index.html"><span class="lg">LOGO</span><span>Artigiani Edili<small>Mario Campilongo</small></span></a>
{"" if ads else f'<button class="mtoggle" aria-expanded="false" aria-controls="mnav">Menu</button><nav id="mnav" aria-label="Menu principale"><ul>{nav}</ul></nav>'}
<a class="btn p" href="{TELH}">Chiama {TEL}</a>
</div></header>
<main>{topinfo(body)}</main>
<footer class="foot"><div class="wrap grid g4">
<div><p class="logo"><span class="lg">LOGO</span><span>Artigiani Edili<small>Mario Campilongo</small></span></p>
<p>Tetti, grondaie e lavori in casa a Udine, Trieste e Gorizia. Da 18 anni.</p></div>
<div><h3>Contatti</h3><ul><li><a href="{TELH}">Tel. {TEL}</a></li><li><a href="{WA}">WhatsApp {O("(numero da confermare)")}</a></li><li>{R("Email: info@dominio-nuovo.it")}</li><li>{O("Sede: Trieste, indirizzo da scegliere")}</li><li>{R("Lun–ven 8–18 · Sab 8–12")}</li></ul></div>
<div><h3>Lavori</h3><ul><li><a href="riparazione-grondaie.html">Riparazione grondaie</a></li><li><a href="riparazione-tetti.html">Riparazione tetti</a></li><li><a href="ristrutturazioni.html">Lavori in casa</a></li><li><a href="lavori-e-recensioni.html">Lavori fatti e recensioni</a></li></ul></div>
<div><h3>Zone</h3><ul>{zone}</ul><p class="small" style="margin-top:12px">Non lavoriamo in provincia di Pordenone.</p></div>
</div><div class="wrap legal">Artigiani Edili di Mario Campilongo · {O("P.IVA da mostrare: da decidere")} · <a href="#">Privacy</a> · <a href="#">Cookie</a></div></footer>
<div class="mbar"><a href="{TELH}">Chiama</a><a href="{WA}">WhatsApp</a><a href="contatti.html#modulo">Preventivo</a></div>
<a class="btn p fab" href="#modulo">Chiedi un preventivo</a>
<div class="vmodal" id="vmodal" role="dialog" aria-modal="true" aria-label="Video" hidden><div class="vbox"><button class="vclose" aria-label="Chiudi il video">×</button><div><span class="vl"></span><span class="vn">Nel sito vero qui parte il video. Nel wireframe si chiude da solo.</span></div><div class="vbar"><i></i></div></div></div>
<script src="assets/wf.js"></script>
</body></html>'''

# ---------------------------------------------------------------- COMPONENTI v2 (stile home, 17/12)
def K(t): return f'<p class="kicker"><i class="tri"></i>{t}</p>'

def dhero(kicker, h1, lead, bg, card_h, card_p, badge=("18 anni", "di lavoro"), cta=None, extra="", straddle=True):
    ct = cta or '<a class="btn p" href="#modulo">Chiedi un preventivo</a>'
    return f'''<section class="dhero{" straddle" if straddle else ""}"><div class="bg">{ph(bg, "auto", "miss")}</div>
<div class="wrap"><div class="htxt rv">{K(kicker)}<h1>{h1}</h1>{extra}<p class="lead">{lead}</p><div class="ctas hcta"><a class="btn w" href="{TELH}">Chiama Mario · {TEL}</a><a class="btn o" href="{WA}">Scrivi su WhatsApp</a></div></div></div>
<div class="wrap hw"><div class="hcard rv d2"><div class="hrow">{ct}<div class="yrs"><b>{badge[0]}</b><span>{badge[1]}</span></div></div>
<h3>{card_h}</h3><p class="mut small">{card_p}</p></div></div></section>'''

def vidsec(kicker, title, lead, label, st="miss", btn=None, soft=False):
    b = f'<a class="btn s" href="{btn[1]}">{btn[0]}</a>' if btn else ""
    return f'''<section class="sec{" soft" if soft else ""}"><div class="wrap grid g2 bal"><div class="rv vc">{K(kicker)}<h2>{title}</h2><p class="lead">{lead}</p>{b}</div>
<div class="rv d1 fill">{vbig(label, st)}</div></div></section>'''

def darknums(kicker, title, items, img, btn=("Chiedi un preventivo", "#modulo")):
    li = "".join(f'<li class="rv d{i%4}"><span class="num">0{i+1}</span><div><h3>{a}</h3><p>{b}</p></div></li>' for i, (a, b) in enumerate(items))
    return f'''<section class="sec dark diag"><div class="wrap grid g2 bal"><div><div class="rv">{K(kicker)}</div><h2 class="rv">{title}</h2>
<ol class="nums">{li}</ol><a class="btn w rv" href="{btn[1]}">{btn[0]}</a></div>
<div class="dimg rv d1">{ph(img, "auto", "miss")}</div></div></section>'''

QUOTES = [  # alla lettera dalle schede Google (18/12/2026)
    ("Avevo un' infiltrazione di acqua in camera da letto, ho cercato in internet e ho trovato questa società, venuti in poco tempo, velocemente hanno sistemato il tetto. Personale competente e gentile, veloce e ottima qualità/prezzo.", "Angelo", "Tetto"),
    ("Da quando gli ho chiamati, sono stati veloci sia nel rispondermi che nella manutenzione delle grondaie, risolvendo il problema in pochi giorni.", "Fabio", "Grondaie"),
    ("La controsoffittatura e' stata eseguita a regola d'arte nei tempi previsti. Ottimi professionisti.", "Alessandra", "Controsoffitto"),
    ("[…] nonostante sia stato fatto in inverno e in un periodo piovoso l’interno dell’abitazione non ha avuto nessuna infiltrazione d’acqua e il lavoro e’ stato fatto a regola d’arte.", "Luca", "Tetto · Jesolo"),
    ("Ho richiesto servizio di pulizia grondaie. Grande professionalità, puntualità e qualità in tutte le fasi.", "Corrado", "Pulizia grondaie"),
]

def testi(title="Cosa dicono<br>di Mario"):
    qs = "".join(f'<figure class="qslide"{"" if i==0 else " hidden"}><div class="qav ph ok"></div><blockquote>«{q}»</blockquote><figcaption><b>{n}</b><span class="mut small">{j} · Google</span></figcaption></figure>' for i, (q, n, j) in enumerate(QUOTES))
    return f'''<section class="sec soft"><div class="wrap grid g2 bal"><div class="rcard rv">{K("Recensioni")}<h2>{title}</h2>{nR("Oggi le recensioni Google sono 6, tutte a 5 stelle, divise su 3 schede vecchie (Lavorazioni Edili, Salva Tetto, Salva Grondaie). La scheda Artigiani Edili non esiste ancora: va creata e le recensioni vanno riportate lì.")}<p class="st" style="font-size:22px">★★★★★</p><a class="btn p" href="lavori-e-recensioni.html">Leggi tutte le recensioni</a></div>
<div class="qs rv d1 vc"><span class="qmark">“</span>{qs}<div class="navs"><button data-qprev aria-label="Recensione precedente">←</button><button data-qnext aria-label="Recensione successiva">→</button></div></div></div></section>'''

def zonemap(title="Siamo della tua zona.", lead="Lavoriamo nelle province di Udine, Trieste e Gorizia. Arriviamo prima per il sopralluogo e, se serve, torniamo a controllare il lavoro.", here=None):
    nodes = [("Udine", "udine", 24, 30, "Città e provincia"), ("Gorizia", "gorizia", 76, 30, "Isontino e Monfalcone"), ("Trieste", "trieste", 50, 74, "Città e Carso")]
    nd = "".join(f'<a class="cnode rv d{i}{" here" if k==here else ""}" href="impresa-edile-{k}.html" style="left:{x}%;top:{y}%"><span class="ring"></span><span class="ring r2"></span><span class="cimg"><span>FOTO · scorcio di {n}<br>(foto vera, da scattare)</span></span><span class="clab"><b>{n}</b><small>{t}</small></span></a>' for i, (n, k, x, y, t) in enumerate(nodes))
    sats = [(R("Cormons"), 50, 14), ("Gradisca d'Isonzo", 50, 47), ("Pocenia", 12, 68), (R("Cervignano"), 88, 68)]
    st = "".join(f'<span class="sat" style="left:{x}%;top:{y}%;animation-delay:-{i*0.5}s"><i></i>{n}</span>' for i, (n, x, y) in enumerate(sats))
    return f'''<section class="sec dark" style="overflow:hidden"><div class="wrap grid g2 ac zwrap"><div class="rv">{K("Dove lavoriamo")}<h2>{title}</h2>
<p class="lead">{lead}</p>
<ul class="check"><li>Sopralluogo nella tua città</li><li>Una sola squadra per le tre province</li><li>In provincia di Pordenone non lavoriamo</li></ul>
<a class="btn w" href="contatti.html">Chiama Mario</a>{nR("Paesi in rosso: dove ha lavorato Mario, da confermare.")}</div>
<div class="fmap rv d1">{st}{nd}</div></div></section>'''

def formb(title="Raccontaci di cosa hai bisogno", job="", side_t="Ti dico cosa serve e quanto costa, prima di iniziare.", soft=False):
    opts = "".join(f'<option{" selected" if o==job else ""}>{o}</option>' for o in ["Scegli…", "Grondaie", "Tetto", "Bagno", "Pavimenti", "Pittura", "Cartongesso", "Altro"])
    return f'''<section class="sec{" soft" if soft else ""}" id="modulo"><div class="wrap grid g2 bal">
<div class="fbox rv">{K("Preventivo senza impegno")}<h2 style="font-size:30px">{title}</h2>
<form data-go="grazie.html" class="fform"><label>Nome e cognome<input autocomplete="name" required></label><div class="two"><label>Telefono<input type="tel" autocomplete="tel" required></label><label>Paese o città<input autocomplete="address-level2" required></label></div>
<label>Che lavoro ti serve?<select>{opts}</select></label>
<label>Raccontaci il problema<textarea rows="3"></textarea></label><label class="file">Hai una foto del problema? Caricala qui (facoltativo)<input type="file" accept="image/*"></label><label class="row"><input type="checkbox" required> Acconsento al trattamento dei dati (privacy).</label><button class="btn p" type="submit">Invia la richiesta</button></form></div>
<div class="rv d1 fcol">{K("Come funziona")}<h2>{side_t}</h2>
<p class="lead">Chiami o scrivi, Mario viene a vedere, ricevi un preventivo chiaro. La cifra che firmi è quella che paghi.</p>
<div class="stats2"><div><b data-count="18">18</b><span>anni di lavoro</span></div><div><b data-count="17">17</b><span>clienti in video</span></div><div><b>{R("XXX")}</b><span>{R("lavori fatti")}</span></div></div>
<div class="abox"><p>Hai fretta? Chiama o scrivi direttamente a Mario.</p><div class="ctas" style="margin:12px 0 0"><a class="btn w" href="{TELH}">Chiama {TEL}</a><a class="btn o" href="{WA}">WhatsApp</a></div><p class="small" style="margin:12px 0 0">Ti richiamo {O("entro 24 ore")}.</p></div></div></div></section>'''

def jcar(jobs, title, kicker="Lavori fatti", lead="Trascina per vedere prima e dopo. Premi play per sentire il cliente.", btn=True):
    jc = "".join(f'<div class="jslide">{ba(n, p, j, s)}{phone(n, p, j, s)}</div>' for n, p, j, s in jobs)
    b = '<p style="text-align:center;margin-top:20px"><a class="btn w" href="lavori-e-recensioni.html">Guarda tutti i lavori</a></p>' if btn else ""
    return f'''<section class="sec dark"><div class="wrap"><div class="head rv" style="text-align:center;margin:0 auto 36px">{K(kicker)}<h2>{title}</h2><p class="lead" style="margin:0 auto">{lead}</p></div>
<div data-car><div class="phones jrow" tabindex="0" aria-label="Lavori fatti">{jc}</div><div class="navs" style="justify-content:center"><button data-prev aria-label="Precedente">←</button><button data-next aria-label="Successivo">→</button></div></div>{b}</div></section>'''

def callband(t="Vuoi un lavoro così a casa tua?", l="Chiama o scrivi a Mario: viene a vedere e ti dice cosa serve e quanto costa."):
    return f'''<section class="cband"><div class="wrap"><div class="rv"><h2>{t}</h2><p class="lead">{l}</p></div><div class="ctas rv d1"><a class="btn p" href="{TELH}">Chiama Mario · {TEL}</a><a class="btn s" href="{WA}">Scrivi su WhatsApp</a><a class="btn s" href="#modulo">Chiedi un preventivo</a></div></div></section>'''

ADS = {"riparazione-grondaie.html": "ads-grondaie.html", "riparazione-tetti.html": "ads-tetti.html", "ristrutturazioni.html": "ads-lavori-in-casa.html"}
SHOW_ADS = False  # versioni Ads nascoste per ora (17/12)
ADSBAR = '<span class="k"><b>Versioni Ads:</b> <a href="ads-grondaie.html">grondaie</a> · <a href="ads-tetti.html">tetti</a> · <a href="ads-lavori-in-casa.html">lavori in casa</a></span>'

PAGES = {}
def page(slug, title, desc):
    def deco(f):
        PAGES[slug] = (title, desc, f)
        return f
    return deco

# ---------------------------------------------------------------- HOME
@page("home-v1.html", "Artigiani Edili · Mario Campilongo | Tetti, grondaie e lavori in casa a Udine, Trieste e Gorizia",
      "Mario Campilongo, Artigiani Edili: riparazione grondaie e tetti, bagni, pavimenti e lavori in casa a Udine, Trieste e Gorizia da 18 anni.")
def home():
    panels = [
        ("riparazione-grondaie.html", "Grondaie", "La grondaia perde o si è staccata?", "La ripariamo senza cambiarla tutta.", ph("FOTO · grondaia riparata (c'è: foto dopo di Dina)", "auto", "ok")),
        ("riparazione-tetti.html", "Tetti", "Ti entra acqua dal tetto?", f"Cambiamo i coppi rotti e fermiamo le infiltrazioni, {O('senza ponteggi')}.", ph("FOTO · tetto finito (ci sono: 9 foto dopo)", "auto", "ok")),
        ("ristrutturazioni.html", "Lavori in casa", "Bagno, pavimenti o pareti da rifare?", "Rinnoviamo la casa chiavi in mano.", ph("FOTO · bagno o pavimento finito", "auto", "miss")),
    ]
    pn = "".join(f'<a class="panel" href="{h}">{img}<span class="in"><p class="kicker" style="color:#d6d9de">{k}</p><h3>{t}</h3><p>{s}</p><u>Scopri come lavoriamo →</u></span></a>' for h, k, t, s, img in panels)
    why = [("Rispondi direttamente a Mario", "Niente centralini: al telefono, al sopralluogo e in cantiere trovi sempre me."),
           ("Una squadra sola, la mia", "I lavori li fa la mia squadra. Non passo il lavoro ad altre ditte."),
           ("Ripariamo, non cambiamo tutto", "Se basta sistemare un pezzo, sistemiamo quel pezzo. Così spendi solo per quello che serve."),
           ("Prezzo chiaro, senza sorprese", "Prima di iniziare sai cosa facciamo e quanto costa. Ogni cambio lo decidi tu.")]
    wy = "".join(f'<div class="card rv d{i}"><div class="ico">ICONA</div><h3>{a}</h3><p class="mut">{b}</p></div>' for i, (a, b) in enumerate(why))
    st = [phone("Ada Covassi", "Gorizia", "Tetto"), phone("Sergio Micheli", "Monfalcone", "Tetto"), phone("Germana", "Gradisca d'Isonzo", "Tetto"),
          phone("Giuliana", "Pocenia (UD)", "Tetto"), phone("Daniela", R("paese?"), "Grondaie"), phone("Cliente", "Trieste", "Lavoro in casa", "miss")]
    return (hero("Mario Campilongo · Artigiani Edili · Udine, Trieste, Gorizia",
                 "Tetti, grondaie e lavori in casa. Li fa Mario, con la sua squadra.",
                 "Da 18 anni lavoro nelle case di Udine, Trieste e Gorizia. Vengo a vedere, ti dico cosa serve e quanto costa. Poi seguo io il lavoro, dall'inizio alla fine.",
                 MARIO_HERO, chips=["Grondaie", "Tetti", "Bagni", "Pavimenti", "Pittura", "Cartongesso"],
                 floats=[("a", f"18 anni<small>di lavoro in Friuli Venezia Giulia</small>"), ("b", f"★★★★★ {R('4,9')}<small>{R('su XX recensioni Google')}</small>")]) +
            ticker(["18 anni di lavoro", "Udine, Trieste e Gorizia", "Preventivo senza impegno", "Rispondi direttamente a Mario", "17 clienti ci mettono la faccia", R("Sopralluogo gratuito")]) +
            f'''<section class="sec"><div class="wrap grid g2 ac"><div class="rv"><h2>Ciao, sono Mario.</h2><p class="lead">In un minuto ti racconto chi sono, dove lavoro e cosa posso fare per casa tua.</p><a class="btn s" href="chi-e-mario.html">Conosci Mario</a></div>
<div class="rv d1">{vbig("Video principale: Mario si presenta (max 1 min e mezzo), orizzontale", "miss")}</div></div></section>''' +
            f'<section class="sec soft"><div class="wrap"><div class="head rv"><h2>Di cosa hai bisogno?</h2><p class="lead">Scegli il lavoro: ti spieghiamo come lo facciamo, con le foto dei lavori veri.</p></div><div class="panels rv">{pn}</div></div></section>' +
            f'''<section class="sec dark"><div class="wrap"><p class="kicker rv">In numeri</p><div class="tiles">
<div class="tile rv"><b data-count="18">18</b><span>anni di lavoro</span></div>
<div class="tile rv d1"><b data-count="3">3</b><span>province: Udine, Trieste, Gorizia</span></div>
<div class="tile rv d2"><b data-count="17">17</b><span>clienti che raccontano il loro lavoro in video</span></div>
<div class="tile rv d3"><b>{R("XXX")}</b><span>{R("lavori fatti (numero da Mario)")}</span></div></div></div></section>''' +
            f'''<section class="sec"><div class="wrap grid g2 ac"><div class="rv">{ba("Ada Covassi", "Gorizia", "Riparazione del tetto")}</div>
<div class="rv d1"><p class="kicker">Prima e dopo</p><h2>Trascina e guarda la differenza.</h2><p class="lead">Sono foto vere dei nostri lavori, scattate dallo stesso punto prima e dopo. Ogni cliente racconta anche com'è andata, in video.</p><a class="btn s" href="lavori-e-recensioni.html">Guarda tutti i lavori</a></div></div></section>''' +
            f'<section class="sec soft"><div class="wrap"><div class="head rv"><h2>Perché chiamare Mario</h2></div><div class="grid g4">{wy}</div></div></section>' +
            f'<section class="sec dark"><div class="wrap"><div class="head rv"><h2>Lo dicono loro, non noi.</h2><p class="lead">Clienti veri, nelle loro case. Premi play.</p></div>{phones(st)}</div></section>' +
            f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Come funziona</h2><p class="lead">Quattro passi, nessuna sorpresa.</p></div>{steps(STEPS)}</div></section>' +
            reviews() + zones() +
            faq([("Il sopralluogo si paga?", R("No, il sopralluogo e il preventivo sono gratuiti e senza impegno.")),
                 ("In che zone lavorate?", "Nelle province di Udine, Trieste e Gorizia. In provincia di Pordenone no."),
                 ("Fate anche lavori piccoli?", R("Sì. Anche una grondaia che gocciola o qualche coppo rotto: vengo a vedere lo stesso.")),
                 ("Quanto tempo ci vuole per avere un preventivo?", R("Di solito te lo mando entro pochi giorni dal sopralluogo.")),
                 ("Chi viene a fare il lavoro?", "La mia squadra, e il cantiere lo seguo io. Non mandiamo ditte esterne.")]) +
            form())

# ---------------------------------------------------------------- CHI È MARIO
@page("chi-e-mario.html", "Chi è Mario Campilongo | Artigiani Edili", "Mario Campilongo, titolare di Artigiani Edili: 18 anni di lavori in casa, tetti e grondaie a Udine, Trieste e Gorizia.")
def chi():
    tl = [("2008", R("Il primo cantiere: inizio come muratore a Trieste.")), (R("20XX"), R("Metto su la mia squadra e inizio a lavorare su tetti e grondaie.")),
          (R("20XX"), R("Arrivano i lavori in casa: bagni, pavimenti, pittura, cartongesso.")), ("2027", "Nasce Artigiani Edili: il mio nome e la mia faccia su ogni lavoro.")]
    t = "".join(f'<li class="rv"><b>{a}</b><span>{b}</span></li>' for a, b in tl)
    pr = [("Seguo io ogni cantiere", "Dal primo sopralluogo all'ultimo giorno di lavoro: il tuo riferimento sono io."),
          ("Dico quello che serve davvero", "Se basta riparare, non ti propongo di rifare tutto."),
          ("Rispetto la tua casa", "Proteggiamo mobili e pavimenti, e alla fine puliamo."),
          ("Parlo chiaro", "Ti spiego il lavoro con parole semplici, e il prezzo lo sai prima.")]
    p = "".join(f'<div class="card rv d{i}"><h3>{a}</h3><p class="mut">{b}</p></div>' for i, (a, b) in enumerate(pr))
    return (hero("Chi è Mario", "Sono Mario. Da 18 anni sistemo case in Friuli Venezia Giulia.",
                 "Tetti, grondaie e lavori in casa a Udine, Trieste e Gorizia. Non sono un'impresa anonima: quando chiami, rispondo io. Quando lavoriamo a casa tua, ci sono io.",
                 MARIO_HERO, floats=[("a", "Mario Campilongo<small>titolare di Artigiani Edili</small>")]) +
            f'<section class="sec"><div class="wrap" style="max-width:960px">{vbig("Video principale: chi è Mario, i suoi 18 anni, dove lavora, i tre servizi", "miss")}</div></section>' +
            f'''<section class="sec soft"><div class="wrap grid g2"><div class="rv"><p class="kicker">La mia storia</p><blockquote class="q">{R("«Frase di Mario sul perché fa questo lavoro, presa dalla call.»")}</blockquote>
<p>{R("Qui va la storia di Mario in 2-3 paragrafi: come ha iniziato, cosa ha imparato in 18 anni, perché ha deciso di mettere il suo nome e la sua faccia su ogni lavoro. Testo da scrivere dopo una chiacchierata con lui (va bene anche un vocale).")}</p>
<p>Oggi lavoro con la mia squadra nelle province di Udine, Trieste e Gorizia. Facciamo tetti e grondaie, e lavori in casa: bagni, pavimenti, piastrelle, cartongesso, pittura e demolizioni.</p></div>
<div class="rv d1"><ol class="tl">{t}</ol></div></div></section>''' +
            f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Come lavoro</h2></div><div class="grid g4">{p}</div></div></section>' +
            f'''<section class="sec dark"><div class="wrap grid g2 ac"><div class="rv">{ph("FOTO · Mario con la squadra in cantiere, orizzontale", "16/10", "miss")}</div>
<div class="rv d1"><h2>La mia squadra</h2><p class="lead">{R("Siamo in X persone: muratori, piastrellisti, pittori. Lavoriamo insieme da anni.")}</p>
<ul class="check"><li>{O("Lavori in quota con linea vita e dispositivi di sicurezza")}</li><li>{R("Assicurazione per i danni durante il lavoro")}</li><li>{O("Garanzia scritta sui lavori")}</li></ul>
{ph("FOTO · furgone e attrezzatura con il nuovo logo", "16/9", "miss")}</div></div></section>''' +
            f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Cosa dicono di me</h2></div>{phones([phone("Ada Covassi", "Gorizia", "Tetto"), phone("Giuliana", "Pocenia (UD)", "Tetto"), phone("Flaviano", "Gorizia", R("lavoro?")), phone("Sergio Micheli", "Monfalcone", "Tetto")])}</div></section>' +
            zones() + band("Vuoi conoscermi di persona?", "Chiamami o scrivimi: vengo a vedere il lavoro e ti dico cosa serve."))

# ---------------------------------------------------------------- GRONDAIE
@page("riparazione-grondaie.html", "Riparazione grondaie a Udine, Trieste e Gorizia | Artigiani Edili · Mario Campilongo",
      "Grondaia che perde o staccata? Mario la ripara senza cambiarla tutta, a Udine, Trieste e Gorizia. Preventivo senza impegno.")
def grondaie():
    signs = [("Gocciola dalle giunture", "Quando piove l'acqua esce dove i pezzi si uniscono."), ("Si è staccata o piega", "Le staffe hanno ceduto e la grondaia non scarica più bene."),
             ("Trabocca", "È piena di foglie o il tubo è chiuso: l'acqua scende sul muro."), ("Macchie sulla facciata", "Muffa, intonaco rovinato, umidità in casa: spesso la colpa è della grondaia.")]
    sg = "".join(f'<div class="card rv d{i}">{ph("FOTO · " + a.lower(), "4/3", "miss")}<h3>{a}</h3><p class="mut">{b}</p></div>' for i, (a, b) in enumerate(signs))
    what = ["Ripariamo le giunture che perdono", "Cambiamo solo il pezzo rovinato", "Sistemiamo o cambiamo le staffe", "Puliamo grondaie e pluviali", "Montiamo grondaie nuove, quando serve davvero"]
    usp = [("Non la cambiamo tutta", "Se è rotto un pezzo, cambiamo quel pezzo. Non ti chiediamo di rifare tutto se non serve."),
           ("Ponteggio solo dove serve", "Lo montiamo solo nella zona da riparare. Così spendi meno."),
           (O("Garanzia 20 anni"), O("Sulla sigillatura usiamo un sistema brevettato: la riparazione è garantita 20 anni.")),
           ("Prezzo chiaro e documenti pensati da noi", "Nessuna sorpresa sul prezzo. Le pratiche le prepariamo noi.")]
    us = "".join(f'<div class="card rv d{i%4}"><div class="ico">ICONA</div><h3>{a}</h3><p class="mut">{b}</p></div>' for i, (a, b) in enumerate(usp))
    st = [phone(n, R("paese?"), "Grondaie") for n in ["Daniela", "Pietro", "Alberto", "Elvino", "Emilia", "Dina"]]
    return (hero("Riparazione grondaie · Udine, Trieste, Gorizia", "La grondaia perde? La ripariamo senza cambiarla tutta.",
                 "Cambiamo solo il pezzo rovinato e montiamo il ponteggio solo dove serve. Così l'acqua torna a scendere dove deve, e tu spendi meno.",
                 MARIO_HERO, floats=[("a", f"{O('Garanzia 20 anni')}<small>sulla sigillatura</small>"), ("b", "6 clienti<small>raccontano il lavoro in video</small>")]) +
            f'<section class="sec"><div class="wrap grid g2 ac"><div class="rv"><h2>Guarda come ripariamo una grondaia</h2><p class="lead">Mario ti mostra il lavoro, passo per passo.</p></div><div class="rv d1">{vbig("Video grondaie: come Mario ripara una grondaia (rigirare: il video attuale dice Salva Grondaie)", "redo")}</div></div></section>' +
            f'<section class="sec soft"><div class="wrap"><div class="head rv"><h2>Ti succede una di queste cose?</h2><p class="lead">Se la grondaia non scarica bene, l\'acqua rovina muri e facciata. Prima la sistemi, meno spendi.</p></div><div class="grid g4 signs">{sg}</div></div></section>' +
            f'<section class="sec"><div class="wrap grid g2 ac"><div class="rv"><h2>Cosa facciamo</h2><ul class="check">{"".join(f"<li>{w}</li>" for w in what)}</ul>{nR("Materiali che usa Mario (lamiera, rame, PVC?) e se interviene anche d’urgenza.")}</div><div class="rv d1">{ph("FOTO · Mario al lavoro su una grondaia, con la linea vita", "4/3", "miss")}</div></div></section>' +
            f'<section class="sec dark"><div class="wrap"><div class="head rv"><h2>Perché chiamare Mario per la tua grondaia</h2></div><div class="grid g4">{us}</div></div></section>' +
            f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Lavori fatti</h2><p class="lead">Trascina per vedere prima e dopo. Premi play per sentire il cliente.</p></div><div class="grid g3">{ba("Dina", R("paese?"), "Riparazione grondaia")}{ba("Cliente", R("nome e paese?"), "Riparazione grondaia")}{ba("Nuovo lavoro", "Udine o Trieste", "Grondaia", "miss")}</div><div style="margin-top:40px">{phones(st)}</div></div></section>' +
            f'<section class="sec soft"><div class="wrap"><div class="head rv"><h2>Come funziona</h2></div>{steps(STEPS)}</div></section>' +
            reviews() + zones() +
            faq([("Quanto costa riparare una grondaia?", "Dipende da quanto è lunga e da cosa si è rotto. Vengo a vedere e ti faccio un preventivo chiaro, senza impegno."),
                 ("Serve per forza il ponteggio?", "No. Lo montiamo solo nella parte da riparare, e a volte non serve proprio."),
                 ("Quanto tempo ci vuole?", R("Una riparazione di solito si fa in un giorno.")),
                 ("Venite anche d'urgenza, quando piove?", R("Sì, se possibile veniamo a vedere nei giorni successivi alla chiamata.")),
                 ("Conviene riparare o cambiare la grondaia?", "Quasi sempre conviene riparare. Te lo dico al sopralluogo, guardando la grondaia.")]) +
            form("Grondaia rotta? Scrivi a Mario", job="Grondaie"))

# ---------------------------------------------------------------- TETTI
@page("riparazione-tetti.html", "Riparazione tetti a Udine, Trieste e Gorizia | Artigiani Edili · Mario Campilongo",
      "Infiltrazioni o coppi rotti? Mario sistema il tetto senza ponteggi e senza rifarlo tutto, a Udine, Trieste e Gorizia.")
def tetti():
    signs = [("Macchie sul soffitto", "Aloni o muffa nelle stanze sotto il tetto."), ("Coppi rotti o spostati", "Si vedono anche da terra, dopo il vento o la neve."),
             ("Gocce quando piove", "L'acqua entra in soffitta o in camera."), ("Muschio e sporco", "I coppi trattengono acqua e si rovinano prima.")]
    sg = "".join(f'<div class="card rv d{i}">{ph("FOTO · " + a.lower(), "4/3", "ok" if i==1 else "miss")}<h3>{a}</h3><p class="mut">{b}</p></div>' for i, (a, b) in enumerate(signs))
    packs = [("A secco", "Cambiamo i coppi rotti e fissiamo le tegole con la schiuma.", "12 anni", "2 controlli", False),
             ("A scacchiera", "Cambiamo i coppi rotti e fissiamo con la schiuma le file di coppi sopra e sotto.", "20 anni", "4 controlli", True),
             ("Super", "Cambiamo tutti i coppi rotti e fissiamo con la schiuma ogni singolo coppo.", "25 anni", "5 controlli", False)]
    pk = "".join(f'<div class="pack rv d{i}{" top" if t else ""}">{"<span class=tg>La più scelta</span>" if t else ""}<h3>{n}</h3><p class="mut">{d}</p><ul><li>Per tetti da 70 a 140 mq</li><li>{O("Garanzia " + g)}</li><li>{O(c + " negli anni dopo il lavoro")}</li></ul><a class="btn {"p" if t else "s"}" href="#modulo">Chiedi un preventivo</a></div>' for i, (n, d, g, c, t) in enumerate(packs))
    why = [("Senza ponteggi", O("Lavoriamo in sicurezza con linea vita e imbragature: niente ponteggi intorno a casa.")),
           ("Casa protetta anche se piove", O("Durante i lavori il tetto resta coperto: in casa non entra acqua.")),
           ("Pochi giorni di lavoro", O("Iniziamo entro 5-8 giorni lavorativi dal sì e finiamo in 3-5 giorni.")),
           ("Un solo referente", "Ti segue Mario dall'inizio alla fine. Non devi chiamare nessun altro.")]
    wy = "".join(f'<div class="card rv d{i}"><div class="ico">ICONA</div><h3>{a}</h3><p class="mut">{b}</p></div>' for i, (a, b) in enumerate(why))
    bas = [ba("Ada Covassi", "Gorizia", "Tetto"), ba("Sergio Micheli", "Monfalcone (GO)", "Tetto"), ba("Germana", "Gradisca d'Isonzo (GO)", "Tetto"),
           ba("Giuliana", "Pocenia (UD)", "Tetto"), ba("Antonio", R("paese?"), "Tetto"), ba("Cristina", R("paese?"), "Tetto")]
    st = [phone("Ada Covassi", "Gorizia", "Tetto"), phone("Sergio Micheli", "Monfalcone", "Tetto"), phone("Germana", "Gradisca d'Isonzo", "Tetto"),
          phone("Giuliana", "Pocenia (UD)", "Tetto"), phone("Antonio", R("paese?"), "Tetto"), phone("Cristina", R("paese?"), "Tetto")]
    return (hero("Riparazione tetti · Udine, Trieste, Gorizia", f"Ti entra acqua dal tetto? Lo sistemiamo in pochi giorni, {O('senza ponteggi')}.",
                 "Cambiamo i coppi rotti e li fissiamo con la schiuma, per fermare le infiltrazioni. Senza rifare tutto il tetto.",
                 MARIO_HERO, floats=[("a", f"{O('Fino a 25 anni')}<small>di garanzia</small>"), ("b", "9 clienti<small>con foto prima e dopo</small>")]) +
            ticker(["Senza ponteggi", O("Lavoro in 3-5 giorni"), O("Garanzia fino a 25 anni"), "Controlli negli anni dopo", "Preventivo senza impegno"]) +
            f'<section class="sec"><div class="wrap grid g2 ac"><div class="rv"><h2>Guarda come lavoriamo sul tetto</h2><p class="lead">Mario ti mostra il lavoro da vicino, sul tetto.</p></div><div class="rv d1">{vbig("Video tetti: come Mario lavora sul tetto (rigirare: il video attuale dice Salva Tetto)", "redo")}</div></div></section>' +
            f'<section class="sec soft"><div class="wrap"><div class="head rv"><h2>I segnali da non ignorare</h2><p class="lead">Un coppo rotto oggi è un soffitto da rifare domani. Prima intervieni, meno spendi.</p></div><div class="grid g4 signs">{sg}</div></div></section>' +
            f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Tre modi per sistemare il tuo tetto</h2><p class="lead">Al sopralluogo Mario ti dice quale serve davvero. Il prezzo lo sai prima di firmare e non cambia.</p></div><div class="packs">{pk}</div><p class="mut rv" style="margin-top:24px">Il tetto è più grande di 140 mq? {O("Il costo non raddoppia: per un tetto da 150 a 300 mq sale dal 12% al 17%.")}</p></div></section>' +
            f'<section class="sec dark"><div class="wrap"><div class="head rv"><h2>Perché chiamare Mario per il tuo tetto</h2></div><div class="grid g4">{wy}</div></div></section>' +
            f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Tetti sistemati, clienti contenti</h2><p class="lead">Trascina per vedere prima e dopo.</p></div><div class="grid g3">{"".join(bas)}</div><div style="margin-top:48px">{phones(st)}</div></div></section>' +
            f'''<section class="sec soft"><div class="wrap grid g2"><div class="rv"><h2>È il lavoro giusto per te se…</h2><ul class="check"><li>Il tetto ha bisogno di manutenzione, non va rifatto da zero</li><li>Sei il proprietario di casa, o decidi tu insieme alla famiglia</li></ul></div>
<div class="rv d1"><h2>Come funziona</h2>{steps([("Sopralluogo", "Mario sale a vedere il tetto e ti dice cosa serve."), ("Preventivo bloccato", "Tutto incluso. La cifra non cambia."), ("Partiamo", O("entro 5-8 giorni lavorativi dal tuo sì."))], False)}</div></div></section>''' +
            reviews() + zones() +
            faq([("Come calcolo i metri quadri del mio tetto?", "Basta moltiplicare la lunghezza per la larghezza della casa. Per una misura più precisa ci pensa Mario al sopralluogo."),
                 ("Se il tetto è il doppio, costa il doppio?", O("No. Per un tetto da 150 a 300 mq il costo sale dal 12% al 17%.")),
                 ("Serve rifare tutto il tetto?", "Spesso no. Se la struttura è buona, basta cambiare i coppi rotti e fissarli."),
                 ("Posso avere le detrazioni fiscali?", O("Sì, per alcuni lavori. Te lo diciamo al sopralluogo.")),
                 ("Cosa succede se piove durante i lavori?", O("Il tetto resta sempre coperto: in casa non entra acqua."))]) +
            form("Problemi al tetto? Scrivi a Mario", job="Tetto"))

# ---------------------------------------------------------------- LAVORI IN CASA
@page("ristrutturazioni.html", "Ristrutturazioni e lavori in casa a Udine, Trieste e Gorizia | Artigiani Edili · Mario Campilongo",
      "Bagni, pavimenti, piastrelle, pittura e cartongesso chiavi in mano a Udine, Trieste e Gorizia. Un solo referente: Mario.")
def casa():
    srv = [("Bagni", "Rifacciamo il bagno da zero o cambiamo solo quello che serve."), ("Pavimenti e piastrelle", "Posa di pavimenti nuovi, dentro e fuori casa."),
           ("Pittura", "Pareti interne e facciate, con prodotti a basso odore."), ("Cartongesso e controsoffitti", "Pareti, nicchie e controsoffitti su misura."),
           ("Demolizioni", "Togliamo muri, pavimenti e rivestimenti vecchi."), (O("Impianti idraulici ed elettrici"), O("Li facciamo noi o con chi?"))]
    sv = "".join(f'<div class="card rv d{i%3}">{ph("FOTO · lavoro finito: " + html.escape(a if "<" not in a else "impianti"), "4/3", "miss")}<h3 style="margin-top:14px">{a}</h3><p class="mut">{b}</p></div>' for i, (a, b) in enumerate(srv))
    key = [("Un solo referente", "Ti segue Mario. Muratori, piastrellisti e pittori li coordiniamo noi."), ("La nostra squadra", "Lavori fatti dalla nostra squadra, non da ditte prese al momento."),
           ("Preventivo dettagliato", "Costi concordati prima. Ogni modifica la facciamo solo se la approvi tu."), (O("Le pratiche le seguiamo noi"), O("Permessi e documenti: ci pensiamo noi."))]
    ky = "".join(f'<li><b>{a}</b> · {b}</li>' for a, b in key)
    return (hero("Ristrutturazioni e lavori in casa · Udine, Trieste, Gorizia", "Bagno, pavimenti o pareti da rifare? Ci pensa Mario, chiavi in mano.",
                 "Un solo referente per tutto il lavoro. Tu non devi chiamare e coordinare nessuno: ti dico cosa facciamo, quanto costa e quando finiamo.",
                 MARIO_HERO, chips=["Bagni", "Pavimenti", "Piastrelle", "Pittura", "Cartongesso", "Demolizioni"]) +
            f'<section class="sec" style="padding-bottom:0"><div class="wrap"><p class="alert">Questa pagina dipende dal piano strategico: se scegliamo 2 o 3 lavori su cui puntare (per esempio bagni e pavimenti), la pagina si concentra su quelli. Oggi non abbiamo foto né video dei lavori in casa.</p></div></section>' +
            f'<section class="sec"><div class="wrap grid g2 ac"><div class="rv"><h2>Guarda un nostro cantiere</h2><p class="lead">Mario ti porta dentro un lavoro vero, dall\'inizio alla fine.</p></div><div class="rv d1">{vbig("Video lavori in casa: Mario racconta un bagno o un pavimento rifatto", "miss")}</div></div></section>' +
            f'<section class="sec soft"><div class="wrap"><div class="head rv"><h2>Cosa facciamo in casa</h2></div><div class="grid g3">{sv}</div></div></section>' +
            f'<section class="sec dark"><div class="wrap grid g2 ac"><div class="rv"><h2>Chiavi in mano vuol dire che…</h2><ul class="check">{ky}</ul></div><div class="rv d1">{ph("FOTO · Mario e la squadra durante un lavoro in casa", "4/3", "miss")}</div></div></section>' +
            f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Lavori fatti</h2><p class="lead">Trascina per vedere prima e dopo.</p></div><div class="grid g3">{ba("Cliente", "paese", "Bagno", "miss")}{ba("Cliente", "paese", "Pavimento", "miss")}{ba("Cliente", "paese", "Pittura", "miss")}</div><div style="margin-top:48px">{phones([phone("Cliente", "paese", "Bagno", "miss"), phone("Cliente", "paese", "Pavimento", "miss"), phone("Cliente", "paese", "Cartongesso", "miss")])}</div></div></section>' +
            f'<section class="sec soft"><div class="wrap"><div class="head rv"><h2>Come funziona</h2></div>{steps(STEPS)}</div></section>' +
            reviews() + zones() +
            faq([("Quanto tempo ci vuole per rifare un bagno?", R("Di solito tra 1 e 2 settimane, dipende dal lavoro.")),
                 ("Posso stare in casa durante i lavori?", R("Sì, nella maggior parte dei casi. Organizziamo il lavoro per darti meno fastidio possibile.")),
                 ("Fate anche lavori piccoli, come una sola stanza?", R("Sì. Anche una parete da pitturare o un pavimento di una stanza.")),
                 ("Pensate voi alle pratiche?", O("Sì, permessi e documenti li seguiamo noi.")),
                 ("Ci sono bonus per questi lavori?", R("Per alcuni lavori sì. Te lo diciamo al sopralluogo."))]) +
            form("Vuoi rinnovare casa? Scrivi a Mario", job="Bagno"))

# ---------------------------------------------------------------- LAVORI FATTI
JOBS = [
    ("Ada Covassi", "Gorizia", "go", "tetti", True, True), ("Sergio Micheli", "Monfalcone (GO)", "go", "tetti", True, True),
    ("Germana", "Gradisca d'Isonzo (GO)", "go", "tetti", True, True), ("Giuliana", "Pocenia (UD)", "ud", "tetti", True, True),
    ("Antonio", None, "nd", "tetti", True, True), ("Cristina", None, "nd", "tetti", True, True),
    ("Flaviano", "Gorizia", "go", None, True, False), ("Dina", None, "nd", "grondaie", True, True),
    ("Cliente senza nome", None, "nd", "grondaie", False, True),
    ("Daniela", None, "nd", "grondaie", True, False), ("Pietro", None, "nd", "grondaie", True, False), ("Alberto", None, "nd", "grondaie", True, False),
    ("Elvino", None, "nd", "grondaie", True, False), ("Emilia", None, "nd", "grondaie", True, False),
    ("Desna", "Maniago (PN)", "altro", "tetti", True, True), ("Franco", "Maniago (PN)", "altro", "tetti", True, True),
    ("Riccardo", "Cittadella (PD)", "altro", "tetti", True, True), ("Luca", "Jesolo (VE)", "altro", "tetti", True, False),
]
TN = {"tetti": "Tetto", "grondaie": "Grondaie", "casa": "Lavoro in casa"}

def jobcard(n, place, c, t, vid, bef, miss=False):
    pl = place or R("paese?")
    tl = TN.get(t) if t else R("che lavoro?")
    out = f'<p class="note tbc" style="margin:0 0 8px">Fuori zona: lo teniamo?</p>' if c == "altro" else ""
    b = ba(n, pl, tl, "miss" if miss else "ok") if (bef or miss) else f'<div>{ph("MANCANO LE FOTO PRIMA E DOPO · " + n, "4/3", "miss")}</div>'
    v = phone(n, pl, tl, "miss" if (miss or not vid) else "ok") if True else ""
    return f'<article class="job{" miss" if miss else ""}" data-t="{t or "nd"}" data-c="{c}">{out}{b}{v}</article>'

@page("lavori-e-recensioni.html", "Lavori fatti e recensioni | Artigiani Edili · Mario Campilongo",
      "Foto prima e dopo e videotestimonianze dei lavori di Mario Campilongo: tetti, grondaie e lavori in casa a Udine, Trieste e Gorizia.")
def lavori():
    cards = "".join(jobcard(*j) for j in JOBS)
    cards += jobcard("Cliente", "Trieste", "ts", "tetti", False, False, True) + jobcard("Cliente", "Trieste", "ts", "grondaie", False, False, True)
    cards += "".join(jobcard("Cliente", R("paese"), "nd", "casa", False, False, True) for _ in range(3))
    ft = "".join(f'<button data-f="t" data-v="{v}" aria-pressed="{str(v=="tutti").lower()}">{l}</button>' for v, l in [("tutti", "Tutti i lavori"), ("tetti", "Tetti"), ("grondaie", "Grondaie"), ("casa", "Lavori in casa")])
    fc = "".join(f'<button data-f="c" data-v="{v}" aria-pressed="{str(v=="tutte").lower()}">{l}</button>' for v, l in [("tutte", "Tutte le zone"), ("ud", "Udine"), ("ts", "Trieste"), ("go", "Gorizia")])
    return (f'''<section class="hero"><div class="wrap"><div class="rv" style="max-width:820px"><p class="kicker">Lavori fatti e recensioni</p><h1>Lavori veri, clienti veri.</h1>
<p class="lead">Ogni lavoro con le foto prima e dopo, scattate dallo stesso punto, e il cliente che racconta com'è andata. Scegli il lavoro o la zona.</p></div></div></section>''' +
            f'<section class="sec" style="padding-top:24px"><div class="wrap"><div class="filters" role="group" aria-label="Tipo di lavoro">{ft}</div><div class="filters" role="group" aria-label="Zona">{fc}</div>{nR("8 clienti senza paese e liberatorie anche dei clienti passati. Ogni mese qui si aggiungono i lavori nuovi.")}<div class="jobs" style="margin-top:20px">{cards}</div></div></section>' +
            reviews("Tutte le recensioni Google", f'<p style="margin-top:18px"><a class="btn s" href="#">Lascia una recensione a Mario</a></p>') +
            band("Il prossimo lavoro può essere a casa tua.", "Chiama o scrivi a Mario: vengo a vedere e ti dico cosa serve."))

# ---------------------------------------------------------------- CITTÀ
CITIES = {
    "udine": dict(name="Udine", prov="provincia di Udine", intro="la città e i paesi della provincia, dalla pianura alla collina",
                  local="Qui piove tanto: grondaie e tetti lavorano più che altrove. Controllarli prima dell'autunno evita danni più grandi.",
                  comuni="Udine, Tavagnacco, Pasian di Prato, Cervignano del Friuli, Codroipo, Latisana, Cividale del Friuli, Pocenia",
                  jobs=[("Giuliana", "Pocenia (UD)", "Tetto", "ok")], need=2),
    "trieste": dict(name="Trieste", prov="provincia di Trieste", intro="la città e il Carso",
                    local="Con la bora, coppi e grondaie si spostano e si staccano. Dopo una giornata di vento forte vale la pena dare un'occhiata.",
                    comuni="Trieste, Muggia, Duino Aurisina, Sgonico, Monrupino, San Dorligo della Valle",
                    jobs=[], need=3),
    "gorizia": dict(name="Gorizia", prov="provincia di Gorizia", intro="Gorizia, il Collio, l'Isontino e Monfalcone",
                    local="Abbiamo già sistemato tetti a Gorizia, Monfalcone e Gradisca. Conosciamo le case della zona e come sono costruite.",
                    comuni="Gorizia, Monfalcone, Gradisca d'Isonzo, Ronchi dei Legionari, Cormons, Grado, Staranzano",
                    jobs=[("Ada Covassi", "Gorizia", "Tetto", "ok"), ("Sergio Micheli", "Monfalcone", "Tetto", "ok"), ("Germana", "Gradisca d'Isonzo", "Tetto", "ok")], need=0),
}

def city(key):
    d = CITIES[key]; n = d["name"]
    sv = [("riparazione-grondaie.html", "Grondaie", f"Grondaie che perdono o staccate a {n}"), ("riparazione-tetti.html", "Tetti", f"Infiltrazioni e coppi rotti a {n}"), ("ristrutturazioni.html", "Lavori in casa", f"Bagni, pavimenti e pittura a {n}")]
    svc = "".join(f'<a class="card rv d{i}" href="{h}" style="text-decoration:none"><div class="ico">ICONA</div><h3>{t}</h3><p class="mut">{s}</p><u>Scopri di più →</u></a>' for i, (h, t, s) in enumerate(sv))
    bas = "".join(ba(a, b, c, s) for a, b, c, s in d["jobs"]) + "".join(ba("Nuovo lavoro", f"{n}", "Tetto, grondaia o lavoro in casa", "miss") for _ in range(d["need"]))
    ph_ = [phone(a, b, c) for a, b, c, s in d["jobs"]] + [phone("Cliente", n, "Videotestimonianza", "miss") for _ in range(max(d["need"], 1))]
    if key == "gorizia": ph_.insert(0, phone("Flaviano", "Gorizia", R("che lavoro?")))
    return (hero(f"Impresa edile a {n} · Artigiani Edili", f"Tetti, grondaie e lavori in casa a {n}. Arriva Mario.",
                 f"Lavoriamo a {d['intro']}. Chiami, vengo a vedere e ti dico cosa serve. Il lavoro lo segue la mia squadra, non una ditta da fuori.",
                 ph(f"FOTO · Mario a {n}, in un posto riconoscibile della città o davanti a un cantiere della zona", "4/5", "miss", "big"),
                 floats=[("a", f"{n}<small>e {d['prov']}</small>")]) +
            f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Cosa facciamo a {n}</h2></div><div class="grid g3">{svc}</div></div></section>' +
            f'<section class="sec soft"><div class="wrap"><div class="head rv"><h2>Lavori fatti in {d["prov"]}</h2><p class="lead">Clienti della tua zona, con le foto prima e dopo.</p>{nR(f"Lavori e videotestimonianze girati a {n}: oggi ne abbiamo {len(d["jobs"]) + (1 if key=="gorizia" else 0)}.") if d["need"] else ""}</div><div class="grid g3">{bas}</div><div style="margin-top:48px">{phones(ph_)}</div></div></section>' +
            f'''<section class="sec"><div class="wrap grid g2 ac"><div class="rv"><h2>Perché chiamare un artigiano della zona</h2><p class="lead">{d["local"]}</p><ul class="check"><li>Arriviamo prima per il sopralluogo</li><li>Conosciamo le case e il clima della zona</li><li>Se serve, torniamo a controllare il lavoro</li></ul></div>
<div class="rv d1"><h3>Dove lavoriamo in {d["prov"]}</h3><p>{R(d["comuni"])}</p>{nR("Elenco dei comuni dove lavora Mario, da confermare.")}{ph(f"MAPPA · clienti serviti in {d['prov']}", "16/10")}</div></div></section>''' +
            reviews(f"Cosa dicono i clienti") +
            faq([(f"Venite anche nei paesi intorno a {n}?", f"Sì, in tutta la {d['prov']}. {R('Nei comuni più lontani il sopralluogo è comunque gratuito.')}"),
                 (f"In quanto tempo venite a vedere a {n}?", R("Di solito entro pochi giorni dalla chiamata.")),
                 ("Fate anche lavori piccoli?", R("Sì, anche una grondaia che gocciola o qualche coppo rotto.")),
                 ("Chi viene a fare il lavoro?", "La squadra di Mario, e il cantiere lo segue lui.")], f"Domande da {n}") +
            form(f"Chiedi un preventivo a {n}"))

for k in CITIES:
    PAGES[f"impresa-edile-{k}.html"] = (f"Impresa edile a {CITIES[k]['name']} | Tetti, grondaie e lavori in casa · Artigiani Edili",
                                        f"Mario Campilongo, Artigiani Edili: tetti, grondaie e lavori in casa a {CITIES[k]['name']} e in {CITIES[k]['prov']}.", (lambda k=k: city(k)))

# ---------------------------------------------------------------- CONTATTI
@page("contatti.html", "Contatti e preventivo | Artigiani Edili · Mario Campilongo", "Chiama o scrivi a Mario Campilongo per un preventivo senza impegno a Udine, Trieste e Gorizia.")
def contatti():
    cards = [("Chiama Mario", TEL, TELH, "Rispondo io."), ("Scrivi su WhatsApp", O("numero da confermare"), WA, "Puoi mandarmi anche le foto del problema."), ("Email", R("info@dominio-nuovo.it"), "#", "Se preferisci scrivere con calma.")]
    cc = "".join(f'<a class="card rv d{i}" href="{h}" style="text-decoration:none"><div class="ico">ICONA</div><h3>{a}</h3><p style="font-size:22px;font-weight:700">{b}</p><p class="mut">{c}</p></a>' for i, (a, b, h, c) in enumerate(cards))
    return (f'''<section class="hero"><div class="wrap"><div class="rv" style="max-width:820px"><p class="kicker">Contatti</p><h1>Parla direttamente con Mario.</h1>
<p class="lead">Niente centralino. Chiamami, scrivimi su WhatsApp o compila il modulo: ti richiamo io.</p></div><div class="grid g3" style="margin-top:36px">{cc}</div></div></section>''' +
            form("Chiedi un preventivo senza impegno") +
            f'''<section class="sec"><div class="wrap grid g2"><div class="rv"><h2>Cosa succede dopo</h2>{steps([("Ti richiamo", O("Entro 24 ore, per capire cosa ti serve.")), ("Vengo a vedere", R("Sopralluogo gratuito, nel giorno che preferisci.")), ("Ricevi il preventivo", "Chiaro, con tutto dentro.")])}</div>
<div class="rv d1"><h2>Dove siamo</h2><p>{O("Sede: Trieste, indirizzo da scegliere (Via della Cereria 12 o Via del Veltro 21)")}</p><p>{R("Orari: lunedì–venerdì 8–18, sabato 8–12")}</p><p>Lavoriamo nelle province di Udine, Trieste e Gorizia.</p>{ph("MAPPA · sede e zone servite", "16/10")}</div></div></section>''')

@page("grazie.html", "Grazie | Artigiani Edili · Mario Campilongo", "Richiesta inviata a Mario Campilongo.")
def grazie():
    return (f'''<section class="hero"><div class="wrap grid g2 ac"><div class="rv"><p class="kicker">Richiesta inviata</p><h1>Grazie! Ti richiamo io.</h1>
<p class="lead">Ho ricevuto la tua richiesta. Ti chiamo {O("entro 24 ore")} per capire cosa ti serve e fissare il sopralluogo.</p>
<p class="mut small">Pagina fuori dalle 10: serve per contare le richieste che arrivano dagli annunci.</p><div class="ctas"><a class="btn s" href="lavori-e-recensioni.html">Intanto guarda i lavori fatti</a></div></div>
<div class="rv d1">{ph("FOTO · Mario sorridente (una delle foto da solo)", "4/5", "ok")}</div></div></section>''')

exec(open(os.path.join(OUT, "home2.py")).read())
exec(open(os.path.join(OUT, "pages2.py")).read())
import re
for slug, (title, desc, f) in PAGES.items():
    with open(os.path.join(OUT, slug), "w") as fh:
        fh.write(shell(slug, title, desc, f()))
# Versioni Ads delle 3 pagine servizio: senza menu, senza link ad altre pagine, noindex
for src, dst in ({} if not SHOW_ADS else ADS).items():
    title, desc, f = PAGES[src]
    out = shell(dst, title, desc, f(), ads=True)
    a = out.index('<footer class="foot"><div class="wrap grid g4">'); b = out.index('</div><div class="wrap legal">')
    out = out[:a] + f'''<footer class="foot"><div class="wrap"><p class="logo"><span class="lg">LOGO</span><span>Artigiani Edili<small>Mario Campilongo</small></span></p><p>Tel. <a href="{TELH}">{TEL}</a> · WhatsApp {O("(numero da confermare)")} · {O("Sede: Trieste")}</p>''' + out[b:]
    out = out.replace('<a class="logo" href="index.html">', '<a class="logo" href="#">')
    out = re.sub(r'href="(?!tel:|https?:)[a-z0-9-]+\.html(#[a-z]+)?"', 'href="#modulo"', out)
    out = re.sub(r'<p style="text-align:center;margin-top:20px"><a class="btn w" href="#modulo">Guarda tutti i lavori</a></p>', '', out)
    with open(os.path.join(OUT, dst), "w") as fh:
        fh.write(out)
print("ok", len(PAGES) + len(ADS))
