"""
Gera todas as imagens SVG do README do perfil, na identidade visual "lucas.data".

Uso:   python assets/src/gerar_svgs.py
Saída: assets/*.svg  (peças com versão -dark e -light, e peças de marca fixas)

Para mudar textos, números ou projetos, edite as constantes abaixo e rode de novo.
As animações são CSS dentro do próprio SVG: funcionam no GitHub sem serviço externo.
Todas usam "backwards", então se o navegador não animar, nada fica invisível.
"""
import base64
import io
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "assets"

# ------------------------------------------------------------------ identidade visual
NAVY = "#0B1B2B"
NAVY2 = "#102A40"
NAVY_BORDA = "#1F3A50"
TEAL = "#2DD4BF"
OFF = "#F5F9FC"
SLATE = "#8FA3B5"

TEMAS = {
    "dark": dict(ink="#E6EEF5", muted="#8FA3B5", accent="#2DD4BF", card="#0E1E2E", card2="#12283C",
                 border="#1F3A50", chip="#12283C", chipt="#C9D6E2", on_accent=NAVY),
    "light": dict(ink="#0B1B2B", muted="#52667A", accent="#0F766E", card="#F6F9FB", card2="#EAF1F5",
                  border="#D5DEE6", chip="#EAF1F5", chipt="#23384B", on_accent="#FFFFFF"),
}

SANS = "font-family:Inter,'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"
MONO = "font-family:'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',monospace"

CSS_BASE = """
  .fu { animation: fu .8s cubic-bezier(.2,.7,.2,1) backwards; }
  @keyframes fu { from { opacity: 0; transform: translateY(10px); } }
  .fd { animation: fd .9s ease-out backwards; }
  @keyframes fd { from { opacity: 0; } }
  .bar { transform-box: fill-box; transform-origin: 50% 100%; animation: grow 1s cubic-bezier(.2,.7,.2,1) backwards; }
  @keyframes grow { from { transform: scaleY(0); } }
  .pop { transform-box: fill-box; transform-origin: 50% 50%; animation: pop .45s cubic-bezier(.3,1.6,.5,1) backwards; }
  @keyframes pop { from { transform: scale(0); } }
  .pulse { animation: pulse 2.2s ease-in-out infinite; }
  @keyframes pulse { 50% { opacity: .3; } }
"""


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, label, corpo, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}">\n<style>{CSS_BASE}{css}</style>\n{corpo}\n</svg>\n')


def larg(texto, tam, peso=1.0):
    """Largura aproximada do texto (com folga), para dimensionar chips e botões."""
    return len(texto) * tam * 0.56 * peso


def chip(x, y, texto, t, tam=12):
    w = larg(texto, tam) + 22
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="13" fill="{t["chip"]}" stroke="{t["border"]}"/>'
            f'<text x="{x + w / 2:.0f}" y="{y + 17.5}" text-anchor="middle" style="{SANS};font-size:{tam}px;font-weight:600" '
            f'fill="{t["chipt"]}">{esc(texto)}</text>'), w


def check(cx, cy, r, cor, traco, classe="", atraso=0.0):
    return (f'<g class="{classe}" style="animation-delay:{atraso:.2f}s"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{cor}"/>'
            f'<path d="M{cx - r * .45:.1f} {cy + r * .02:.1f} l{r * .32:.1f} {r * .34:.1f} l{r * .62:.1f} {-r * .68:.1f}" '
            f'stroke="{traco}" stroke-width="{max(1.6, r * .26):.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def logo(x, y, s=36):
    """Marca: quadrado teal com três barras crescentes e um ponto de 'dado conferido'."""
    bw = s * .16
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .26:.1f}" fill="{TEAL}"/>'
            f'<rect x="{x + s * .2:.1f}" y="{y + s * .55:.1f}" width="{bw:.1f}" height="{s * .25:.1f}" rx="{bw / 2:.1f}" fill="{NAVY}"/>'
            f'<rect x="{x + s * .42:.1f}" y="{y + s * .4:.1f}" width="{bw:.1f}" height="{s * .4:.1f}" rx="{bw / 2:.1f}" fill="{NAVY}"/>'
            f'<rect x="{x + s * .64:.1f}" y="{y + s * .3:.1f}" width="{bw:.1f}" height="{s * .5:.1f}" rx="{bw / 2:.1f}" fill="{NAVY}"/>'
            f'<circle cx="{x + s * .72:.1f}" cy="{y + s * .19:.1f}" r="{s * .07:.1f}" fill="{NAVY}"/>')


def wordmark(x, y, tam=21, cor=OFF):
    return (f'<text x="{x}" y="{y}" style="{SANS};font-size:{tam}px;font-weight:700;letter-spacing:-.3px" fill="{cor}">'
            f'lucas<tspan fill="{TEAL}">.data</tspan></text>')


# ================================================================== 1. HERO (fixo, marca)
def hero():
    W, H = 900, 400
    c = []
    c.append(f'''<defs>
  <pattern id="pontos" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#FFFFFF" opacity=".07"/></pattern>
  <radialGradient id="brilho" cx="78%" cy="55%" r="55%"><stop offset="0" stop-color="{TEAL}" stop-opacity=".22"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
  <clipPath id="canto"><rect width="{W}" height="{H}" rx="22"/></clipPath>
</defs>
<g clip-path="url(#canto)">
  <rect width="{W}" height="{H}" fill="{NAVY}"/>
  <rect width="{W}" height="{H}" fill="url(#pontos)"/>
  <rect width="{W}" height="{H}" fill="url(#brilho)"/>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{NAVY_BORDA}"/>''')
    # barra superior
    c.append(f'<g class="fd">{logo(40, 34)}{wordmark(86, 59)}</g>')
    c.append(f'''<g class="fd" style="animation-delay:.2s">
  <rect x="676" y="36" width="186" height="32" rx="16" fill="{NAVY2}" stroke="{NAVY_BORDA}"/>
  <circle cx="696" cy="52" r="5" fill="{TEAL}" class="pulse"/>
  <text x="710" y="57" style="{SANS};font-size:13px;font-weight:600" fill="#C9D6E2">Aberto a oportunidades</text>
</g>''')
    # texto principal
    c.append(f'''<g class="fu" style="animation-delay:.15s">
  <text x="40" y="136" style="{MONO};font-size:12.5px;font-weight:700;letter-spacing:2.2px" fill="{TEAL}">ANALISTA DE DADOS · QUALIDADE DE DADOS</text>
</g>
<g class="fu" style="animation-delay:.3s">
  <text x="38" y="190" style="{SANS};font-size:43px;font-weight:700;letter-spacing:-1.2px" fill="{OFF}">Dados <tspan fill="{TEAL}">confiáveis</tspan> antes</text>
  <text x="38" y="241" style="{SANS};font-size:43px;font-weight:700;letter-spacing:-1.2px" fill="{OFF}">de dashboards bonitos.</text>
</g>
<g class="fu" style="animation-delay:.45s">
  <text x="40" y="285" style="{SANS};font-size:15.5px" fill="{SLATE}">Sou <tspan fill="{OFF}" font-weight="700">Lucas Rodrigues</tspan>. Transformo planilhas e bancos</text>
  <text x="40" y="308" style="{SANS};font-size:15.5px" fill="{SLATE}">bagunçados em análises em que dá para confiar.</text>
</g>''')
    x = 40
    pecas = []
    for i, nome in enumerate(["SQL", "Power BI", "DAX", "Python", "PostgreSQL"]):
        w = larg(nome, 12.5) + 24
        pecas.append(f'<rect x="{x:.0f}" y="338" width="{w:.0f}" height="28" rx="8" fill="{NAVY2}" stroke="{NAVY_BORDA}"/>'
                     f'<text x="{x + w / 2:.0f}" y="357" text-anchor="middle" style="{MONO};font-size:12.5px;font-weight:600" fill="#C9D6E2">{nome}</text>')
        x += w + 8
    c.append(f'<g class="fu" style="animation-delay:.6s">{"".join(pecas)}</g>')

    # ilustração: cartão de checagem de qualidade
    cx, cy, cw, ch = 560, 96, 300, 256
    linhas = [("Sem duplicatas", "0"), ("Datas válidas", "100%"), ("Origem rastreada", "38/38"), ("Totais conferidos", "ok")]
    corpo = [f'''<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="16" fill="{NAVY2}" stroke="{NAVY_BORDA}"/>
  <circle cx="{cx + 20}" cy="{cy + 22}" r="4" fill="#33506A"/><circle cx="{cx + 33}" cy="{cy + 22}" r="4" fill="#33506A"/><circle cx="{cx + 46}" cy="{cy + 22}" r="4" fill="#33506A"/>
  <text x="{cx + cw - 18}" y="{cy + 26}" text-anchor="end" style="{MONO};font-size:11.5px" fill="{SLATE}">checagem_de_qualidade</text>
  <line x1="{cx}" y1="{cy + 42}" x2="{cx + cw}" y2="{cy + 42}" stroke="{NAVY_BORDA}"/>''']
    for i, (rot, val) in enumerate(linhas):
        y = cy + 70 + i * 30
        corpo.append(check(cx + 28, y - 4, 8.5, TEAL, NAVY, "pop", .9 + i * .25))
        corpo.append(f'<g class="fd" style="animation-delay:{.9 + i * .25:.2f}s">'
                     f'<text x="{cx + 46}" y="{y + 1}" style="{SANS};font-size:13.5px;font-weight:600" fill="{OFF}">{rot}</text>'
                     f'<text x="{cx + cw - 20}" y="{y + 1}" text-anchor="end" style="{MONO};font-size:12.5px;font-weight:700" fill="{TEAL}">{val}</text></g>')
    corpo.append(f'<line x1="{cx + 20}" y1="{cy + 182}" x2="{cx + cw - 20}" y2="{cy + 182}" stroke="{NAVY_BORDA}" stroke-dasharray="3 4"/>')
    alturas = [22, 34, 28, 44, 38, 52, 47, 62]
    bw, gap = 22, 10
    bx0 = cx + (cw - (len(alturas) * bw + (len(alturas) - 1) * gap)) / 2
    base = cy + ch - 16
    for i, a in enumerate(alturas):
        cor = TEAL if i == len(alturas) - 1 else "#2A4A66"
        corpo.append(f'<rect class="bar" style="animation-delay:{1.9 + i * .08:.2f}s" x="{bx0 + i * (bw + gap):.1f}" y="{base - a}" '
                     f'width="{bw}" height="{a}" rx="4" fill="{cor}"/>')
    c.append(f'<g class="fd" style="animation-delay:.5s">{"".join(corpo)}</g>')
    # selo flutuante
    c.append(f'''<g class="pop" style="animation-delay:3s">
  <rect x="{cx - 30}" y="{cy + ch - 17}" width="190" height="34" rx="17" fill="{TEAL}" stroke="{NAVY}" stroke-width="3"/>
  <text x="{cx + 65}" y="{cy + ch + 5}" text-anchor="middle" style="{SANS};font-size:13px;font-weight:700" fill="{NAVY}">pronto para o dashboard</text>
</g>''')
    return svg(W, H, "lucas.data: Lucas Rodrigues, analista de dados. Dados confiáveis antes de dashboards bonitos.", "\n".join(c))


# ================================================================== 2. BOTÕES
BOTOES = [
    ("curriculo", "Ver currículo", True),
    ("linkedin", "LinkedIn", False),
    ("email", "E-mail", False),
]


def botao(texto, primario, t):
    tam = 15
    w = larg(texto, tam, 1.04) + (74 if primario else 60)
    H = 48
    if primario:
        fundo, borda, cor = t["accent"], t["accent"], t["on_accent"]
    else:
        fundo, borda, cor = "none", t["border"], t["ink"]
    seta = "→" if primario else "↗"
    corpo = (f'<rect x="1" y="1" width="{w - 2:.0f}" height="{H - 2}" rx="12" fill="{fundo}" stroke="{borda}" stroke-width="1.5"/>'
             f'<text x="24" y="30" style="{SANS};font-size:{tam}px;font-weight:700" fill="{cor}">{esc(texto)}'
             f'<tspan dx="10" fill="{cor if primario else t["accent"]}">{seta}</tspan></text>')
    return svg(round(w), H, texto, corpo)


# ================================================================== 3. CABEÇALHOS DE SEÇÃO
SECOES = [
    ("projetos", "01", "PROJETOS", "Análises que você pode abrir e conferir"),
    ("metodo", "02", "MÉTODO", "Como um dado chega até a decisão"),
    ("sobre", "03", "SOBRE", "Quem está por trás dos números"),
    ("stack", "04", "STACK", "Ferramentas do dia a dia"),
]


def cabecalho(num, rotulo, titulo, t):
    W, H = 900, 92
    corpo = f'''<g class="fu">
  <text x="0" y="22" style="{MONO};font-size:12.5px;font-weight:700;letter-spacing:2.2px" fill="{t['accent']}">{num} — {esc(rotulo)}</text>
  <text x="0" y="62" style="{SANS};font-size:29px;font-weight:700;letter-spacing:-.6px" fill="{t['ink']}">{esc(titulo)}</text>
</g>
<line x1="0" y1="86" x2="{W}" y2="86" stroke="{t['border']}"/>
<rect x="0" y="84.5" width="56" height="3" rx="1.5" fill="{t['accent']}"/>'''
    return svg(W, H, f"{num} {rotulo}: {titulo}", corpo)


# ================================================================== 4. FAIXA DE NÚMEROS
NUMEROS = [
    ("3 anos", "em ambiente corporativo"),
    ("2", "dashboards publicados"),
    ("38", "planilhas diagnosticadas"),
    ("5", "certificações"),
]


def numeros(t):
    W, H = 900, 108
    cw = W / len(NUMEROS)
    corpo = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="{t["card"]}" stroke="{t["border"]}"/>']
    for i, (n, rot) in enumerate(NUMEROS):
        x = i * cw
        if i:
            corpo.append(f'<line x1="{x}" y1="26" x2="{x}" y2="{H - 26}" stroke="{t["border"]}"/>')
        corpo.append(f'<g class="fu" style="animation-delay:{.1 + i * .12:.2f}s">'
                     f'<text x="{x + cw / 2}" y="54" text-anchor="middle" style="{SANS};font-size:32px;font-weight:700;letter-spacing:-.8px" fill="{t["ink"]}">{esc(n)}</text>'
                     f'<text x="{x + cw / 2}" y="80" text-anchor="middle" style="{SANS};font-size:13.5px" fill="{t["muted"]}">{esc(rot)}</text></g>')
    return svg(W, H, "Números: " + ", ".join(f"{n} {r}" for n, r in NUMEROS), "\n".join(corpo))


# ================================================================== 5. CARDS DE PROJETO
def quebrar(texto, maximo):
    linhas, atual = [], ""
    for p in texto.split():
        if len(atual) + len(p) + 1 > maximo and atual:
            linhas.append(atual)
            atual = p
        else:
            atual = f"{atual} {p}".strip()
    linhas.append(atual)
    return linhas


def imagem_b64(nome, largura):
    im = Image.open(RAIZ / "image" / nome).convert("RGB")
    alt = round(im.height * largura / im.width)
    im = im.resize((largura * 2, alt * 2), Image.LANCZOS)  # 2x para telas de alta densidade
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=78, optimize=True, progressive=True)
    return base64.b64encode(buf.getvalue()).decode(), alt


PROJETOS = [
    dict(arquivo="contoso", imagem="db.png", url="app.powerbi.com  ·  contoso-vendas",
         rotulo="PROJETO 01 · BI DE VENDAS", titulo="Vendas e Lucros", sub="ContosoRetailDW",
         texto="Por que uma varejista global perdeu desempenho entre 2007 e 2009? Diagnóstico por região, canal e categoria.",
         destaque="Hipóteses validadas pelo contexto da crise de 2008",
         chips=["SQL Server", "Power BI", "DAX"]),
    dict(arquivo="producao", imagem="producao.jpg", url="app.powerbi.com  ·  producao-metas",
         rotulo="PROJETO 02 · BI OPERACIONAL", titulo="Produção e Metas", sub="Acompanhamento mensal e anual",
         texto="A produção está batendo a meta no mês e no ano? Fato de produção com dimensões de turno, produto e máquina.",
         destaque="Medidas MTD, YTD e % de atingimento da meta",
         chips=["Power BI", "DAX", "Power Query"], invertido=True),
    dict(arquivo="financeiro", imagem=None, url="pipeline  ·  sistema-financeiro",
         rotulo="PROJETO 03 · EM ANDAMENTO", titulo="Sistema Financeiro", sub="De 38 planilhas a um banco de dados",
         texto="Migração de planilhas feitas à mão, em três formatos diferentes, para PostgreSQL com a origem de cada linha registrada.",
         destaque="Totais conferidos mês a mês contra os originais",
         chips=["PostgreSQL", "Modelagem", "Qualidade de dados"]),
]

PIPELINE = [("38 planilhas", "3 formatos"), ("Staging", "origem registrada"), ("Regras de qualidade", "duplicatas, datas"),
            ("Modelo dimensional", "fatos e dimensões"), ("Conferência", "totais batem")]


def janela(x, y, w, h, url, t):
    """Moldura de navegador em volta da imagem do projeto."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{t["card2"]}" stroke="{t["border"]}"/>'
            f'<circle cx="{x + 16}" cy="{y + 15}" r="4" fill="{t["border"]}"/><circle cx="{x + 29}" cy="{y + 15}" r="4" fill="{t["border"]}"/>'
            f'<circle cx="{x + 42}" cy="{y + 15}" r="4" fill="{t["border"]}"/>'
            f'<rect x="{x + 60}" y="{y + 6}" width="{w - 76}" height="18" rx="9" fill="{t["card"]}"/>'
            f'<text x="{x + 72}" y="{y + 19}" style="{MONO};font-size:10.5px" fill="{t["muted"]}">{esc(url)}</text>')


def card_projeto(p, t, img_cache):
    W, H = 900, 330
    pad = 22
    jw = 486
    inv = p.get("invertido", False)
    jx = W - pad - jw if inv else pad
    tx = pad + 18 if inv else pad + jw + 32
    jy, jh = pad, H - pad * 2
    corpo = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="{t["card"]}" stroke="{t["border"]}"/>']
    corpo.append(f'<g class="fd">{janela(jx, jy, jw, jh, p["url"], t)}')
    if p["imagem"]:
        b64, alt = img_cache[p["imagem"]]
        iw = jw - 16
        ih = jh - 38
        corpo.append(f'<defs><clipPath id="img"><rect x="{jx + 8}" y="{jy + 30}" width="{iw}" height="{ih}" rx="7"/></clipPath></defs>'
                     f'<image href="data:image/jpeg;base64,{b64}" x="{jx + 8}" y="{jy + 30}" width="{iw}" height="{ih}" '
                     f'preserveAspectRatio="xMidYMin slice" clip-path="url(#img)"/>')
    else:
        bw, bh, gap = 300, 38, 9
        bx = jx + (jw - bw) / 2
        for i, (tit, sub) in enumerate(PIPELINE):
            y = jy + 40 + i * (bh + gap)
            ult = i == len(PIPELINE) - 1
            fill = t["accent"] if ult else t["card"]
            corpo.append(f'<g class="fu" style="animation-delay:{.3 + i * .2:.2f}s">'
                         f'<rect x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="9" fill="{fill}" stroke="{t["accent"] if ult else t["border"]}"/>'
                         f'<text x="{bx + 14}" y="{y + 24}" style="{SANS};font-size:13.5px;font-weight:700" fill="{t["on_accent"] if ult else t["ink"]}">{tit}</text>'
                         f'<text x="{bx + bw - 14}" y="{y + 24}" text-anchor="end" style="{SANS};font-size:12px" fill="{t["on_accent"] if ult else t["muted"]}">{sub}</text></g>')
            if not ult:
                corpo.append(f'<line x1="{bx + bw / 2}" y1="{y + bh}" x2="{bx + bw / 2}" y2="{y + bh + gap}" stroke="{t["accent"]}" stroke-width="2"/>')
        topo, fim = jy + 59, jy + 40 + 4 * (bh + gap) + 19
        corpo.append(f'<line x1="{bx - 18}" y1="{topo}" x2="{bx - 18}" y2="{fim}" stroke="{t["border"]}" stroke-width="2"/>'
                     f'<circle r="4.5" cx="{bx - 18}" cy="{topo}" fill="{t["accent"]}"><animate attributeName="cy" '
                     f'values="{topo};{fim}" dur="3.2s" repeatCount="indefinite"/></circle>')
    corpo.append('</g>')
    # texto
    y = 62
    txt = [f'<text x="{tx}" y="{y}" style="{MONO};font-size:11.5px;font-weight:700;letter-spacing:1.6px" fill="{t["accent"]}">{esc(p["rotulo"])}</text>',
           f'<text x="{tx}" y="{y + 38}" style="{SANS};font-size:27px;font-weight:700;letter-spacing:-.6px" fill="{t["ink"]}">{esc(p["titulo"])}</text>',
           f'<text x="{tx}" y="{y + 61}" style="{SANS};font-size:13.5px;font-weight:600" fill="{t["muted"]}">{esc(p["sub"])}</text>']
    ly = y + 94
    for linha in quebrar(p["texto"], 44):
        txt.append(f'<text x="{tx}" y="{ly}" style="{SANS};font-size:14px" fill="{t["ink"]}">{esc(linha)}</text>')
        ly += 21
    ly += 10
    txt.append(check(tx + 9, ly - 5, 9, t["accent"], t["on_accent"]))
    for linha in quebrar(p["destaque"], 40):
        txt.append(f'<text x="{tx + 26}" y="{ly}" style="{SANS};font-size:13.5px;font-weight:700" fill="{t["accent"]}">{esc(linha)}</text>')
        ly += 19
    cx = tx
    cy = H - pad - 34
    for nome in p["chips"]:
        s, w = chip(cx, cy, nome, t)
        txt.append(s)
        cx += w + 8
    corpo.append(f'<g class="fu" style="animation-delay:.15s">{"".join(txt)}</g>')
    return svg(W, H, f'{p["titulo"]}: {p["texto"]} {p["destaque"]}.', "\n".join(corpo))


# ================================================================== 6. MÉTODO
ETAPAS = [
    ("01", "Extrair", "SQL e bancos"),
    ("02", "Validar", "qualidade primeiro"),
    ("03", "Modelar", "fatos e dimensões"),
    ("04", "Visualizar", "Power BI e DAX"),
    ("05", "Decidir", "insight com contexto"),
]


def metodo(t):
    W, H = 900, 150
    bw, bh, gap = 164, 104, 20
    x0 = (W - (5 * bw + 4 * gap)) / 2
    y = 4
    c = []
    linha_y = y + bh + 22
    c.append(f'<line x1="{x0 + 10}" y1="{linha_y}" x2="{W - x0 - 10}" y2="{linha_y}" stroke="{t["border"]}" stroke-width="2" stroke-linecap="round"/>'
             f'<circle r="5" cy="{linha_y}" cx="{x0 + 10}" fill="{t["accent"]}"><animate attributeName="cx" values="{x0 + 10};{W - x0 - 10}" dur="5s" repeatCount="indefinite"/></circle>')
    for i, (n, tit, sub) in enumerate(ETAPAS):
        x = x0 + i * (bw + gap)
        d = i == 1
        fill = t["accent"] if d else t["card"]
        tc = t["on_accent"] if d else t["ink"]
        sc = t["on_accent"] if d else t["muted"]
        c.append(f'<g class="fu" style="animation-delay:{i * .15:.2f}s">'
                 f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="{fill}" stroke="{t["accent"] if d else t["border"]}"/>'
                 f'<text x="{x + 18}" y="{y + 30}" style="{MONO};font-size:12px;font-weight:700" fill="{tc if d else t["accent"]}">{n}</text>'
                 f'<text x="{x + 18}" y="{y + 64}" style="{SANS};font-size:19px;font-weight:700" fill="{tc}">{tit}</text>'
                 f'<text x="{x + 18}" y="{y + 86}" style="{SANS};font-size:12.5px" fill="{sc}">{sub}</text>'
                 f'<circle cx="{x + bw / 2}" cy="{linha_y}" r="{6 if d else 4}" fill="{t["accent"] if d else t["border"]}"/></g>')
        if d:
            c.append(check(x + bw - 24, y + 25, 10, t["on_accent"], t["accent"], "pop", .8))
    return svg(W, H, "Método: extrair, validar, modelar, visualizar e decidir. A validação vem antes de tudo.", "\n".join(c))


# ================================================================== 7. STACK
GRUPOS = [
    ("DADOS", ["SQL", "PostgreSQL", "SQL Server", "Excel"]),
    ("BI", ["Power BI", "DAX", "Power Query", "Star schema"]),
    ("CÓDIGO", ["Python", "Pandas", "Jupyter", "Git e GitHub"]),
    ("QUALIDADE", ["Validação", "Padronização", "Deduplicação", "Conciliação"]),
]


def stack(t):
    W, H = 900, 196
    cw, gap = 210, 20
    c = []
    for i, (g, itens) in enumerate(GRUPOS):
        x = i * (cw + gap)
        destaque = g == "QUALIDADE"
        c.append(f'<g class="fu" style="animation-delay:{i * .12:.2f}s">'
                 f'<rect x="{x + .5}" y=".5" width="{cw - 1}" height="{H - 1}" rx="16" fill="{t["card"]}" stroke="{t["accent"] if destaque else t["border"]}"/>'
                 f'<text x="{x + 20}" y="34" style="{MONO};font-size:12px;font-weight:700;letter-spacing:2px" fill="{t["accent"]}">{g}</text>')
        for j, item in enumerate(itens):
            y = 70 + j * 37
            c.append(f'<rect x="{x + 16}" y="{y - 20}" width="{cw - 32}" height="30" rx="8" fill="{t["chip"]}"/>'
                     f'<circle cx="{x + 30}" cy="{y - 5}" r="3.5" fill="{t["accent"]}"/>'
                     f'<text x="{x + 42}" y="{y}" style="{SANS};font-size:13.5px;font-weight:600" fill="{t["chipt"]}">{esc(item)}</text>')
        c.append('</g>')
    rot = "; ".join(f"{g.lower()}: {', '.join(i)}" for g, i in GRUPOS)
    return svg(W, H, "Ferramentas — " + rot, "\n".join(c))


# ================================================================== 8. RODAPÉ (fixo, marca)
def rodape():
    W, H = 900, 150
    c = f'''<defs><pattern id="pontos" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#FFFFFF" opacity=".07"/></pattern></defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="{NAVY}" stroke="{NAVY_BORDA}"/>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="21" fill="url(#pontos)"/>
<g class="fd">{logo(40, 40, 32)}{wordmark(82, 63, 20)}
  <text x="40" y="106" style="{SANS};font-size:14px" fill="{SLATE}">Análise de dados com qualidade em primeiro lugar.</text>
</g>
<g class="fu" style="animation-delay:.2s">
  <text x="{W - 40}" y="62" text-anchor="end" style="{SANS};font-size:22px;font-weight:700;letter-spacing:-.4px" fill="{OFF}">Vamos conversar sobre dados?</text>
  <text x="{W - 40}" y="90" text-anchor="end" style="{MONO};font-size:12.5px" fill="{TEAL}">lucasreisrodrigues77@gmail.com</text>
  <text x="{W - 40}" y="112" text-anchor="end" style="{MONO};font-size:12.5px" fill="{SLATE}">linkedin.com/in/lucas-rodrigues-8a6259348</text>
</g>'''
    return svg(W, H, "lucas.data — Vamos conversar sobre dados? lucasreisrodrigues77@gmail.com", c)


# ================================================================== gerar
def salvar(nome, conteudo):
    (SAIDA / nome).write_text(conteudo, encoding="utf-8")
    print(f"gerado {nome:32s} {len(conteudo.encode()) / 1024:6.1f} KB")


if __name__ == "__main__":
    SAIDA.mkdir(exist_ok=True)
    salvar("hero.svg", hero())
    salvar("rodape.svg", rodape())
    cache = {p["imagem"]: imagem_b64(p["imagem"], 470) for p in PROJETOS if p["imagem"]}
    for tema, t in TEMAS.items():
        for arq, texto, prim in BOTOES:
            salvar(f"btn-{arq}-{tema}.svg", botao(texto, prim, t))
        for arq, num, rot, tit in SECOES:
            salvar(f"secao-{arq}-{tema}.svg", cabecalho(num, rot, tit, t))
        salvar(f"numeros-{tema}.svg", numeros(t))
        salvar(f"metodo-{tema}.svg", metodo(t))
        salvar(f"stack-{tema}.svg", stack(t))
        for p in PROJETOS:
            salvar(f"projeto-{p['arquivo']}-{tema}.svg", card_projeto(p, t, cache))
