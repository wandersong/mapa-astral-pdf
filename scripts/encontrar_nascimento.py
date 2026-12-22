#!/usr/bin/env python3
"""
Deduz a data e a hora de nascimento a partir das posições lidas na imagem de um mapa astral.

Exemplo:
  python encontrar_nascimento.py \
      --obs "Sol=24.3 Vir; Lua=25 Vir; Mercúrio=17 Lib; Vênus=12 Vir; Marte=28 Esc; Júpiter=9 Esc; Saturno=21.5 Lib" \
      --asc "17 Sag" --lat -23.55 --lon -46.63 --fuso -3 --de 1930 --ate 2025

Dicas:
- Informe pelo menos Júpiter e Saturno (eles definem o ano). Urano, Netuno e Plutão ajudam muito.
- Use os graus mostrados no mapa (ex.: 24°20' = 24.33).
- --asc e --lat/--lon refinam a hora. Sem cidade, use a capital do país como aproximação e avise o usuário.
- Se o país tinha horário de verão naquela data, ajuste --fuso (ex.: -2 no horário de verão de Brasília).
"""
import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swisseph as swe  # noqa: E402

from astro_core import PLANETAS, MODERNOS, dist, fmt, lon_de  # noqa: E402

CORPOS = {**PLANETAS, **MODERNOS}
LENTOS = ["Plutão", "Netuno", "Urano", "Saturno", "Júpiter", "Marte"]


def parse_obs(txt):
    obs = {}
    for parte in txt.replace("\n", ";").split(";"):
        parte = parte.strip()
        if not parte:
            continue
        nome, val = parte.split("=")
        grau, signo = val.strip().split()
        nome = nome.strip()
        # aceita nomes sem acento
        for k in CORPOS:
            if k.lower().replace("ú", "u").replace("ê", "e").replace("ã", "a") == \
                    nome.lower().replace("ú", "u").replace("ê", "e").replace("ã", "a"):
                nome = k
        if nome not in CORPOS:
            raise SystemExit(f"Planeta não reconhecido: {nome}")
        obs[nome] = lon_de(grau.replace(",", "."), signo)
    return obs


def erro(jd, nomes, obs):
    return max(dist(swe.calc_ut(jd, CORPOS[n])[0][0], obs[n]) for n in nomes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--obs", required=True)
    ap.add_argument("--asc", help="Ascendente lido no mapa, ex.: '17 Sag'")
    ap.add_argument("--lat", type=float, default=-23.55)
    ap.add_argument("--lon", type=float, default=-46.63)
    ap.add_argument("--fuso", type=float, default=-3)
    ap.add_argument("--de", type=int, default=1920)
    ap.add_argument("--ate", type=int, default=2030)
    a = ap.parse_args()

    obs = parse_obs(a.obs)
    lentos = [n for n in LENTOS if n in obs]
    rapidos = [n for n in ("Sol", "Vênus", "Mercúrio") if n in obs]
    if not lentos and "Sol" not in obs:
        raise SystemExit("Informe ao menos Júpiter, Saturno e o Sol.")

    candidatos = []
    d = dt.date(a.de, 1, 1)
    fim = dt.date(a.ate, 12, 31)
    while d <= fim:
        jd = swe.julday(d.year, d.month, d.day, 12)
        if lentos and erro(jd, lentos, obs) > 3:
            d += dt.timedelta(days=1)
            continue
        if rapidos and erro(jd, rapidos, obs) > 2.5:
            d += dt.timedelta(days=1)
            continue
        candidatos.append(d)
        d += dt.timedelta(days=1)

    resultados = []
    asc_obs = lon_de(*a.asc.split()) if a.asc else None
    for d in candidatos:
        melhor = None
        for m in range(0, 24 * 60, 2):
            h = m / 60
            jd = swe.julday(d.year, d.month, d.day, h - a.fuso)
            e = 0.0
            if "Lua" in obs:
                e += dist(swe.calc_ut(jd, swe.MOON)[0][0], obs["Lua"])
            if asc_obs is not None:
                asc = swe.houses(jd, a.lat, a.lon, b"P")[1][0]
                e += dist(asc, asc_obs)
            for n in rapidos:
                e += dist(swe.calc_ut(jd, CORPOS[n])[0][0], obs[n]) * 0.5
            if melhor is None or e < melhor[0]:
                melhor = (e, h, jd)
        e, h, jd = melhor
        hh, mm = int(h), int(round((h - int(h)) * 60))
        if mm == 60:
            hh, mm = hh + 1, 0
        asc_calc = swe.houses(jd, a.lat, a.lon, b"P")[1][0]
        resultados.append({
            "data": d.strftime("%d/%m/%Y"), "hora_local": f"{hh:02d}:{mm:02d}", "erro_total": round(e, 2),
            "ascendente_calculado": fmt(asc_calc),
            "posicoes_calculadas": {n: fmt(swe.calc_ut(jd, CORPOS[n])[0][0]) for n in obs},
        })
    resultados.sort(key=lambda r: r["erro_total"])
    print(json.dumps({"observado": {n: fmt(v) for n, v in obs.items()},
                      "melhores_candidatos": resultados[:5]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
