"""
Gera as imagens SVG do README do perfil (versões escura e clara).

Uso:  python assets/src/gerar_svgs.py
Saída: assets/*.svg

Edite os textos e números abaixo e rode de novo. As animações são CSS dentro do próprio SVG,
então funcionam no GitHub sem depender de nenhum serviço externo.
"""
from pathlib import Path

SAIDA = Path(__file__).resolve().parent.parent

TEMAS = {
    "dark": dict(bg="#0d1117", card="#161b22", border="#30363d", text="#e6edf3", muted="#8b949e",
                 accent="#00b4d8", accent2="#2f81f7", hl="#123b66", ok="#3fb950"),
    "light": dict(bg="#ffffff", card="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#59636e",
                  accent="#0f6e8c", accent2="#0969da", hl="#0f4c6e", ok="#1a7f37"),
}
FONTE = "font-family:'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "font-family:'SFMono-Regular',Consolas,'Liberation Mono',monospace"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------- 1. fluxo de trabalho
ETAPAS = [
    ("01", "Extrair", "SQL e bancos"),
    ("02", "Validar", "qualidade primeiro"),
    ("03", "Modelar", "fatos, dimensões, DAX"),
    ("04", "Visualizar", "Power BI"),
    ("05", "Decidir", "insight com contexto"),
]


def svg_fluxo(t):
    W, H = 900, 170
    bw, bh, gap = 152, 86, 25
    x0 = (W - (5 * bw + 4 * gap)) / 2
    y = 46
    partes = []
    for i, (n, titulo, sub) in enumerate(ETAPAS):
        x = x0 + i * (bw + gap)
        destaque = i == 1
        fill = t["hl"] if destaque else t["card"]
        stroke = t["accent"] if destaque else t["border"]
        tc = "#ffffff" if destaque else t["text"]
        sc = "#bfe9f3" if destaque else t["muted"]
        partes.append(f'''
  <g class="etapa" style="animation-delay:{i*0.18:.2f}s">
    <rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="{2 if destaque else 1}"/>
    <text x="{x+16}" y="{y+24}" style="{MONO};font-size:11px;font-weight:600" fill="{t['accent'] if not destaque else '#8fdcef'}">{n}</text>
    <text x="{x+16}" y="{y+50}" style="{FONTE};font-size:18px;font-weight:700" fill="{tc}">{esc(titulo)}</text>
    <text x="{x+16}" y="{y+70}" style="{FONTE};font-size:12px" fill="{sc}">{esc(sub)}</text>
    {f'<circle cx="{x+bw-20}" cy="{y+20}" r="9" fill="{t["ok"]}"/><path d="M{x+bw-24.5} {y+20} l3 3.2 l6 -6.4" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if destaque else ''}
  </g>''')
        if i < 4:
            ax = x + bw
            partes.append(f'<path d="M{ax+5} {y+bh/2} h{gap-10}" stroke="{t["border"]}" stroke-width="2"/>'
                          f'<path d="M{ax+gap-9} {y+bh/2-4} l4 4 l-4 4" stroke="{t["muted"]}" stroke-width="2" fill="none"/>')
    linha_y = y + bh + 14
    partes.append(f'''
  <line x1="{x0}" y1="{linha_y}" x2="{W-x0}" y2="{linha_y}" stroke="{t['border']}" stroke-width="2" stroke-linecap="round"/>
  <circle r="5" cy="{linha_y}" fill="{t['accent']}" class="pulso"><animate attributeName="cx" values="{x0};{W-x0}" dur="5s" repeatCount="indefinite"/></circle>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Como eu trabalho com dados: extrair, validar, modelar, visualizar, decidir">
  <style>
    .etapa {{ animation: surgir .6s ease-out backwards; }}
    @keyframes surgir {{ from {{ opacity:0; transform: translateY(8px); }} to {{ opacity:1; transform: none; }} }}
    .pulso {{ filter: drop-shadow(0 0 4px {t['accent']}); }}
  </style>
  <text x="{x0}" y="26" style="{MONO};font-size:12px;font-weight:600;letter-spacing:1.5px" fill="{t['muted']}">COMO EU TRABALHO COM DADOS</text>
  {''.join(partes)}
</svg>'''


# ---------------------------------------------------------------- 2. números
NUMEROS = [
    ("≈4,7 mil", "registros integrados", "em um relatório real de Power BI"),
    ("38", "planilhas diagnosticadas", "com conferência de totais"),
    ("2", "dashboards publicados", "online, com repositório aberto"),
    ("5", "certificações", "em Power BI, SQL, Python e IA"),
]


def svg_numeros(t):
    W, H = 900, 128
    cw, gap = 207, 18
    x0 = (W - (4 * cw + 3 * gap)) / 2
    partes = []
    for i, (num, tit, sub) in enumerate(NUMEROS):
        x = x0 + i * (cw + gap)
        partes.append(f'''
  <g class="card" style="animation-delay:{0.15+i*0.15:.2f}s">
    <rect x="{x}" y="8" width="{cw}" height="110" rx="12" fill="{t['card']}" stroke="{t['border']}"/>
    <rect x="{x}" y="8" width="4" height="110" rx="2" fill="{t['accent']}"/>
    <text x="{x+20}" y="50" style="{FONTE};font-size:30px;font-weight:800" fill="{t['text']}">{esc(num)}</text>
    <text x="{x+20}" y="76" style="{FONTE};font-size:13px;font-weight:600" fill="{t['accent']}">{esc(tit)}</text>
    <text x="{x+20}" y="98" style="{FONTE};font-size:11.5px" fill="{t['muted']}">{esc(sub)}</text>
  </g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Números: 4,7 mil registros integrados, 38 planilhas diagnosticadas, 2 dashboards publicados, 5 certificações">
  <style>
    .card {{ animation: surgir .7s ease-out backwards; }}
    @keyframes surgir {{ from {{ opacity:0; transform: translateY(10px); }} to {{ opacity:1; transform:none; }} }}
  </style>
  {''.join(partes)}
</svg>'''


# ---------------------------------------------------------------- 3. diagrama do sistema financeiro
PASSOS = [
    ("38 planilhas", "3 formatos diferentes"),
    ("Staging", "cópia fiel + origem"),
    ("Regras de qualidade", "duplicatas, datas, grafias"),
    ("Modelo dimensional", "fatos e dimensões"),
    ("Conferência", "totais batem mês a mês"),
]


def svg_financeiro(t):
    W, H = 440, 248
    bw, bh, gap = 300, 36, 10
    x = (W - bw) / 2
    partes = []
    for i, (tit, sub) in enumerate(PASSOS):
        y = 12 + i * (bh + gap)
        ultimo = i == len(PASSOS) - 1
        partes.append(f'''
  <g class="passo" style="animation-delay:{i*0.25:.2f}s">
    <rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="9" fill="{t['hl'] if ultimo else t['card']}" stroke="{t['accent'] if ultimo else t['border']}"/>
    <text x="{x+14}" y="{y+23}" style="{FONTE};font-size:13.5px;font-weight:700" fill="{'#ffffff' if ultimo else t['text']}">{esc(tit)}</text>
    <text x="{x+bw-14}" y="{y+23}" text-anchor="end" style="{FONTE};font-size:11.5px" fill="{'#bfe9f3' if ultimo else t['muted']}">{esc(sub)}</text>
  </g>''')
        if not ultimo:
            partes.append(f'<path d="M{W/2} {y+bh+1} v{gap-2}" stroke="{t["accent"]}" stroke-width="2"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Fluxo da migração: 38 planilhas, staging, regras de qualidade, modelo dimensional, conferência de totais">
  <style>
    .passo {{ animation: surgir .5s ease-out backwards; }}
    @keyframes surgir {{ from {{ opacity:0; transform: translateX(-8px); }} to {{ opacity:1; transform:none; }} }}
  </style>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{t['bg']}" stroke="{t['border']}"/>
  {''.join(partes)}
</svg>'''


if __name__ == "__main__":
    for nome, tema in TEMAS.items():
        for base, func in [("fluxo", svg_fluxo), ("numeros", svg_numeros), ("financeiro", svg_financeiro)]:
            arq = SAIDA / f"{base}-{nome}.svg"
            arq.write_text(func(tema), encoding="utf-8")
            print("gerado", arq.name)
