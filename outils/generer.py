"""Régénère les pages pays à partir de outils/pays.txt et outils/chiffres.json.
Usage (depuis la racine du site) : python outils/generer.py
Les photos d'origine sont listées dans outils/photos.json ; une photo n'est affichée
que si elle vient du dossier du pays (sinon : carte texte)."""
import json, os, re, html
RAC = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(RAC)
e = html.escape
chiffres = json.load(open('outils/chiffres.json')); photos = json.load(open('outils/photos.json', encoding='utf-8'))
SANS_PM = {'za','ao','bj','bw','gh','ke','lr','mw','ng','zm','zw','gm','ss','sl','er'}
ROI = {'ma','ls','sz'}; CHEF = {'ml','bf','ne','gn','mg','sd','ly','ga','td'}
# En-têtes d'origine montrant le drapeau d'un autre pays : remplacés par le bon
DRAPEAU_FAUX = {'cf','et','sd','ga','gm','sn','lr','tn'}
COURT = {'za':'AF. SUD','cf':'CENTRAFRIQUE','cd':'RD CONGO','cg':'CONGO','ci':"CÔTE D'IVOIRE",'gq':'GUINÉE ÉQ.','bf':'BURKINA'}
TITRE = {'za':('AFRIQUE','DU SUD'),'cf':('RÉPUBLIQUE','CENTRAFRICAINE'),'cd':('RÉPUBLIQUE','DÉMOCRATIQUE DU CONGO'),'cg':('RÉPUBLIQUE','DU CONGO'),
         'ci':('CÔTE',"D'IVOIRE"),'gq':('GUINÉE','ÉQUATORIALE'),'gw':('GUINÉE','BISSAU'),'bf':('BURKINA','FASO'),'ss':('SOUDAN','DU SUD'),'sl':('SIERRA','LEONE')}
fr = lambda x, n=1: f'{x:,.{n}f}'.replace(',', '\u202f').replace('.', ',')
def web(p):
    w = 'img-web/' + os.path.splitext(p)[0] + '.webp'
    if not os.path.exists(w):  # deux photos au nom identique : l'extension est ajoutée
        b, x = os.path.splitext(p); w = f'img-web/{b}-{x[1:].lower()}.webp'
    if not os.path.exists(w): print('photo web absente :', p)
    return e(w)
def pop(n): return f'{fr(n/1e6)} millions' if n >= 2e6 else f'{fr(n/1e6)} million'
n_pages = 0
blocs = re.sub(r'(?m)^#.*\n', '', open('outils/pays.txt', encoding='utf-8').read()).strip().split('\n\n')
for b in blocs:
    l = b.strip().split('\n')
    fic, i2, i3, dos, nom, art, de, adj, cap, css = l[0].split(';')
    ph = photos.get(fic, {}); css = ph.get('css', css); C = chiffres[i3]
    ok = lambda p: p.split('/')[0] == dos
    lieux = l[1].split(';'); plats = l[2].split(';')
    court = COURT.get(i2, nom); L1, L2 = TITRE.get(i2, (nom, ''))
    ti = lambda x: e(x.upper(), quote=False)
    def carte(i, t):
        cl = ('abidjan', 'Assinie', 'basilic')[i % 3]
        if t[0] == '*': return f"""
        <div class="card1">
            <div class="tuile">{e(t[1:], quote=False)}</div>
        </div>"""
        badge = t if i2 == 'ci' else court
        return f"""
        <div class="card1">
            <img src="{web(ph['lieux'][i])}" alt="{e(t)}">
            <h3 class="{cl}">{ti(badge)}</h3>
        </div>"""
    sections = ''.join('\n       <section class="card">' + ''.join(carte(i, lieux[i]) for i in range(d, d + 3)) + '\n       </section>' for d in range(0, len(lieux), 3))
    assi = ''
    for i, t in enumerate(plats):
        desc = ' class="descend"' if i % 2 else ''
        vis = f'<div class="tuile{" descend" if i % 2 else ""}">{e(t[1:2])}</div>' if t[0] == '*' else f'<img src="{web(ph["plats"][i])}" alt="{e(t)}"{desc} loading="lazy">'
        n = t.lstrip('*'); lg = ' class="long"' if len(n) > 9 else ''
        assi += f"""
        <div class="gastronomie1">
            {vis}
            <h2{lg}>{e(n, quote=False)}</h2>
        </div>"""
    chef = 'LE ROI' if i2 in ROI else "CHEF DE L'ÉTAT" if i2 in CHEF else 'PRÉSIDENT'
    roles = ['MEMBRE DU GOUVERNEMENT' if i2 in SANS_PM else '1ER MINISTRE', chef, 'GOUVERNEUR',
             "MINISTRE DE L'AGRICULTURE", 'MINISTRE DE LA DÉFENSE', "MINISTRE DE L'ÉDUCATION"]
    P = list(zip(roles, ph.get('politique', [])))
    un = ''.join(f"""
        <div class="homme1">
            <img src="{web(p)}" alt="" height="{400 if k == 1 else 250}px" loading="lazy">
            <h3>{r}</h3>
        </div>""" for k, (r, p) in enumerate(P[:3]) if ok(p))
    deux = ''.join(f"""
        <div class="ministre1">
            <img src="{web(p)}" alt="" loading="lazy">
            <h3>{r}</h3>
        </div>""" for r, p in P[3:] if ok(p))
    pol = f"""
    <div class="POLITIQUE">
        <h2>Découvrez les responsables politiques clés</h2>
    </div>
    <div class="homme">{un}
    </div>
    <div class="minitre">{deux}
    </div>""" if un else '\n    <div class="minitre">\n    </div>'
    cul = ''.join(f'\n            <img src="{web(p)}" alt="" loading="lazy">' for p in ph.get('culture', []) if ok(p))
    cul = f'\n        <div class="imgculture">{cul}\n        </div>' if cul else ''
    agr = ''.join(f"""
        <div class="{c}">
            <img src="{web(p)}" alt="" loading="lazy">
        </div>""" for c, p in zip(('ecimg', 'ecimg1', 'ecimg2'), ph.get('agri', [])))
    (pib, apib), (hab, ahab), (sup, _) = C['NY'], C['SP'], C['AG']
    A = adj if adj[:3] == 'du ' else re.sub(r' \(.*', '', adj)
    entete = f'drapeaux/{i2}.png' if i2 in DRAPEAU_FAUX or 'entete' not in ph else web(ph['entete'])
    bandeau = f'<img src="{web(ph["bandeau"])}" alt="">'
    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Découvrez {e(art, quote=False)}</title>
    <link rel="stylesheet" href="{e(css, quote=False)}">
    <link rel="stylesheet" href="pays-responsive.css">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Kavoon&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css">
</head>
<body>
    <header>
        <img src="{entete}" alt="">
        <div class="link">
            <ul>
                <a href="index.html"><li>ACCUEIL</li></a>
                <a href="#Presentation"><li>PRÉSENTATION</li></a>
                <a href="#Decouverte"><li>DÉCOUVERTE</li></a>
            </ul>
        </div>
        <div class="presentation">
            <h4>PRÉSENTATION</h4>
        </div>
        <div class="ivory">
            <h1>{ti(L1)}</h1>
        </div>
        <div class="ivoire">
            <h1>{ti(L2)}</h1>
        </div>
        <div class="welcom">
            <h1>
                Bienvenue
            </h1>
        </div>
    </header>
    <main>
       <div class="write" id="Accueil">
        <h1>Découvrez les plus beaux endroits {e(de, quote=False)}</h1>
        <p>Découvrez les paysages naturels, les traditions locales et les lieux emblématiques qui font la richesse de ce pays.</p>
       </div>
       <div class="verticale">
       </div>{sections}
       <div class="chiffre">
        <h1>LES CHIFFRES CLÉS</h1>
    </div>
    <div class="image2">
        {bandeau}
    </div>
    <div class="pib" id="Presentation">
        <h1>PIB</h1>
        <h1>POPULATION</h1>
        <h1>SUPERFICIE</h1>
    </div>
    <div class="ligne1">
    </div>
    <div class="ligne2">
    </div>
    <div class="autre">
        <h2>{fr(pib/1e9)} milliards USD{f" ({apib})" if int(apib) < 2020 else ""}</h2>
        <h2 class="hab">{pop(hab)}</h2>
        <h2>{fr(sup, 0)} km²</h2>
    </div>{pol}
    <div class="culture">
        <h1>LA CULTURE {ti(A)}</h1>
        <p>Découvrez les expressions artistiques, les fêtes, les savoir-faire et les traditions qui animent ce pays.</p>
    </div>
    <div class="ln1">
    </div>
    <div class="general">
        <div class="ivor" id="Decouverte">
            <h1>LE PAYS</h1>
            <p>Capitale : {e(cap, quote=False)}</p>
            <p>{e(l[3], quote=False)}</p>
        </div>{cul}
    </div>
    <div class="gastronomie">
        <h1>GASTRONOMIE {ti(A)}</h1>
        <p>Explorez une cuisine locale variée, préparée avec des produits du terroir et des recettes transmises de génération en génération.</p>
    </div>
    <div class="ln2">
    </div>
    <div class="imgA">{assi}
    </div>
    <section class="economie">
        <div class="ecriture">
            <div class="ln10">
            </div>
            <div style="margin-bottom: 20px;" class="droits"><h1>L'AGRICULTURE {ti(A)}</h1></div>
            <p class="droits">{e(l[4], quote=False)}</p>
        </div>{agr}
    </section>
    </main>
    <div class="bientot">
        <h1>À bientôt</h1>
    </div>
    <footer>
        <div class="footer">
            <div>
                <h1>Contact :</h1>
                <p>Cel : 0576042964</p>
            </div>
            <div>
                <h1>Email :</h1>
                <p>KoneYves@gmail.com</p>
                <p>YvesRoland@gmail.com</p>
            </div>
            <div>
                <h1>Réseaux :</h1>
                <i class="fa-brands fa-instagram"></i>
                <i class="fa-brands fa-square-x-twitter"></i>
                <i class="fa-brands fa-linkedin"></i>
            </div>
            <a href="index.html" class="icone" aria-label="Retour à la carte"><i class="fa-solid fa-house"></i></a>
        </div>
    </footer>
</body>
</html>
"""
    open(fic, 'w', encoding='utf-8', newline='\n').write(page)
    n_pages += 1
print(n_pages, 'pages')
