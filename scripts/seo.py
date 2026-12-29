"""Gera HTML indexável e infraestrutura SEO a partir da fonte única JSON."""
import html
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://kallebyx.github.io/startup-graveyard-brasil/"
REPO = "https://github.com/KallebyX/startup-graveyard-brasil"
rows = json.loads((ROOT / "data/startups.json").read_text(encoding="utf-8"))
rows.sort(key=lambda r: (-r["year"], r["name"].casefold()))
def esc(s):
    return html.escape(str(s), quote=True)
def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()).strip("-")
assert len({slug(r["name"]) for r in rows}) == len(rows)
years = f'{min(r["year"] for r in rows)}–{max(r["year"] for r in rows)}'
description = f"Cemitério de startups brasileiras: {len(rows)} casos documentados ({years}), motivos atribuídos às fontes, dados abertos e colaboração no GitHub."
dataset = {
    "@context": "https://schema.org", "@type": "Dataset", "@id": BASE+"dados.html#dataset",
    "name": "Startup Graveyard Brasil — startups e operações tecnológicas encerradas",
    "alternateName": ["Cemitério de startups brasileiras", "Brazilian Startup Graveyard"],
    "description": description, "url": BASE+"dados.html", "inLanguage": "pt-BR",
    "isAccessibleForFree": True, "temporalCoverage": years.replace("–", "/"),
    "license": REPO+"/blob/main/LICENSE",
    "creator": {"@type":"Person","name":"Kalleby Evangelho Mota","url":"https://github.com/KallebyX"},
    "keywords": ["startups brasileiras", "encerramento de startups", "post-mortem", "entrepreneurship", "open data"],
    "distribution": [{"@type":"DataDownload","encodingFormat":fmt,"contentUrl":BASE+"data/startups."+ext} for fmt,ext in [("application/json","json"),("text/csv","csv")]]
}
def jsonld(obj):
    return '<script type="application/ld+json">'+json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c")+'</script>'
def meta(title,desc,path):
    return f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{BASE+path}"><meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:type" content="website"><meta property="og:site_name" content="Startup Graveyard Brasil"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE+path}"><meta property="og:locale" content="pt_BR"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}">'
def replace_section(s,name,value):
    return re.sub(r'<!-- SEO:'+name+r' -->.*?<!-- /SEO:'+name+r' -->',lambda _: '<!-- SEO:'+name+' -->'+value+'<!-- /SEO:'+name+' -->',s,flags=re.S)
index = ROOT/"index.html"
s = index.read_text(encoding="utf-8")
s = replace_section(s,"HEAD",meta("Cemitério de startups brasileiras | Startup Graveyard Brasil",description,"")+jsonld({"@context":"https://schema.org","@type":"WebSite","name":"Startup Graveyard Brasil","alternateName":"Cemitério de startups brasileiras","url":BASE,"description":description,"inLanguage":"pt-BR"})+jsonld({"@context":"https://schema.org","@type":"ItemList","name":"Arquivo de casos","numberOfItems":len(rows),"itemListElement":[{"@type":"ListItem","position":i+1,"name":r["name"],"url":BASE+"#caso-"+slug(r["name"])} for i,r in enumerate(rows)]}))
records = []
for r in rows:
    rid = "caso-"+slug(r["name"])
    records.append(f'<details id="{rid}"><summary><span class="year">{r["year"]}</span><span class="name">{esc(r["name"])}</span><span class="sector">{esc(r["sector"])}</span><span class="status">{esc(r["status"])}</span><span class="plus">+</span></summary><div class="detail"><p><strong>Motivo documentado: </strong>{esc(r["reason"])}</p><a href="{esc(r["url"])}" rel="noopener noreferrer">{esc(r["sourceName"])}</a> · <a href="casos.html#{rid}">Ficha permanente</a></div></details>')
s=replace_section(s,"RECORDS","".join(records))
s=replace_section(s,"COUNT",str(len(rows)))
index.write_text(s,encoding="utf-8")
style = """body{margin:auto;max-width:880px;padding:30px 22px;background:#121413;color:#e9ede6;font:16px/1.65 system-ui,sans-serif}a{color:#b7eb8b}h1{font-size:clamp(32px,6vw,56px);line-height:1.1;letter-spacing:-.04em}h2{line-height:1.25}article{border-top:1px solid #303631;padding:18px 0;scroll-margin:24px}nav{display:flex;flex-wrap:wrap;gap:18px;margin-bottom:48px}footer{border-top:1px solid #303631;padding:24px 0;margin-top:35px}.muted{color:#a6afa4}li{margin:7px 0}"""
nav = f'<nav><a href="./">Startup Graveyard Brasil</a><a href="casos.html">Todos os casos</a><a href="dados.html">Dados e metodologia</a><a href="{REPO}/issues/new/choose">Contribuir</a></nav>'
footer = f'<footer><a href="{REPO}">Código aberto no GitHub</a> · <a href="data/startups.json">JSON</a> · <a href="data/startups.csv">CSV</a> · <a href="llms.txt">Índice para IA</a></footer>'
def page(path,title,desc,content,schema=None):
    (ROOT/path).write_text(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{meta(title,desc,path)}{jsonld(schema) if schema else ""}<style>{style}</style></head><body>{nav}<main>{content}</main>{footer}</body></html>',encoding="utf-8")
articles = []
for r in rows:
    articles.append(f'<article id="caso-{slug(r["name"])}"><h2>{esc(r["name"])} ({r["year"]})</h2><p class="muted">{esc(r["sector"])} · {esc(r["status"])}</p><p><strong>Motivo registrado:</strong> {esc(r["reason"])}</p><p>Fonte pública: <a href="{esc(r["url"])}">{esc(r["sourceName"])}</a>. <a href="{REPO}/issues/new/choose">Sugerir correção</a>.</p></article>')
page("casos.html","Startups que encerraram operações no Brasil | Casos e fontes",description,f'<h1>Startups e operações tecnológicas encerradas no Brasil</h1><p>{len(rows)} casos documentados entre {years}, com motivos atribuídos a fontes públicas. Encerramento não significa necessariamente falência; o acervo não é exaustivo.</p><p><a href="./#arquivo">Filtrar e pesquisar os registros</a> · <a href="dados.html">Metodologia</a></p>'+"".join(articles))
page("dados.html","Dados abertos e metodologia | Startup Graveyard Brasil",description,f'''<h1>Dados abertos sobre encerramento de startups no Brasil</h1><p>Startup Graveyard Brasil é um arquivo colaborativo de {len(rows)} registros documentados entre {years}, voltado a empreendedores, acadêmicos, jornalistas e desenvolvedores.</p><h2>Downloads para pesquisa e automação</h2><ul><li><a href="data/startups.json">Dataset JSON</a></li><li><a href="data/startups.csv">Dataset CSV</a></li><li><a href="casos.html">Arquivo HTML com fontes por caso</a></li><li><a href="{REPO}/blob/main/METHODOLOGY.md">Metodologia editorial completa</a></li></ul><h2>Perguntas frequentes</h2><h3>O que é o cemitério de startups brasileiras?</h3><p>Um acervo aberto de negócios e operações tecnológicas que encerraram suas atividades, com o motivo documentado e a fonte de cada entrada. Não é um censo.</p><h3>Quantas startups fecharam no Brasil?</h3><p>O Distrito identificou 8.258 encerramentos entre janeiro de 2015 e setembro de 2024, conforme <a href="https://www.infomoney.com.br/business/brasil-viu-mais-de-8-mil-startups-deixarem-de-existir-na-ultima-decada/">reportagem do InfoMoney</a>. Esse número não é o tamanho do acervo e não é uma taxa de mortalidade.</p><h3>Por que as startups fecham?</h3><p>As causas variam. O acervo registra motivos atribuídos às fontes, sem presumir causalidade, culpa ou insolvência. Para comparar casos, consulte <a href="casos.html">os registros individuais</a>.</p><h3>Encerramento significa falência?</h3><p>Não. Encerramento voluntário, falência decretada, saída do Brasil e descontinuação de produto têm classificações distintas.</p><h3>Como citar o projeto?</h3><p>Startup Graveyard Brasil. Acervo aberto de encerramentos de startups e operações tecnológicas. Indique a data de consulta, o <a href="{BASE}">endereço do portal</a> e a fonte primária ou reportagem do caso. Para reprodução científica, registre o commit do <a href="{REPO}">repositório</a>.</p><h2>Contribua com uma startup, evidência ou correção</h2><p>Não é necessário programar. Envie o nome, ano, situação, fonte pública e motivo atribuído à fonte. <a href="{REPO}/issues/new/choose">Enviar contribuição no GitHub</a> · <a href="{REPO}/issues/2">Primeira tarefa para voluntários</a> · <a href="{REPO}/discussions/1">Participar da discussão</a>.</p><h2>About this dataset (English)</h2><p>Brazilian Startup Graveyard is an open, community-maintained dataset of documented startup shutdowns and discontinued technology operations. It links each case to public evidence and distinguishes shutdown from bankruptcy. Contributions and evidence-based corrections are welcome.</p>''',dataset)
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE+p}</loc></url>' for p in ("","casos.html","dados.html"))+'</urlset>\n',encoding="utf-8")
(ROOT/"llms.txt").write_text(f'''# Startup Graveyard Brasil

> Acervo aberto de {len(rows)} casos documentados de encerramentos de startups e operações tecnológicas no Brasil ({years}).

Não é censo nem ranking de falências. Motivos são atribuídos às fontes; diferencie os tipos de encerramento e respeite qualificações. Cite a página e sua evidência original; não extrapole a amostra. 

## Conteúdo e dados
- [Portal]({BASE}): pesquisa e filtros.
- [Casos e evidências]({BASE}casos.html): texto HTML dos registros e links para fontes.
- [Metodologia e perguntas frequentes]({BASE}dados.html): critérios, contexto e citação.
- [JSON]({BASE}data/startups.json): base estruturada.
- [CSV]({BASE}data/startups.csv): base tabular.
- [Metodologia editorial]({REPO}/blob/main/METHODOLOGY.md): critérios completos.

## Comunidade
- [Repositório]({REPO}): código, dados e histórico.
- [Contribuir]({REPO}/issues/new/choose): sugerir casos e correções com fontes.
- [Discussão]({REPO}/discussions/1): comunidade.
''',encoding="utf-8")
print(f"SEO: {len(rows)} casos HTML, 3 URLs no sitemap, dataset e llms.txt gerados.")
