"""
Núcleo de cálculo do mapa astral pela astrologia tradicional.

Requer: pip install pyswisseph
Usa as efemérides Moshier embutidas no pyswisseph (não precisa de arquivos extras).
"""
import datetime as _dt
import unicodedata

import swisseph as swe

# ----------------------------------------------------------------------------
# Tabelas básicas
# ----------------------------------------------------------------------------
SIGNOS = ["Áries", "Touro", "Gêmeos", "Câncer", "Leão", "Virgem",
          "Libra", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"]

PLANETAS = {
    "Sol": swe.SUN, "Lua": swe.MOON, "Mercúrio": swe.MERCURY, "Vênus": swe.VENUS,
    "Marte": swe.MARS, "Júpiter": swe.JUPITER, "Saturno": swe.SATURN,
}
MODERNOS = {"Urano": swe.URANUS, "Netuno": swe.NEPTUNE, "Plutão": swe.PLUTO}
CLASSICOS = list(PLANETAS.keys())

# Regentes por domicílio (índice do signo -> planeta)
DOMICILIO = ["Marte", "Vênus", "Mercúrio", "Lua", "Sol", "Mercúrio",
             "Vênus", "Marte", "Júpiter", "Saturno", "Saturno", "Júpiter"]
EXALTACAO = {"Sol": 0, "Lua": 1, "Mercúrio": 5, "Vênus": 11, "Marte": 9, "Júpiter": 3, "Saturno": 6}

# Triplicidades doroteanas: (diurno, noturno, participante)
TRIPLICIDADE = {
    "fogo": ("Sol", "Júpiter", "Saturno"),
    "terra": ("Vênus", "Lua", "Marte"),
    "ar": ("Saturno", "Mercúrio", "Júpiter"),
    "água": ("Vênus", "Marte", "Lua"),
}
ELEMENTO = ["fogo", "terra", "ar", "água"] * 3

# Termos egípcios: para cada signo, lista de (grau_final, planeta)
TERMOS = [
    [(6, "Júpiter"), (12, "Vênus"), (20, "Mercúrio"), (25, "Marte"), (30, "Saturno")],
    [(8, "Vênus"), (14, "Mercúrio"), (22, "Júpiter"), (27, "Saturno"), (30, "Marte")],
    [(6, "Mercúrio"), (12, "Júpiter"), (17, "Vênus"), (24, "Marte"), (30, "Saturno")],
    [(7, "Marte"), (13, "Vênus"), (19, "Mercúrio"), (26, "Júpiter"), (30, "Saturno")],
    [(6, "Júpiter"), (11, "Vênus"), (18, "Saturno"), (24, "Mercúrio"), (30, "Marte")],
    [(7, "Mercúrio"), (17, "Vênus"), (21, "Júpiter"), (28, "Marte"), (30, "Saturno")],
    [(6, "Saturno"), (14, "Mercúrio"), (21, "Júpiter"), (28, "Vênus"), (30, "Marte")],
    [(7, "Marte"), (11, "Vênus"), (19, "Mercúrio"), (24, "Júpiter"), (30, "Saturno")],
    [(12, "Júpiter"), (17, "Vênus"), (21, "Mercúrio"), (26, "Saturno"), (30, "Marte")],
    [(7, "Mercúrio"), (14, "Júpiter"), (22, "Vênus"), (26, "Saturno"), (30, "Marte")],
    [(7, "Mercúrio"), (13, "Vênus"), (20, "Júpiter"), (25, "Marte"), (30, "Saturno")],
    [(12, "Vênus"), (16, "Júpiter"), (19, "Mercúrio"), (28, "Marte"), (30, "Saturno")],
]

DIURNOS = {"Sol", "Júpiter", "Saturno"}
NOTURNOS = {"Lua", "Vênus", "Marte"}

ASPECTOS = {0: ("conjunção", 8), 60: ("sextil", 5), 90: ("quadratura", 7),
            120: ("trígono", 7), 180: ("oposição", 8)}

# Naturezas para o cálculo do temperamento
NATUREZA_PLANETA = {"Sol": ("quente", "seco"), "Lua": ("frio", "úmido"), "Mercúrio": ("frio", "seco"),
                    "Vênus": ("quente", "úmido"), "Marte": ("quente", "seco"),
                    "Júpiter": ("quente", "úmido"), "Saturno": ("frio", "seco")}
NATUREZA_ELEMENTO = {"fogo": ("quente", "seco"), "terra": ("frio", "seco"),
                     "ar": ("quente", "úmido"), "água": ("frio", "úmido")}

ORDEM_CALDAICA = ["Saturno", "Júpiter", "Marte", "Sol", "Vênus", "Mercúrio", "Lua"]
FIRDARIA_DIURNA = [("Sol", 10), ("Vênus", 8), ("Mercúrio", 13), ("Lua", 9), ("Saturno", 11),
                   ("Júpiter", 12), ("Marte", 7), ("Nodo Norte", 3), ("Nodo Sul", 2)]
FIRDARIA_NOTURNA = [("Lua", 9), ("Saturno", 11), ("Júpiter", 12), ("Marte", 7), ("Sol", 10),
                    ("Vênus", 8), ("Mercúrio", 13), ("Nodo Norte", 3), ("Nodo Sul", 2)]


# ----------------------------------------------------------------------------
# Utilidades
# ----------------------------------------------------------------------------
def _norm(txt):
    txt = unicodedata.normalize("NFKD", txt).encode("ascii", "ignore").decode().lower().strip()
    return txt


_SIGNO_ALIAS = {}
for i, s in enumerate(SIGNOS):
    _SIGNO_ALIAS[_norm(s)[:3]] = i
for i, s in enumerate(["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio",
                       "sagittarius", "capricorn", "aquarius", "pisces"]):
    _SIGNO_ALIAS[s[:3]] = i
_SIGNO_ALIAS.update({"tau": 1, "sco": 7, "pis": 11, "leo": 4})


def signo_index(nome):
    """Aceita nomes em português ou inglês, completos ou abreviados (ex.: 'Vir', 'Escorpião', 'sco')."""
    k = _norm(nome)[:3]
    if k not in _SIGNO_ALIAS:
        raise ValueError(f"Signo não reconhecido: {nome}")
    return _SIGNO_ALIAS[k]


def lon_de(grau, signo):
    return signo_index(signo) * 30 + float(grau)


def fmt(lon):
    lon %= 360
    s = int(lon // 30)
    d = lon - s * 30
    g = int(d)
    m = int(round((d - g) * 60))
    if m == 60:
        g, m = g + 1, 0
    return f"{g}°{m:02d}' {SIGNOS[s]}"


def dist(a, b):
    return abs((a - b + 180) % 360 - 180)


def jd_utc(ano, mes, dia, hora_local, fuso):
    """hora_local em horas decimais; fuso em horas (ex.: -3 para Brasília)."""
    return swe.julday(ano, mes, dia, hora_local - fuso)


def posicao(jd, corpo):
    x = swe.calc_ut(jd, corpo)[0]
    return x[0], x[3] < 0


# ----------------------------------------------------------------------------
# Dignidades
# ----------------------------------------------------------------------------
def dignidades(planeta, lon, diurno):
    s = int(lon // 30)
    grau = lon - s * 30
    d = []
    if DOMICILIO[s] == planeta:
        d.append("domicílio")
    if EXALTACAO.get(planeta) == s:
        d.append("exaltação")
    if DOMICILIO[(s + 6) % 12] == planeta:
        d.append("exílio")
    if EXALTACAO.get(planeta) is not None and (EXALTACAO[planeta] + 6) % 12 == s:
        d.append("queda")
    tri = TRIPLICIDADE[ELEMENTO[s]]
    if planeta == (tri[0] if diurno else tri[1]):
        d.append("triplicidade")
    for fim, p in TERMOS[s]:
        if grau < fim:
            if p == planeta:
                d.append("termo")
            break
    essenciais = {"domicílio", "exaltação", "triplicidade", "termo"}
    if not essenciais.intersection(d):
        d.append("peregrino")
    return d


# ----------------------------------------------------------------------------
# Mapa natal
# ----------------------------------------------------------------------------
def mapa_natal(ano, mes, dia, hora, minuto, fuso, lat, lon, sexo=None):
    hora_dec = hora + minuto / 60
    jd = jd_utc(ano, mes, dia, hora_dec, fuso)
    cusp, ang = swe.houses(jd, lat, lon, b"P")
    asc, mc = ang[0], ang[1]
    asc_sig = int(asc // 30)

    pos = {}
    for n, c in {**PLANETAS, **MODERNOS}.items():
        l, r = posicao(jd, c)
        pos[n] = {"lon": l, "retro": r}
    no = swe.calc_ut(jd, swe.MEAN_NODE)[0][0]
    pos["Nodo Norte"] = {"lon": no, "retro": True}
    pos["Nodo Sul"] = {"lon": (no + 180) % 360, "retro": True}

    sol, lua = pos["Sol"]["lon"], pos["Lua"]["lon"]
    diurno = ((sol - asc) % 360) >= 180

    def casa(l):
        return (int(l // 30) - asc_sig) % 12 + 1

    luz = "Sol" if diurno else "Lua"
    ben, mal = ("Júpiter", "Saturno") if diurno else ("Vênus", "Marte")
    ben_c, mal_c = ("Vênus", "Marte") if diurno else ("Júpiter", "Saturno")
    papeis = {luz: "luz da seita", ben: "benéfico da seita", mal: "maléfico da seita",
              ben_c: "benéfico fora de seita", mal_c: "maléfico fora de seita"}

    planetas = {}
    for n in CLASSICOS + list(MODERNOS) + ["Nodo Norte", "Nodo Sul"]:
        l = pos[n]["lon"]
        p = {"posicao": fmt(l), "lon": round(l, 4), "signo": SIGNOS[int(l // 30)],
             "casa": casa(l), "retrogrado": pos[n]["retro"] and n not in ("Nodo Norte", "Nodo Sul")}
        if n in CLASSICOS:
            p["dignidades"] = dignidades(n, l, diurno)
            p["papel_na_seita"] = papeis.get(n, "")
            p["angular"] = casa(l) in (1, 4, 7, 10)
            p["sob_os_raios"] = n not in ("Sol",) and dist(l, sol) < 15
            p["combusto"] = n not in ("Sol",) and dist(l, sol) < 8.5
        planetas[n] = p

    if diurno:
        fortuna = (asc + lua - sol) % 360
        espirito = (asc + sol - lua) % 360
    else:
        fortuna = (asc + sol - lua) % 360
        espirito = (asc + lua - sol) % 360
    ven, sat = pos["Vênus"]["lon"], pos["Saturno"]["lon"]
    casamento_h = (asc + ven - sat) % 360
    casamento_m = (asc + sat - ven) % 360

    partes = {"Parte da Fortuna": fortuna, "Parte do Espírito": espirito,
              "Parte do Casamento (fórmula masculina)": casamento_h,
              "Parte do Casamento (fórmula feminina)": casamento_m}
    partes = {k: {"posicao": fmt(v), "lon": round(v, 4), "casa": casa(v),
                  "regente": DOMICILIO[int(v // 30)]} for k, v in partes.items()}

    # Aspectos entre planetas clássicos e ângulos
    pontos = {n: pos[n]["lon"] for n in CLASSICOS}
    pontos["Ascendente"] = asc
    pontos["Meio do Céu"] = mc
    nomes = list(pontos)
    aspectos = []
    for i in range(len(nomes)):
        for j in range(i + 1, len(nomes)):
            a, b = nomes[i], nomes[j]
            d = dist(pontos[a], pontos[b])
            for ang_, (nm, orbe) in ASPECTOS.items():
                if abs(d - ang_) <= orbe:
                    aspectos.append({"entre": [a, b], "aspecto": nm, "orbe": round(abs(d - ang_), 1)})
    aspectos.sort(key=lambda x: x["orbe"])

    elong = (lua - sol) % 360
    if elong < 15:
        fase = "Lua Nova (sob os raios do Sol), crescente"
    elif elong < 90:
        fase = "crescente (1º quarto)"
    elif elong < 180:
        fase = "crescente gibosa (2º quarto)"
    elif elong < 270:
        fase = "minguante (3º quarto)"
    elif elong < 345:
        fase = "minguante (4º quarto)"
    else:
        fase = "balsâmica, perto da Lua Nova"

    regente_asc = DOMICILIO[asc_sig]
    temperamento = calcula_temperamento(asc, regente_asc, pos, sol, lua, casa)

    mapa = {
        "nascimento": {"data": f"{dia:02d}/{mes:02d}/{ano}", "hora_local": f"{hora:02d}:{minuto:02d}",
                       "fuso": fuso, "lat": lat, "lon": lon, "ano": ano, "mes": mes, "dia": dia,
                       "jd_ut": jd},
        "seita": "diurno" if diurno else "noturno",
        "ascendente": {"posicao": fmt(asc), "lon": round(asc, 4), "signo": SIGNOS[asc_sig],
                       "regente": regente_asc},
        "meio_do_ceu": {"posicao": fmt(mc), "lon": round(mc, 4), "casa_signo_inteiro": casa(mc),
                        "regente": DOMICILIO[int(mc // 30)]},
        "casas_signo_inteiro": {i + 1: SIGNOS[(asc_sig + i) % 12] for i in range(12)},
        "regentes_das_casas": {i + 1: DOMICILIO[(asc_sig + i) % 12] for i in range(12)},
        "cuspides_placidus": [fmt(c) for c in cusp[:12]],
        "planetas": planetas,
        "partes": partes,
        "aspectos": aspectos,
        "fase_da_lua": {"elongacao": round(elong, 1), "descricao": fase},
        "temperamento": temperamento,
    }
    return mapa


def calcula_temperamento(asc, regente_asc, pos, sol, lua, casa):
    fatores = []
    asc_sig = int(asc // 30)
    fatores.append(("signo do Ascendente", NATUREZA_ELEMENTO[ELEMENTO[asc_sig]]))
    fatores.append(("regente do Ascendente", NATUREZA_PLANETA[regente_asc]))
    reg_sig = int(pos[regente_asc]["lon"] // 30)
    fatores.append(("signo do regente do Ascendente", NATUREZA_ELEMENTO[ELEMENTO[reg_sig]]))
    for n in CLASSICOS:
        if casa(pos[n]["lon"]) == 1 and n != regente_asc:
            fatores.append((f"{n} na Casa 1", NATUREZA_PLANETA[n]))
    fatores.append(("signo da Lua", NATUREZA_ELEMENTO[ELEMENTO[int(lua // 30)]]))
    elong = (lua - sol) % 360
    fase = [("quente", "úmido"), ("quente", "seco"), ("frio", "seco"), ("frio", "úmido")][int(elong // 90)]
    fatores.append(("fase da Lua", fase))
    est = [("quente", "úmido")] * 3 + [("quente", "seco")] * 3 + [("frio", "seco")] * 3 + [("frio", "úmido")] * 3
    fatores.append(("estação do Sol", est[int(sol // 30)]))
    cont = {"quente": 0, "frio": 0, "úmido": 0, "seco": 0}
    for _, (a, b) in fatores:
        cont[a] += 1
        cont[b] += 1
    t = "quente" if cont["quente"] >= cont["frio"] else "frio"
    u = "úmido" if cont["úmido"] >= cont["seco"] else "seco"
    nome = {("quente", "úmido"): "sanguíneo", ("quente", "seco"): "colérico",
            ("frio", "seco"): "melancólico", ("frio", "úmido"): "fleumático"}
    principal = nome[(t, u)]
    # segundo temperamento: troca a qualidade mais equilibrada
    if abs(cont["quente"] - cont["frio"]) <= abs(cont["úmido"] - cont["seco"]):
        seg = nome[("frio" if t == "quente" else "quente", u)]
    else:
        seg = nome[(t, "seco" if u == "úmido" else "úmido")]
    return {"principal": principal, "secundario": seg, "contagem": cont,
            "fatores": [f"{n}: {a} e {b}" for n, (a, b) in fatores]}


# ----------------------------------------------------------------------------
# Regentes de tempo
# ----------------------------------------------------------------------------
def profeccoes(mapa, ano_inicial, anos=11):
    n = mapa["nascimento"]
    asc_sig = signo_index(mapa["ascendente"]["signo"])
    out = []
    for k in range(anos):
        ano = ano_inicial + k
        idade = ano - n["ano"]
        casa = idade % 12 + 1
        sig = (asc_sig + idade % 12) % 12
        out.append({"inicio": f"{n['dia']:02d}/{n['mes']:02d}/{ano}",
                    "fim": f"{n['dia']:02d}/{n['mes']:02d}/{ano + 1}",
                    "idade": idade, "casa": casa, "signo": SIGNOS[sig], "regente_do_ano": DOMICILIO[sig]})
    return out


def _soma_anos(data, anos):
    return data + _dt.timedelta(days=anos * 365.2425)


def firdarias(mapa, ate_idade=80):
    n = mapa["nascimento"]
    nasc = _dt.date(n["ano"], n["mes"], n["dia"])
    ordem = FIRDARIA_DIURNA if mapa["seita"] == "diurno" else FIRDARIA_NOTURNA
    out, inicio, idade, k = [], nasc, 0, 0
    while idade < ate_idade:
        planeta, dur = ordem[k % len(ordem)]
        fim = _soma_anos(inicio, dur)
        per = {"regente": planeta, "inicio": inicio.strftime("%m/%Y"), "fim": fim.strftime("%m/%Y"),
               "idade": f"{idade}–{idade + dur}", "subperiodos": []}
        if planeta in ORDEM_CALDAICA:
            i0 = ORDEM_CALDAICA.index(planeta)
            sub = dur / 7
            for j in range(7):
                s_ini = _soma_anos(inicio, sub * j)
                s_fim = _soma_anos(inicio, sub * (j + 1))
                per["subperiodos"].append({"regente": f"{planeta} / {ORDEM_CALDAICA[(i0 + j) % 7]}",
                                           "inicio": s_ini.strftime("%m/%Y"), "fim": s_fim.strftime("%m/%Y")})
        out.append(per)
        inicio, idade, k = fim, idade + dur, k + 1
    return out


def transitos(mapa, ano_ini, ano_fim, lentos=("Saturno", "Júpiter"), orbe=1.0, incluir_sextil=False):
    alvo = {n: mapa["planetas"][n]["lon"] for n in CLASSICOS}
    alvo["Ascendente"] = mapa["ascendente"]["lon"]
    alvo["Meio do Céu"] = mapa["meio_do_ceu"]["lon"]
    alvo["Parte da Fortuna"] = mapa["partes"]["Parte da Fortuna"]["lon"]
    asp = {0: "conjunção", 90: "quadratura", 120: "trígono", 180: "oposição"}
    if incluir_sextil:
        asp[60] = "sextil"
    eventos, ultimo = [], {}
    d = _dt.date(ano_ini, 1, 1)
    fim = _dt.date(ano_fim, 12, 31)
    while d <= fim:
        jd = swe.julday(d.year, d.month, d.day, 12)
        for t in lentos:
            l, r = posicao(jd, PLANETAS[t])
            for n, nl in alvo.items():
                dd = dist(l, nl)
                for a, an in asp.items():
                    if abs(dd - a) <= orbe:
                        k = (t, n, an)
                        if k not in ultimo or (d - ultimo[k]).days > 40:
                            eventos.append({"data": d.strftime("%d/%m/%Y"), "transito": t, "aspecto": an,
                                            "ponto_natal": n, "posicao_transito": fmt(l), "retrogrado": r})
                        ultimo[k] = d
        d += _dt.timedelta(days=2)
    return eventos


# ----------------------------------------------------------------------------
# Numerologia do tarô (arcano pessoal)
# ----------------------------------------------------------------------------
ARCANOS = ["O Louco", "O Mago", "A Papisa", "A Imperatriz", "O Imperador", "O Papa", "Os Enamorados",
           "O Carro", "A Justiça", "O Eremita", "A Roda da Fortuna", "A Força", "O Pendurado",
           "A Morte", "A Temperança", "O Diabo", "A Torre", "A Estrela", "A Lua", "O Sol",
           "O Julgamento", "O Mundo", "O Louco"]


def _reduz(n):
    while n > 22:
        n = sum(int(c) for c in str(n))
    return n


def arcano(dia, mes, ano):
    """Soma de todos os dígitos de dia, mês e ano, reduzida até 22 (numeração de Marselha)."""
    n = sum(int(c) for c in f"{dia:02d}{mes:02d}{ano}")
    n = _reduz(n)
    return {"numero": n, "nome": ARCANOS[n]}
