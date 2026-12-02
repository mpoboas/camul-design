# -*- coding: utf-8 -*-
"""Gera as páginas estáticas da plataforma a partir de data.py. Correr na raiz: python3 tools/gen.py"""
import html, json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from data import *

E = html.escape
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@300..800&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">'
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23000'/%3E%3Ccircle cx='21' cy='11' r='4' fill='%23d0412e'/%3E%3C/svg%3E"
NAV = [("index.html", "Início"), ("mooc.html", "MOOC"), ("portfolio.html", "Portfólio"), ("faq.html", "FAQ")]


def head(title, desc):
    return f'''<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="{ICON}">
<title>{E(title)}</title>
{FONTS}
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a class="skip" href="#conteudo">Saltar para o conteúdo</a>
'''


def nav(cur):
    items = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<nav class="gnav gut" aria-label="Navegação principal">
  <div class="max">
    <a class="brand" href="index.html" aria-label="Plataforma CAMUL, página inicial"><i aria-hidden="true"></i><span>Plataforma CAMUL</span></a>
    <ul>{items}</ul>
  </div>
</nav>
'''


FOOT = '''<footer class="gfoot gut">
  <div class="max">
    <div><b>Plataforma CAMUL · Grupo 3</b>Conceção e Autoria Multimédia, Mestrado em Engenharia Informática, Instituto Superior de Engenharia do Porto, 2026/2027.</div>
    <div><b>Plataforma</b><ul><li><a href="index.html">Início</a></li><li><a href="mooc.html">MOOC</a></li><li><a href="portfolio.html">Portfólio</a></li><li><a href="faq.html">FAQ</a></li></ul></div>
    <div><b>Informação</b><ul><li><a href="privacidade.html">Privacidade</a></li><li><a href="composicao.html#equipa">Equipa</a></li><li><a href="''' + UDEMY + '''">Curso no Udemy</a></li></ul></div>
  </div>
</footer>
'''


CRUMB = {"mooc.html": "MOOC", "portfolio.html": "Portfólio", "faq.html": "FAQ", "privacidade.html": "Privacidade", "obrigado.html": "Mensagem enviada"}
def crumbs(fn):
    if fn not in CRUMB: return ""
    return f'<nav class="crumbs gut" aria-label="Localização"><div class="max"><a href="index.html">Início</a> <span aria-hidden="true">›</span> <span aria-current="page">{CRUMB[fn]}</span></div></nav>\n'

def page(fn, title, desc, cur, body, script=""):
    out = head(title, desc) + nav(cur) + crumbs(fn) + f'<main id="conteudo">\n{body}\n</main>\n' + FOOT + (f"<script>\n{script}\n</script>\n" if script else "") + "</body>\n</html>\n"
    open(fn, "w").write(out)


# ---------------- Início
team_html = "".join(
    f'<a class="member" href="composicao.html#equipa"><img src="assets/team/{k}.jpg" alt="Avatar de {E(n)}" width="140" height="140" loading="lazy"><b>{E(n.split()[0])}</b><span>{E(n.split()[-1])}</span></a>'
    for k, n in TEAM)
home = f'''
<header class="band dark gut">
  <div class="max">
    <p class="eyebrow">CAMUL · Grupo 3 · ISEP</p>
    <h1 class="h1">Aprender a acolher.<br>Mostrar como foi feito.</h1>
    <p class="lead">Esta plataforma reúne o nosso MOOC para voluntários de centros de acolhimento e o portfólio dos trabalhos feitos na cadeira.</p>
    <div class="btns"><a class="btn primary" href="mooc.html">Começar o MOOC</a><a class="btn ghost" href="portfolio.html">Ver o portfólio</a></div>
    <div class="prog" style="margin-top:40px;max-width:420px" id="homeprog" hidden>
      <div class="row"><span>O seu progresso no MOOC</span><b id="homepct">0%</b></div>
      <div class="track"><i id="homebar"></i></div>
    </div>
  </div>
</header>
<section class="band gut" aria-labelledby="h-areas">
  <div class="max">
    <div class="sec-head"><p class="eyebrow">O que encontra aqui</p><h2 class="h2" id="h-areas">Três áreas, uma plataforma.</h2></div>
    <div class="cards">
      <a class="card" href="mooc.html"><span class="num">01 · MOOC</span><h3>Acolher no Terreno</h3><p>Cinco módulos curtos para o primeiro turno num centro de acolhimento, com quiz, feedback em cada resposta e registo do progresso.</p><span class="more">Ver os módulos</span></a>
      <a class="card" href="portfolio.html"><span class="num">02 · Portfólio</span><h3>Cor, composição e MOOC</h3><p>Os trabalhos do grupo nas três áreas da cadeira, com objetivo, autores e princípios aplicados em cada um.</p><span class="more">Explorar trabalhos</span></a>
      <a class="card" href="faq.html"><span class="num">03 · Ajuda</span><h3>Perguntas frequentes</h3><p>Como funciona a plataforma, o que precisa para fazer o curso e como encontrar cada trabalho do portfólio.</p><span class="more">Ler a FAQ</span></a>
    </div>
  </div>
</section>
<section class="band white gut" aria-labelledby="h-curso">
  <div class="max mod-grid">
    <div>
      <p class="eyebrow">Em destaque</p>
      <h2 class="h2" id="h-curso">Voluntários que sabem o que fazer, e o que não fazer.</h2>
      <p class="lead">Quem apoia um centro de acolhimento pela primeira vez tem de decidir depressa sobre saúde, proteção e encaminhamento. O curso treina essas decisões com cenários e personagens que se repetem nas cinco lições.</p>
      <div class="btns"><a class="btn primary" href="mooc.html">Ver o curso</a><a class="btn ghost" href="{MATTERPORT}">Abrir o tour 360°</a></div>
    </div>
    <img src="assets/portfolio/capa-curso.jpg" alt="Capa do curso Acolher no Terreno: uma família a chegar a um centro de acolhimento" width="1200" height="675" style="border-radius:24px">
  </div>
</section>
<section class="band gut" aria-labelledby="h-equipa">
  <div class="max">
    <div class="sec-head"><p class="eyebrow">Equipa</p><h2 class="h2" id="h-equipa">Quem fez a plataforma.</h2><p>Cada membro criou o seu avatar com o D-ID. Pode ouvi-los na página do guia de composição.</p></div>
    <div class="team">{team_html}</div>
  </div>
</section>'''
home_js = '''try{const s=JSON.parse(localStorage.getItem('camul-progress')||'{}');const done=Object.values(s).reduce((a,m)=>a+(m.units||[]).length+(m.quiz?1:0),0);const total=''' + str(sum(len(m["units"]) for m in MODULES)) + ''';if(done>0){const p=Math.round(done/total*100);document.getElementById('homeprog').hidden=false;document.getElementById('homepct').textContent=p+'%';document.getElementById('homebar').style.width=p+'%';}}catch(e){}'''
page("index.html", "Plataforma CAMUL · Grupo 3", "Plataforma do Grupo 3 de CAMUL (ISEP): o MOOC Acolher no Terreno e o portfólio de cor, composição visual e MOOC.", "index.html", home, home_js)

# ---------------- MOOC
modlinks = "".join(
    f'<a class="modlink" href="#{m["id"]}" data-mod="{m["id"]}"><span class="n">{m["n"]}</span><span><h3>{E(m["title"])}</h3><p>{E(m["summary"])}</p></span><span class="st" data-st="{m["id"]}">{m["mins"]} min · por começar</span></a>'
    for m in MODULES)
def vid_for(mid, lid):
    for f, t, l in VIDEOS.get(mid, []):
        if l == lid: return f
    return None
mods = ""
for m in MODULES:
    units = "".join(
        f'<li><span class="ty">{E(t)}</span>' +
        (f'<a href="#v-{vid_for(m["id"], lid)}">{E(name)}</a>' if lid and vid_for(m["id"], lid) else (f'<a href="{LECT}{lid}">{E(name)}</a>' if lid else f'<a href="#quiz-{m["id"]}">{E(name)}</a>')) +
        (f'<label><input type="checkbox" data-unit="{m["id"]}:{i}"> Vista</label>' if t != "Quiz" else f'<span class="pill" data-qbadge="{m["id"]}">por fazer</span>') +
        '</li>' for i, (t, name, lid) in enumerate(m["units"]))
    vids = "".join(f'<figure id="v-{f}"><video controls preload="none" playsinline poster="videos/mooc/{f}.jpg" width="1280" height="720" aria-label="{E(t)}"><source src="videos/mooc/{f}.mp4" type="video/mp4"></video><figcaption>{E(t)} · <a href="{LECT}{l}">ver no Udemy</a></figcaption></figure>' for f, t, l in VIDEOS.get(m["id"], []))
    vids_html = f'<div class="vid" aria-label="Vídeos do módulo">{vids}</div>' if vids else ""
    extra = f'<p class="related"><a href="{m["extra"][1]}">{E(m["extra"][0])}</a> (abre o Matterport)</p>' if m.get("extra") else ""
    rel = m["related"]
    qs = ""
    for qi, (q, opts, c, fb) in enumerate(m["quiz"]):
        o = "".join(f'<label class="opt"><input type="radio" name="{m["id"]}q{qi}" value="{oi}"><span>{E(t)}</span></label>' for oi, t in enumerate(opts))
        qs += f'<div class="q"><fieldset><legend>{qi+1}. {E(q)}</legend>{o}</fieldset><div class="fb" role="status" aria-live="polite" hidden></div></div>'
    mods += f'''
<section class="module gut" id="{m["id"]}" aria-labelledby="h-{m["id"]}">
  <div class="max mod-grid">
    <div>
      <p class="eyebrow">Módulo {m["n"]} de {len(MODULES)}</p>
      <h2 class="h2" id="h-{m["id"]}">{E(m["title"])}</h2>
      <div class="meta"><span class="pill">{m["mins"]} min de vídeo</span><span class="pill">{len(m["units"])-1} aulas</span><span class="pill">Quiz de {len(m["quiz"])} perguntas</span></div>
      <div class="obj"><b>Objetivo de aprendizagem</b>{E(m["objective"])}</div>
      <ol class="units">{units}</ol>
      {extra}
      <p class="related">Exemplo no portfólio: <a href="portfolio.html#{rel[0]}">{E(rel[1])}</a></p>
      <p class="pn">{(f'<a href="#{MODULES[m["n"]-2]["id"]}">‹ Módulo {m["n"]-1}</a>' if m["n"]>1 else '<a href="#h-mods">‹ Todos os módulos</a>')}{(f'<a href="#{MODULES[m["n"]]["id"]}">Módulo {m["n"]+1} ›</a>' if m["n"]<len(MODULES) else '<a href="#h-mods">Todos os módulos ›</a>')}</p>
      <div class="prog" style="margin-top:20px"><div class="row"><span>Progresso do módulo</span><b data-pct="{m["id"]}">0%</b></div><div class="track"><i data-bar="{m["id"]}"></i></div></div>
    </div>
    <div>
      {vids_html}
      <div class="quiz" id="quiz-{m["id"]}" data-quiz="{m["id"]}" style="margin-top:20px">
        <h3>Quiz: {E(m["title"].lower())}</h3>
        <p class="qcount">Escolha uma opção em cada pergunta. O feedback aparece logo.</p>
        {qs}
        <div class="score" role="status" aria-live="polite" hidden></div>
        <div class="actions"><button class="btn ghost" type="button" data-reset="{m["id"]}">Repetir o quiz</button></div>
      </div>
      <form class="discuss" name="comentarios-{m["id"]}" method="POST" data-netlify="true" netlify-honeypot="website" action="obrigado.html">
        <h4>Dúvidas e comentários sobre este módulo</h4>
        <p>As mensagens chegam à equipa. As dúvidas mais frequentes passam para a FAQ.</p>
        <input type="hidden" name="form-name" value="comentarios-{m["id"]}">
        <p class="hp"><label>Não preencher <input name="website" tabindex="-1" autocomplete="off"></label></p>
        <div class="field"><label for="nome-{m["id"]}">Nome (opcional)</label><input id="nome-{m["id"]}" name="nome" autocomplete="name"></div>
        <div class="field"><label for="msg-{m["id"]}">Mensagem</label><textarea id="msg-{m["id"]}" name="mensagem" required minlength="5"></textarea></div>
        <p style="font-size:14px;margin-top:12px">Ao enviar, aceita o tratamento descrito na <a href="privacidade.html">política de privacidade</a>. Não escreva dados de pessoas acolhidas.</p>
        <div class="btns" style="margin-top:12px"><button class="btn primary" type="submit">Enviar</button></div>
        <p class="formmsg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>'''
total_units = sum(len(m["units"]) for m in MODULES)
mooc = f'''
<header class="band dark gut">
  <div class="max">
    <p class="eyebrow">MOOC · Gratuito · Em português</p>
    <h1 class="h1">Acolher no Terreno</h1>
    <p class="lead">Toolkit para resposta imediata: cinco módulos curtos para voluntários sem formação, nas primeiras horas de um centro de acolhimento em situação de crise.</p>
    <div class="btns"><a class="btn primary" href="#m1">Começar pelo módulo 1</a><a class="btn ghost" href="{UDEMY}">Inscrever-me no Udemy</a></div>
    <div class="meta" style="margin-top:28px"><span class="pill">5 módulos independentes</span><span class="pill">33 min de vídeo</span><span class="pill">25 perguntas com feedback</span><span class="pill">12 vídeos</span><span class="pill">Tour 360°</span></div>
  </div>
</header>
<section class="band gut" aria-labelledby="h-mods">
  <div class="max">
    <div class="sec-head"><p class="eyebrow">Módulos</p><h2 class="h2" id="h-mods">Escolha por onde começar.</h2><p>Cada módulo tem um objetivo de aprendizagem, os vídeos das aulas e um quiz. Marque as aulas que já viu: o progresso fica guardado neste browser.</p></div>
    <div class="prog" style="margin-bottom:24px"><div class="row"><span>Progresso no curso</span><b id="coursepct">0%</b></div><div class="track"><i id="coursebar"></i></div></div>
    <div class="modlist">{modlinks}</div>
  </div>
</section>
{mods}
<section class="band white gut" aria-labelledby="h-reset">
  <div class="max narrow">
    <h2 class="h2" id="h-reset" style="font-size:28px">Recomeçar do zero</h2>
    <p class="lead" style="font-size:17px">Apaga o progresso e as respostas guardadas neste browser.</p>
    <div class="btns"><button class="btn ghost" type="button" id="resetall">Apagar o meu progresso</button></div>
  </div>
</section>'''
ANS = {m["id"]: [{"c": q[2], "f": q[3]} for q in m["quiz"]] for m in MODULES}
UNITS = {m["id"]: len(m["units"]) - 1 for m in MODULES}
mooc_js = "const ANS=" + json.dumps(ANS, ensure_ascii=False) + ";\nconst UNITS=" + json.dumps(UNITS) + ";\nconst TOTAL=" + str(total_units) + ";\n" + open(os.path.join(os.path.dirname(__file__), "mooc.js")).read()
page("mooc.html", "MOOC Acolher no Terreno · Plataforma CAMUL", "Cinco módulos curtos para voluntários de centros de acolhimento: objetivos, aulas, quizzes com feedback e registo do progresso.", "mooc.html", mooc, mooc_js)

# ---------------- Portfólio
TOP = {"cor": ("Teoria da cor", "t-cor"), "comp": ("Composição visual", "t-comp"), "mooc": ("MOOC", "t-mooc")}
cards = ""
for a in ARTEFACTS:
    cv = a["cover"]
    if cv[0] == "img":
        cover = f'<div class="cover"><img src="{cv[1]}" alt="" loading="lazy" width="640" height="360"></div>'
    elif cv[0] == "pal":
        cover = '<div class="cover" style="display:grid;grid-template-columns:repeat(6,1fr)"><i style="background:#000"></i><i style="background:#1d1d1f"></i><i style="background:#b8341f"></i><i style="background:#d0412e"></i><i style="background:#1f5fa8"></i><i style="background:#f5f5f7"></i></div>'
    else:
        cover = f'<div class="cover txt" style="background:{cv[1]};color:{cv[2]}" aria-hidden="true">{E(cv[3])}</div>'
    ext = a["href"].startswith("http")
    label = "Abrir" + (" (site externo)" if ext else "")
    search = " ".join([a["title"], a["authors"], a["objective"], a["principles"], a["type"], TOP[a["topic"]][0]]).lower()
    cards += f'''<article class="art" id="{a["id"]}" data-topic="{a["topic"]}" data-type="{E(a["type"])}" data-search="{E(search)}">
  {cover}
  <div class="body">
    <div class="tags"><span class="tag {TOP[a["topic"]][1]}">{TOP[a["topic"]][0]}</span><span class="tag">{E(a["type"])}</span></div>
    <h3>{E(a["title"])}</h3>
    <dl><dt>Autores</dt><dd>{E(a["authors"])}</dd><dt>Data</dt><dd>{E(a["date"])}</dd><dt>Objetivo</dt><dd>{E(a["objective"])}</dd><dt>Princípios</dt><dd>{E(a["principles"])}</dd></dl>
    <a class="open" href="{a["href"]}">{label}<span class="hp"> {E(a["title"])}</span></a>
  </div>
</article>'''
types = sorted(set(a["type"] for a in ARTEFACTS))
PAL = [("#000000", "Preto", "Fundo das secções escuras e navegação"), ("#1d1d1f", "Tinta", "Texto principal"),
       ("#b8341f", "Ferrugem", "Botões e ações principais (texto branco 5,6:1)"), ("#d0412e", "Vermelho", "Destaques, foco e progresso"),
       ("#1f5fa8", "Azul", "Ligações; complementar do vermelho"), ("#f5f5f7", "Cinza claro", "Fundo das áreas de leitura")]
pal = "".join(f'<div class="sw"><i style="background:{h}"></i><div><b>{n}</b>{h}<br><span style="color:#5f5f64">{d}</span></div></div>' for h, n, d in PAL)
portfolio = f'''
<header class="band dark gut">
  <div class="max">
    <p class="eyebrow">Portfólio · Grupo 3</p>
    <h1 class="h1">O que fizemos na cadeira.</h1>
    <p class="lead">Trabalhos de teoria da cor, composição visual e do MOOC, com o objetivo e os princípios aplicados em cada um.</p>
  </div>
</header>
<section class="band gut" aria-labelledby="h-trab">
  <div class="max">
    <h2 class="hp" id="h-trab">Trabalhos</h2>
    <div class="filters">
      <div class="chips" role="group" aria-label="Filtrar por área">
        <button class="chip" type="button" data-topic="all" aria-pressed="true">Todas as áreas</button>
        <button class="chip" type="button" data-topic="cor" aria-pressed="false">Teoria da cor</button>
        <button class="chip" type="button" data-topic="comp" aria-pressed="false">Composição visual</button>
        <button class="chip" type="button" data-topic="mooc" aria-pressed="false">MOOC</button>
      </div>
      <div class="chips" role="group" aria-label="Filtrar por tipo">
        <button class="chip" type="button" data-type="all" aria-pressed="true">Todos os tipos</button>
        {"".join(f'<button class="chip" type="button" data-type="{E(t)}" aria-pressed="false">{E(t)}</button>' for t in types)}
      </div>
      <label class="search"><span aria-hidden="true">⌕</span><span class="hp">Pesquisar trabalhos</span><input type="search" id="q" placeholder="Pesquisar por título, princípio ou autor"></label>
      <p class="count" id="count" role="status" aria-live="polite"></p>
    </div>
    <div class="grid" id="grid">{cards}</div>
    <p class="empty" id="empty" hidden>Nenhum trabalho corresponde a esta pesquisa.</p>
  </div>
</section>
<section class="band white gut" id="paleta" aria-labelledby="h-pal">
  <div class="max">
    <div class="sec-head"><p class="eyebrow">Teoria da cor</p><h2 class="h2" id="h-pal">Sistema de cor da plataforma</h2>
    <p>Esquema complementar: o vermelho-ferrugem das ações contra o azul das ligações, sobre neutros. Cada cor tem sempre a mesma função, e todos os pares de texto cumprem o contraste WCAG AA. As cores estão definidas em sRGB, para ecrã.</p></div>
    <div class="palette">{pal}</div>
  </div>
</section>'''
port_js = open(os.path.join(os.path.dirname(__file__), "portfolio.js")).read()
page("portfolio.html", "Portfólio · Plataforma CAMUL", "Portfólio do Grupo 3 de CAMUL: teoria da cor, composição visual e MOOC, com filtros e pesquisa.", "portfolio.html", portfolio, port_js)

# ---------------- FAQ
nfaq = sum(len(x[1]) for x in FAQ)
cats = ""
for cat, items in FAQ:
    det = "".join(f'<details data-faq><summary>{E(q)}</summary><div class="ans">{"".join(f"<p>{p}</p>" for p in a)}</div></details>' for q, a in items)
    cats += f'<section class="faq-cat" data-cat><h2>{E(cat)}</h2>{det}</section>'
faq = f'''
<header class="band dark gut">
  <div class="max">
    <p class="eyebrow">Ajuda</p>
    <h1 class="h1">Perguntas frequentes</h1>
    <p class="lead">{nfaq} respostas sobre a plataforma, o MOOC e o portfólio.</p>
  </div>
</header>
<section class="band gut">
  <div class="max narrow">
    <label class="search"><span aria-hidden="true">⌕</span><span class="hp">Pesquisar nas perguntas</span><input type="search" id="fq" placeholder="Pesquisar, por exemplo: progresso, certificado, 360"></label>
    <p class="count" id="fcount" role="status" aria-live="polite" style="margin-top:10px"></p>
    {cats}
    <p class="empty" id="fempty" hidden style="margin-top:24px">Não encontrámos nada. Deixe a sua pergunta no formulário de comentários de um <a href="mooc.html">módulo do MOOC</a>.</p>
  </div>
</section>'''
faq_js = '''const fq=document.getElementById('fq'),items=[...document.querySelectorAll('[data-faq]')],fc=document.getElementById('fcount');
function run(){const t=fq.value.trim().toLowerCase();let n=0;items.forEach(d=>{const ok=!t||d.textContent.toLowerCase().includes(t);d.hidden=!ok;if(ok)n++;if(t&&ok)d.open=true;});document.querySelectorAll('[data-cat]').forEach(s=>s.hidden=![...s.querySelectorAll('[data-faq]')].some(d=>!d.hidden));document.getElementById('fempty').hidden=n>0;fc.textContent=t?n+' resultado'+(n===1?'':'s'):'';}
fq.addEventListener('input',run);'''
page("faq.html", "FAQ · Plataforma CAMUL", "Perguntas frequentes sobre a plataforma CAMUL, o MOOC Acolher no Terreno e o portfólio.", "faq.html", faq, faq_js)

# ---------------- Privacidade
priv = '''
<header class="band dark gut"><div class="max"><p class="eyebrow">Informação</p><h1 class="h1">Privacidade</h1><p class="lead">O que esta plataforma guarda, onde e porquê.</p></div></header>
<section class="band gut"><div class="max narrow prose">
<h2>Sem contas e sem rastreio</h2>
<p>A plataforma não tem contas de utilizador, não usa cookies de publicidade nem ferramentas de análise de visitas.</p>
<h2>O seu progresso no MOOC</h2>
<p>As aulas que marca como vistas e as respostas aos quizzes ficam guardadas apenas no seu browser (localStorage). Não são enviadas para nenhum servidor. Pode apagá-las a qualquer momento no fim da <a href="mooc.html">página do MOOC</a> ou limpando os dados do browser.</p>
<h2>Formulários de comentários</h2>
<p>Se enviar uma dúvida ou comentário, recebemos o nome (opcional) e a mensagem que escrever. Os dados são tratados pelo serviço Netlify Forms, que aloja a plataforma, e usados só para responder e melhorar o curso. Não escreva dados pessoais sensíveis nem informação sobre pessoas acolhidas.</p>
<p>Ao enviar o formulário, aceita este tratamento. Pode pedir que a sua mensagem seja apagada através de um novo comentário.</p>
<h2>Conteúdos externos</h2>
<p>As aulas em vídeo estão no Udemy, o tour 360° no Matterport e a apresentação sobre a cor no Prezi. Ao abrir estas ligações, aplicam-se as políticas de privacidade desses serviços. As fontes são carregadas a partir do Google Fonts.</p>
<h2>Ligação segura</h2>
<p>Todas as páginas são servidas por HTTPS.</p>
</div></section>'''
page("privacidade.html", "Privacidade · Plataforma CAMUL", "Política de privacidade da plataforma CAMUL do Grupo 3.", "", priv)

# ---------------- Obrigado e 404
ok = '''<header class="band dark gut"><div class="max"><p class="eyebrow">Mensagem enviada</p><h1 class="h1">Obrigado.</h1><p class="lead">Recebemos a sua mensagem. As dúvidas mais frequentes passam para a FAQ.</p><div class="btns"><a class="btn primary" href="mooc.html">Voltar ao MOOC</a><a class="btn ghost" href="faq.html">Ver a FAQ</a></div></div></header>'''
page("obrigado.html", "Mensagem enviada · Plataforma CAMUL", "Confirmação de envio do formulário.", "", ok)
nf = '''<header class="band dark gut"><div class="max"><p class="eyebrow">Erro 404</p><h1 class="h1">Esta página não existe.</h1><p class="lead">A ligação pode estar errada ou a página pode ter mudado de sítio.</p><div class="btns"><a class="btn primary" href="index.html">Ir para o início</a><a class="btn ghost" href="faq.html">Procurar na FAQ</a></div></div></header>'''
page("404.html", "Página não encontrada · Plataforma CAMUL", "Página não encontrada.", "", nf)
print("ok", nfaq, "faq", len(ARTEFACTS), "artefactos")
