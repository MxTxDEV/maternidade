#!/usr/bin/env python3
"""Gera os e-books do Maternidade Completa em PDF + as capas em PNG.

Uso:  python3 ebooks/build.py            (gera todos)
      python3 ebooks/build.py 03         (gera só o e-book 03)

Cada e-book é um arquivo em ebooks/conteudo/NN-nome.md com este formato:

    titulo: Amamentação Sem Complicação
    subtitulo: Pega correta, posições e como vencer as primeiras semanas
    emoji: 🤱
    ---
    texto de abertura...
    # Capítulo (vira nova página e entra no sumário)
    ## Seção
    ### Subseção
    - item de lista
    [ ] item de checklist
    :::dica Título da caixa      (tipos: dica, atencao, medico, mito)
    texto da caixa
    :::
    | cabeçalho | cabeçalho |
    | célula    | célula    |

Saída: ebooks/pdf/NN-nome.pdf, assets/capas/NN.png e assets/paginas/NN.png
"""
import html
import re
import sys
from pathlib import Path

import subprocess

from ilustracoes import cena

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "conteudo"
OUT_HTML = ROOT / "html"
OUT_PDF = ROOT / "pdf"
CAPAS = ROOT.parent / "assets" / "capas"
PAGINAS = ROOT.parent / "assets" / "paginas"

MARCA = "Maternidade Completa"

# paleta por e-book (cor principal, cor de fundo clara)
CORES = {
    "01": ("#c2185b", "#fde4ee"), "02": ("#d81b60", "#fde6ef"),
    "03": ("#7b1fa2", "#f1e4f7"), "04": ("#e65100", "#fff0e0"),
    "05": ("#00897b", "#e0f4f1"), "06": ("#5e35b1", "#ece6f7"),
    "07": ("#ad1457", "#fbe3ec"), "08": ("#8e24aa", "#f4e3f7"),
    "09": ("#00838f", "#e0f3f5"), "10": ("#ef6c00", "#fff1e2"),
    "11": ("#4a148c", "#efe4f7"),
}


def inline(t: str) -> str:
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", t)
    return t


def parse(text: str):
    head, body = text.split("\n---\n", 1)
    meta = {}
    for line in head.strip().splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()

    out, toc = [], []
    lines = body.strip("\n").splitlines()
    i, para, lst, chk, table, ol = 0, [], [], [], [], []

    def flush():
        nonlocal para, lst, chk, table, ol
        if ol:
            out.append('<ol class="steps">' + "".join(f"<li>{inline(x)}</li>" for x in ol) + "</ol>")
            ol = []
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para = []
        if lst:
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in lst) + "</ul>")
            lst = []
        if chk:
            out.append('<ul class="check">' + "".join(f"<li>{inline(x)}</li>" for x in chk) + "</ul>")
            chk = []
        if table:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in table]
            rows = [r for r in rows if not all(set(c) <= set("-: ") for c in r)]
            h = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>")
            table = []

    labels = {"dica": "💡 Dica", "atencao": "⚠️ Atenção", "medico": "🩺 Procure o médico se", "mito": "🤔 Mito ou verdade"}
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith(":::") and len(s) > 3:
            flush()
            kind, _, title = s[3:].partition(" ")
            inner = []
            i += 1
            while lines[i].strip() != ":::":
                inner.append(lines[i])
                i += 1
            sub, _ = parse("x: x\n---\n" + "\n".join(inner))
            ttl = inline(title) if title else labels.get(kind, "")
            out.append(f'<div class="box {kind}"><div class="box-t">{ttl}</div>{sub}</div>')
        elif s.startswith("# "):
            flush()
            n = len(toc) + 1
            toc.append(s[2:])
            out.append(f'<h1 class="chap" id="c{n}"><span>Capítulo {n}</span>{inline(s[2:])}</h1>')
        elif s.startswith("### "):
            flush(); out.append(f"<h3>{inline(s[4:])}</h3>")
        elif s.startswith("## "):
            flush(); out.append(f"<h2>{inline(s[3:])}</h2>")
        elif s.startswith("[ ] "):
            if para or lst or table: flush()
            chk.append(s[4:])
        elif re.match(r"^\d+\. ", s):
            if para or lst or chk or table: flush()
            ol.append(re.sub(r"^\d+\. ", "", s))
        elif s.startswith("- "):
            if para or chk or table or ol: flush()
            lst.append(s[2:])
        elif s.startswith("|"):
            if para or lst or chk: flush()
            table.append(s)
        elif not s:
            flush()
        else:
            if lst or chk or table or ol: flush()
            para.append(s)
        i += 1
    flush()
    if text.startswith("x: x"):
        return "\n".join(out), toc
    return {"meta": meta, "html": "\n".join(out), "toc": toc}


CSS = """
@page{size:A4;margin:22mm 20mm 22mm 20mm}
@page :first{margin:0}
*{box-sizing:border-box}
body{font-family:'Nunito',sans-serif;color:#3a2430;font-size:11.5pt;line-height:1.62;margin:0}
h1,h2,h3,.cover h1{font-family:'Poppins',sans-serif}
.cover{height:297mm;width:210mm;position:relative;overflow:hidden;background:var(--l);color:#4a1d33;
  padding:16mm 18mm 14mm;display:flex;flex-direction:column;align-items:center;text-align:center;page-break-after:always}
.cover .bar{width:100%;display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:9.5pt;letter-spacing:.16em;text-transform:uppercase}
.cover .bar .pill{background:var(--c);color:#fff;border-radius:20mm;padding:1.6mm 4.5mm;letter-spacing:.12em}
.cover .art{width:162mm;height:162mm;margin-top:14mm;border-radius:50%;box-shadow:0 0 0 5mm rgba(255,255,255,.75),0 12mm 24mm -10mm rgba(74,29,51,.35)}
.cover .art svg{width:100%;height:100%;display:block}
.cover .kind{margin-top:14mm;font-weight:800;font-size:10pt;letter-spacing:.24em;text-transform:uppercase;color:var(--c)}
.cover h1{font-size:36pt;line-height:1.08;margin:3mm 0 0;font-weight:800;max-width:170mm}
.cover .sub{font-size:14pt;margin-top:5mm;max-width:150mm;color:#7a5566}
.cover .foot{margin-top:auto;font-size:9pt;color:#9a7586;display:flex;gap:3mm;align-items:center}
.cover .foot b{color:var(--c)}
.cover.bonus{background:radial-gradient(circle at 50% 30%,#8e2a8e 0,#4a1260 60%,#2c0b3a 100%);color:#fff}
.cover.bonus .bar .pill{background:#ffd23f;color:#4a1260}
.cover.bonus .kind{color:#ffd23f}
.cover.bonus .sub{color:#f3dcef}
.cover.bonus .foot{color:#e7c9e3}.cover.bonus .foot b{color:#ffd23f}
.cover.bonus .art{box-shadow:0 0 0 5mm rgba(255,210,63,.85),0 0 30mm 4mm rgba(255,210,63,.35)}
.cover .ribbon{position:absolute;top:22mm;right:-22mm;transform:rotate(38deg);background:#ffd23f;color:#4a1260;font-weight:800;font-size:10pt;letter-spacing:.12em;padding:2mm 26mm}
ol.steps{padding-left:0;list-style:none;counter-reset:s;margin:0 0 4mm}
ol.steps li{counter-increment:s;position:relative;padding-left:10mm;margin-bottom:2mm}
ol.steps li::before{content:counter(s);position:absolute;left:0;top:.2mm;width:6.5mm;height:6.5mm;border-radius:50%;background:var(--c);color:#fff;font-weight:800;font-size:9pt;display:flex;align-items:center;justify-content:center}
.toc{page-break-after:always}
.toc h2{font-size:22pt;color:var(--c);margin:0 0 6mm}
.toc ol{list-style:none;padding:0;margin:0;counter-reset:t}
.toc li{counter-increment:t;display:flex;gap:5mm;align-items:center;padding:3.2mm 0;border-bottom:1px dashed #e7cfd9;font-size:12.5pt;font-weight:700}
.toc li::before{content:counter(t,decimal-leading-zero);font-family:'Poppins';font-weight:800;color:#fff;background:var(--c);border-radius:50%;width:9mm;height:9mm;display:flex;align-items:center;justify-content:center;font-size:10pt;flex:none}
.intro{background:var(--l);border-radius:5mm;padding:7mm 8mm;margin-top:10mm}
.intro p:first-child{margin-top:0}
h1.chap{page-break-before:always;font-size:24pt;color:var(--c);margin:0 0 6mm;line-height:1.15;padding-bottom:4mm;border-bottom:3px solid var(--l)}
h1.chap span{display:block;font-size:10pt;letter-spacing:.2em;text-transform:uppercase;color:#a0788a;font-family:'Nunito';font-weight:800;margin-bottom:2mm}
h2{font-size:15pt;color:var(--c);margin:7mm 0 2mm;page-break-after:avoid}
h3{font-size:12.5pt;margin:5mm 0 1.5mm;page-break-after:avoid}
p{margin:0 0 3mm}
ul{margin:0 0 4mm;padding-left:6mm}
li{margin-bottom:1.4mm}
ul.check{list-style:none;padding-left:0}
ul.check li{padding-left:8mm;position:relative}
ul.check li::before{content:"";position:absolute;left:0;top:1.2mm;width:4mm;height:4mm;border:1.6px solid var(--c);border-radius:1mm}
.box{border-radius:4mm;padding:4.5mm 6mm;margin:4mm 0 5mm;page-break-inside:avoid;border-left:5px solid}
.box-t{font-weight:800;margin-bottom:1.5mm;font-size:11.5pt}
.box p:last-child,.box ul:last-child{margin-bottom:0}
.box.dica{background:#fff8dc;border-color:#f4b400}
.box.atencao{background:#ffece9;border-color:#e53935}
.box.medico{background:#e8f4fd;border-color:#1e88e5}
.box.mito{background:var(--l);border-color:var(--c)}
table{width:100%;border-collapse:collapse;margin:3mm 0 5mm;font-size:10.5pt;page-break-inside:avoid}
th{background:var(--c);color:#fff;text-align:left;padding:2.4mm 3mm}
td{padding:2.2mm 3mm;border-bottom:1px solid #f0dbe4;vertical-align:top}
tr:nth-child(even) td{background:#fdf6f9}
.end{page-break-before:always;text-align:center;padding-top:40mm}
.end .heart{font-size:54pt}
.end h2{font-size:22pt}
.end p{max-width:130mm;margin:0 auto 4mm}
.end .legal{font-size:9pt;color:#9a8090;margin-top:20mm}
"""

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&family=Nunito:ital,wght@0,400;0,700;0,800;1,400&display=swap" rel="stylesheet">'


def render(num: str, doc: dict, total: int) -> str:
    m = doc["meta"]
    c, l = CORES.get(num, ("#c2185b", "#fde4ee"))
    bonus = int(num) > 10
    body_html = doc["html"]
    # o texto antes do 1º capítulo vira a introdução (fica na página do sumário)
    intro, sep, rest = body_html.partition('<h1 class="chap"')
    rest = sep + rest
    toc = "".join(f"<li>{html.escape(t)}</li>" for t in doc["toc"])
    art = cena(num, c, l)
    if bonus:
        cover = f"""<section class="cover bonus">
  <div class="bar"><span>{MARCA}</span><span class="pill">★ {"Bônus especial" if num == "11" else "Bônus extra"}</span></div>
  <div class="art">{art}</div>
  <div class="kind">{html.escape(m.get("selo", "Bônus exclusivo"))}</div>
  <h1>{html.escape(m['titulo'])}</h1>
  <div class="sub">{html.escape(m['subtitulo'])}</div>
  <div class="foot"><b>♥</b> Material complementar do kit {MARCA} <b>♥</b></div>
</section>"""
    else:
        cover = f"""<section class="cover">
  <div class="bar"><span>{MARCA}</span><span class="pill">E-book {num}</span></div>
  <div class="art">{art}</div>
  <div class="kind">E-book {num} de {total}</div>
  <h1>{html.escape(m['titulo'])}</h1>
  <div class="sub">{html.escape(m['subtitulo'])}</div>
  <div class="foot"><b>♥</b> Guia de apoio para mães · não substitui o acompanhamento médico <b>♥</b></div>
</section>"""
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<title>{html.escape(m['titulo'])} — {MARCA}</title>{FONTS}
<style>:root{{--c:{c};--l:{l}}}{CSS}</style></head><body>
{cover}
<section class="toc"><h2>Neste e-book</h2><ol>{toc}</ol><div class="intro">{intro}</div></section>
{rest}
<section class="end"><div class="heart">💗</div><h2 style="color:{c}">Você está fazendo um ótimo trabalho</h2>
<p>Nenhuma mãe sabe tudo — e tudo bem. Volte a este material sempre que precisar e confie no seu instinto.</p>
<p>Continue no próximo e-book do <strong>{MARCA}</strong>.</p>
<p class="legal">Este material é educativo e foi elaborado com base em orientações do Ministério da Saúde e da Sociedade Brasileira de Pediatria.
Ele não substitui consultas, diagnóstico ou tratamento feitos por pediatra, obstetra ou outro profissional de saúde.
Em caso de emergência, procure o pronto-socorro ou ligue 192 (SAMU).<br>© {MARCA} · Uso pessoal e intransferível.</p></section>
</body></html>"""


def main():
    only = sys.argv[1:]
    files = sorted(SRC.glob("*.md"))
    total = sum(1 for f in files if int(f.name[:2]) <= 10)
    OUT_HTML.mkdir(parents=True, exist_ok=True)
    feitos = []
    for f in files:
        num = f.name[:2]
        if only and num not in only:
            continue
        doc = parse(f.read_text(encoding="utf-8"))
        (OUT_HTML / f"{f.stem}.html").write_text(render(num, doc, total), encoding="utf-8")
        feitos.append(f.stem)
        print(f"{num}  {doc['meta']['titulo']}")
    # PDFs, capas e prévias são gerados pelo Chromium (Playwright para Node)
    subprocess.run(["node", str(ROOT / "render.js"), *feitos], check=True)
    web_imagens()


def web_imagens():
    """Versões leves (JPG) das capas e prévias para a página de vendas."""
    from PIL import Image
    web = ROOT.parent / "assets" / "web"
    web.mkdir(parents=True, exist_ok=True)
    for png in sorted(CAPAS.glob("*.png")):
        im = Image.open(png).convert("RGB")
        im.resize((520, round(520 * im.height / im.width)), Image.LANCZOS).save(web / f"capa-{png.stem}.jpg", quality=86, optimize=True)
    for png in sorted(PAGINAS.glob("*.png")):
        im = Image.open(png).convert("RGB")
        im.resize((620, round(620 * im.height / im.width)), Image.LANCZOS).save(web / f"pagina-{png.stem}.jpg", quality=84, optimize=True)


if __name__ == "__main__":
    main()
