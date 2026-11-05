"""Ilustrações minimalistas (SVG) de mãe e bebê para as capas dos e-books.

Cada capa combina uma pose da mãe com o bebê e ícones que representam o tema.
Tudo é vetor: não depende de imagens externas e fica nítido em qualquer tamanho.
"""

HAIR = "#4a2c2a"
INK = "#4a1d33"
PELES = ["#f3c7aa", "#e0a882", "#b87a57"]


# ---------------------------------------------------------------- peças base
def _eyes(x, y, mode, gap=12, size=6):
    out = []
    for ex in (x - gap, x + gap):
        if mode == "open":
            out.append(f'<circle cx="{ex}" cy="{y}" r="2.8" fill="{INK}"/>')
        elif mode == "up":
            out.append(f'<path d="M{ex-size},{y+2} Q{ex},{y-4} {ex+size},{y+2}" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
        else:  # closed / down
            out.append(f'<path d="M{ex-size},{y} Q{ex},{y+5} {ex+size},{y}" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
    return "".join(out)


def mae(x, y, skin, top, tilt=0, eyes="closed", belly=False, smile=True):
    """Busto da mãe com a cabeça em (x, y)."""
    torso = (f'<path d="M{x-120},{y+300} C{x-120},{y+130} {x-78},{y+66} {x},{y+66} '
             f'C{x+78},{y+66} {x+120},{y+130} {x+120},{y+300} Z" fill="{top}"/>')
    neck = f'<rect x="{x-13}" y="{y+22}" width="26" height="50" rx="10" fill="{skin}"/>'
    vneck = f'<path d="M{x-22},{y+66} L{x},{y+92} L{x+22},{y+66} Z" fill="{skin}"/>'
    bump = ""
    if belly:
        bump = (f'<ellipse cx="{x+8}" cy="{y+205}" rx="78" ry="62" fill="{top}" stroke="rgba(0,0,0,.06)" stroke-width="3"/>'
                f'<path d="M{x-2},{y+200} c-8,-12 -26,-4 -14,12 l14,13 l14,-13 c12,-16 -6,-24 -14,-12z" fill="#fff" opacity=".9"/>')
    mouth = (f'<path d="M{x-8},{y+22} Q{x},{y+28} {x+8},{y+22}" stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
             if smile else "")
    head = (f'<g transform="rotate({tilt} {x} {y+40})">'
            f'<ellipse cx="{x-4}" cy="{y+10}" rx="42" ry="46" fill="{HAIR}"/>'
            f'<circle cx="{x-6}" cy="{y-44}" r="17" fill="{HAIR}"/>'
            f'<circle cx="{x}" cy="{y+6}" r="34" fill="{skin}"/>'
            f'<path d="M{x-37},{y+4} C{x-38},{y-46} {x+38},{y-46} {x+37},{y-4} C{x+16},{y-22} {x-12},{y-20} {x-37},{y+4} Z" fill="{HAIR}"/>'
            f'{_eyes(x, y+8, eyes)}'
            f'<circle cx="{x-21}" cy="{y+19}" r="5.5" fill="#ff8fa3" opacity=".45"/>'
            f'<circle cx="{x+21}" cy="{y+19}" r="5.5" fill="#ff8fa3" opacity=".45"/>'
            f'{mouth}</g>')
    return torso + neck + vneck + bump + head


def bebe(x, y, skin, blanket, angle=90, length=78, eyes="closed", r=23, arms_up=False, smile=True):
    """Bebê enrolado na manta. (x, y) é o centro da cabeça; angle é a direção do corpo."""
    import math
    a = math.radians(angle)
    bx, by = x + math.cos(a) * length * .62, y + math.sin(a) * length * .62
    body = (f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="{length*.7:.1f}" ry="{r*1.25:.1f}" '
            f'transform="rotate({angle} {bx:.1f} {by:.1f})" fill="{blanket}"/>')
    hood = f'<circle cx="{x}" cy="{y}" r="{r+7}" fill="{blanket}"/>'
    arms = ""
    if arms_up:
        arms = (f'<path d="M{x-16},{y+30} q-22,-16 -24,-40" stroke="{skin}" stroke-width="11" fill="none" stroke-linecap="round"/>'
                f'<path d="M{x+16},{y+30} q22,-16 24,-40" stroke="{skin}" stroke-width="11" fill="none" stroke-linecap="round"/>')
        hood = ""
    face = (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{skin}"/>'
            f'<path d="M{x-3},{y-r+1} q4,-9 9,-3" stroke="{HAIR}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
            f'{_eyes(x, y+1, eyes, gap=8, size=4)}'
            f'<circle cx="{x-13}" cy="{y+8}" r="4" fill="#ff8fa3" opacity=".5"/>'
            f'<circle cx="{x+13}" cy="{y+8}" r="4" fill="#ff8fa3" opacity=".5"/>')
    if smile:
        face += f'<path d="M{x-5},{y+10} Q{x},{y+15} {x+5},{y+10}" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    return body + arms + hood + face


def braco(d, skin, w=24):
    return f'<path d="{d}" stroke="{skin}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


# ---------------------------------------------------------------- ícones
def ic_lua(x, y, c="#fff"):
    return (f'<path d="M{x+18},{y-26} a30,30 0 1,0 14,44 a24,24 0 1,1 -14,-44z" fill="{c}"/>'
            + "".join(f'<path d="M{sx},{sy-8} l2.4,5.6 l5.6,2.4 l-5.6,2.4 l-2.4,5.6 l-2.4,-5.6 l-5.6,-2.4 l5.6,-2.4z" fill="{c}"/>'
                      for sx, sy in ((x+46, y-30), (x+60, y+8), (x-20, y-44))))


def ic_gota(x, y, c="#fff"):
    return (f'<path d="M{x},{y-30} C{x+20},{y-4} {x+24},{y+6} {x+24},{y+14} a24,24 0 0,1 -48,0 '
            f'C{x-24},{y+6} {x-20},{y-4} {x},{y-30}z" fill="{c}"/>'
            f'<path d="M{x-10},{y+12} a11,11 0 0,0 8,12" stroke="rgba(0,0,0,.15)" stroke-width="3.5" fill="none" stroke-linecap="round"/>')


def ic_coracao(x, y, s=1, c="#fff"):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0,10 C-4,-6 -28,-6 -28,12 C-28,26 -10,36 0,46 '
            f'C10,36 28,26 28,12 C28,-6 4,-6 0,10z" fill="{c}"/>')


def ic_tigela(x, y, c="#fff", c2="#ffd23f"):
    return (f'<path d="M{x-38},{y} h76 a38,34 0 0,1 -76,0z" fill="{c}"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="38" ry="7" fill="{c2}"/>'
            f'<path d="M{x+18},{y-6} L{x+52},{y-46}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
            f'<ellipse cx="{x+56}" cy="{y-52}" rx="9" ry="13" transform="rotate(40 {x+56} {y-52})" fill="{c}"/>')


def ic_colher(x1, y1, x2, y2, c="#fff", food="#ffb74d"):
    return (f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'
            f'<ellipse cx="{x2}" cy="{y2}" rx="13" ry="9" fill="{c}"/>'
            f'<ellipse cx="{x2}" cy="{y2-3}" rx="8" ry="5" fill="{food}"/>')


def ic_saude(x, y, c="#fff", c2="#e53950"):
    return (f'<path d="M{x},{y-34} l30,12 v22 c0,22 -14,36 -30,44 c-16,-8 -30,-22 -30,-44 v-22z" fill="{c}"/>'
            f'<rect x="{x-6}" y="{y-16}" width="12" height="36" rx="3" fill="{c2}"/>'
            f'<rect x="{x-18}" y="{y-4}" width="36" height="12" rx="3" fill="{c2}"/>')


def ic_pezinhos(x, y, c="#fff"):
    def pe(px, py, rot):
        toes = "".join(f'<circle cx="{px+dx}" cy="{py+dy}" r="{r}" fill="{c}"/>'
                       for dx, dy, r in ((-9, -24, 4.5), (-1, -27, 4), (7, -26, 3.6), (13, -22, 3.2), (17, -16, 2.8)))
        return (f'<g transform="rotate({rot} {px} {py})"><ellipse cx="{px+2}" cy="{py}" rx="13" ry="19" fill="{c}"/>{toes}</g>')
    return pe(x, y + 14, -12) + pe(x + 40, y - 22, 14) + pe(x + 6, y - 64, -10)


def ic_ondas(x, y, c="#fff"):
    return "".join(f'<path d="M{x},{y+i*16} q12,-12 24,0 t24,0 t24,0" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round" opacity="{1-i*.25}"/>'
                   for i in range(3))


def ic_casa(x, y, c="#fff", c2="#ffd23f"):
    return (f'<path d="M{x-36},{y} L{x},{y-32} L{x+36},{y}" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{x-26},{y-6} v36 h52 v-36" fill="{c}"/>'
            f'<path d="M{x},{y+6} c-3,-5 -12,-2 -7,5 l7,7 l7,-7 c5,-7 -4,-10 -7,-5z" fill="{c2}"/>')


def ic_checklist(x, y, c="#fff", c2="#ffd23f"):
    rows = "".join(
        f'<rect x="{x-24}" y="{y-22+i*20}" width="10" height="10" rx="2" fill="{c2}"/>'
        f'<rect x="{x-8}" y="{y-20+i*20}" width="{34-i*6}" height="6" rx="3" fill="#e9d6df"/>' for i in range(3))
    return (f'<rect x="{x-36}" y="{y-44}" width="72" height="96" rx="10" fill="{c}"/>'
            f'<rect x="{x-14}" y="{y-52}" width="28" height="14" rx="5" fill="{c2}"/>{rows}')


def ic_chocalho(x, y, c="#fff", c2="#ffd23f"):
    return (f'<path d="M{x},{y} L{x+30},{y+40}" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="{x+34}" cy="{y+46}" r="9" fill="{c}"/>'
            f'<circle cx="{x-6}" cy="{y-8}" r="24" fill="{c}"/><circle cx="{x-6}" cy="{y-8}" r="11" fill="{c2}"/>')


def ic_blocos(x, y, c="#fff", c2="#ffd23f"):
    return (f'<rect x="{x-30}" y="{y}" width="30" height="30" rx="5" fill="{c}"/>'
            f'<rect x="{x+4}" y="{y}" width="30" height="30" rx="5" fill="{c2}"/>'
            f'<rect x="{x-13}" y="{y-34}" width="30" height="30" rx="5" fill="{c}" transform="rotate(8 {x+2} {y-19})"/>')


def ic_calendario(x, y, c="#fff", c2="#ffd23f"):
    dots = "".join(f'<rect x="{x-26+i%4*15}" y="{y-2+i//4*14}" width="9" height="8" rx="2" fill="{c2 if i==6 else "#e9d6df"}"/>' for i in range(8))
    return (f'<rect x="{x-36}" y="{y-34}" width="72" height="66" rx="10" fill="{c}"/>'
            f'<rect x="{x-36}" y="{y-34}" width="72" height="20" rx="10" fill="{c2}"/>'
            f'<rect x="{x-22}" y="{y-44}" width="7" height="18" rx="3.5" fill="{INK}"/>'
            f'<rect x="{x+15}" y="{y-44}" width="7" height="18" rx="3.5" fill="{INK}"/>{dots}')


def ic_mala(x, y, c="#fff", c2="#ffd23f"):
    return (f'<rect x="{x-14}" y="{y-40}" width="28" height="16" rx="6" fill="none" stroke="{c}" stroke-width="6"/>'
            f'<rect x="{x-36}" y="{y-28}" width="72" height="56" rx="12" fill="{c}"/>'
            f'<rect x="{x-36}" y="{y-6}" width="72" height="7" fill="{c2}"/>')


def brilhos(c="#fff", pts=((70, 90), (330, 70), (340, 300))):
    return "".join(f'<path d="M{x},{y-9} l2.6,6.4 l6.4,2.6 l-6.4,2.6 l-2.6,6.4 l-2.6,-6.4 l-6.4,-2.6 l6.4,-2.6z" fill="{c}" opacity=".85"/>'
                   for x, y in pts)


# ---------------------------------------------------------------- composições
def cena(num: str, cor: str, clara: str) -> str:
    """SVG 400x400 da capa do e-book `num`."""
    s0, s1, s2 = PELES
    top = "#ffffff"
    W = "#fffaf7"
    Y = "#ffe08a"
    bg = cor
    parts = []

    if num == "01":  # gestante + mala da maternidade
        parts += [ic_mala(312, 130), ic_coracao(88, 108, .8),
                  mae(190, 96, s0, "#ffd3e2", tilt=-6, eyes="down", belly=True),
                  braco("M120,236 Q140,292 196,282", s0, 20)]
    elif num == "02":  # amamentando
        parts += [ic_gota(318, 118), brilhos(pts=((86, 110), (300, 60))),
                  mae(178, 120, s1, top, tilt=12, eyes="down"),
                  bebe(232, 236, s1, W, angle=160, length=92, eyes="closed", smile=False),
                  braco("M104,270 Q150,320 250,286", s1)]
    elif num == "03":  # ninando para dormir
        bg = "#4a2a7a"
        parts += [ic_lua(296, 112, "#ffe08a"),
                  mae(196, 118, s0, "#efe3ff", tilt=8, eyes="closed"),
                  bebe(140, 250, s0, W, angle=0, length=118, eyes="closed"),
                  braco("M98,292 Q190,330 300,262", s0)]
    elif num == "04":  # dando papinha
        parts += [ic_tigela(318, 300, Y),
                  mae(128, 148, s2, top, tilt=-10, eyes="down"),
                  braco("M168,262 Q214,250 236,214", s2, 20),
                  ic_colher(236, 214, 262, 190, "#fff", "#ff9800"),
                  bebe(290, 186, s2, Y, angle=95, length=96, eyes="open", arms_up=False)]
    elif num == "05":  # cuidado e proteção (colo + escudo de saúde)
        parts += [ic_saude(316, 118), ic_coracao(84, 120, .55),
                  mae(176, 130, s1, top, tilt=10, eyes="closed"),
                  bebe(232, 176, s1, W, angle=100, length=110, eyes="closed"),
                  braco("M118,300 Q160,250 262,262", s1)]
    elif num == "06":  # erguendo o bebê (crescimento)
        parts += [ic_pezinhos(330, 300), brilhos(pts=((80, 110), (130, 60))),
                  mae(180, 252, s0, top, tilt=-10, eyes="up"),
                  bebe(262, 92, s0, Y, angle=90, length=90, eyes="open", arms_up=True),
                  braco("M95,340 C66,240 150,150 236,150", s0, 20), braco("M265,340 C322,262 312,188 282,154", s0, 20)]
    elif num == "07":  # acalmando a cólica (bebê no ombro)
        parts += [ic_ondas(60, 150), ic_coracao(320, 100, .6), ic_coracao(344, 170, .4),
                  mae(166, 132, s2, top, tilt=6, eyes="closed"),
                  bebe(238, 150, s2, "#ffd6e2", angle=110, length=108, eyes="closed", smile=False),
                  braco("M110,320 Q170,250 270,240", s2)]
    elif num == "08":  # mãe acolhida, coração grande
        parts += [ic_coracao(200, 70, 4.6, "rgba(255,255,255,.22)"),
                  mae(190, 140, s0, top, tilt=-4, eyes="closed"),
                  bebe(250, 214, s0, W, angle=140, length=84, eyes="closed"),
                  braco("M116,300 Q176,260 276,258", s0), ic_coracao(96, 96, .55), brilhos(pts=((330, 90),))]
    elif num == "09":  # organização da casa
        parts += [ic_casa(318, 120), ic_checklist(76, 140),
                  mae(196, 132, s1, top, tilt=6, eyes="closed"),
                  bebe(250, 196, s1, Y, angle=110, length=100, eyes="open"),
                  braco("M132,312 Q182,262 282,266", s1)]
    elif num == "10":  # brincando cara a cara
        parts += [ic_blocos(318, 290), brilhos(pts=((90, 70), (330, 90), (200, 50))),
                  mae(126, 150, s2, top, tilt=-6, eyes="open"),
                  braco("M166,262 Q206,246 222,206", s2, 20),
                  ic_chocalho(232, 192, "#fff", Y),
                  bebe(296, 196, s2, W, angle=95, length=96, eyes="open", arms_up=True)]
    elif num == "11":  # bônus: celebração + calendário
        bg = "#5a1a7a"
        parts += [ic_calendario(96, 150, "#fff", "#ffd23f"),
                  brilhos("#ffd23f", ((330, 120), (120, 70), (340, 230), (60, 250))),
                  mae(180, 252, s1, "#ffe9f1", tilt=-10, eyes="up"),
                  bebe(262, 92, s1, "#ffd23f", angle=90, length=90, eyes="open", arms_up=True),
                  braco("M95,340 C66,240 150,150 236,150", s1, 20), braco("M265,340 C322,262 312,188 282,154", s1, 20)]
    else:  # 12 kit imprimível
        parts += [ic_checklist(318, 128), ic_calendario(80, 128, "#fff", Y),
                  mae(196, 138, s0, top, tilt=6, eyes="closed"),
                  bebe(144, 262, s0, W, angle=-8, length=114, eyes="closed"),
                  braco("M100,302 Q190,336 302,272", s0)]

    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">'
            f'<defs><clipPath id="f{num}"><circle cx="200" cy="200" r="196"/></clipPath>'
            f'<radialGradient id="g{num}" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".25"/>'
            f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>'
            f'<g clip-path="url(#f{num})"><rect width="400" height="400" fill="{bg}"/>'
            f'<rect width="400" height="400" fill="url(#g{num})"/>{"".join(parts)}</g></svg>')
