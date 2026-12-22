#!/usr/bin/env python3
"""
Calcula todos os dados técnicos de um mapa (natal, regentes de tempo, trânsitos e arcanos)
e salva em JSON, para servir de base à interpretação.

Exemplo:
  python calcular_mapa.py --data 17/09/1982 --hora 10:45 --fuso -3 --lat -23.55 --lon -46.63 \
      --passado 2010 --ate 2030 --saida dados_mapa.json
"""
import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from astro_core import arcano, firdarias, mapa_natal, profeccoes, transitos  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="dd/mm/aaaa")
    ap.add_argument("--hora", required=True, help="hh:mm (hora local)")
    ap.add_argument("--fuso", type=float, default=-3, help="ex.: -3 (Brasília), -2 (horário de verão)")
    ap.add_argument("--lat", type=float, default=-23.55)
    ap.add_argument("--lon", type=float, default=-46.63)
    ap.add_argument("--passado", type=int, help="ano inicial dos trânsitos (para o teste de precisão)")
    ap.add_argument("--ate", type=int, help="ano final dos trânsitos (padrão: ano atual + 4)")
    ap.add_argument("--saida", default="dados_mapa.json")
    a = ap.parse_args()

    dia, mes, ano = map(int, a.data.split("/"))
    hora, minuto = map(int, a.hora.split(":"))
    hoje = dt.date.today()
    mapa = mapa_natal(ano, mes, dia, hora, minuto, a.fuso, a.lat, a.lon)

    ano_ini = a.passado or hoje.year - 10
    ano_fim = a.ate or hoje.year + 4
    mapa["profeccoes"] = profeccoes(mapa, hoje.year - 1, anos=12)
    mapa["firdarias"] = firdarias(mapa)
    mapa["transitos"] = transitos(mapa, ano_ini, ano_fim)
    mapa["arcanos"] = {
        "vida": arcano(dia, mes, ano),
        **{f"ano_{y}": arcano(dia, mes, y) for y in range(hoje.year, hoje.year + 3)},
    }

    with open(a.saida, "w", encoding="utf-8") as f:
        json.dump(mapa, f, ensure_ascii=False, indent=2)

    # Resumo legível no terminal
    print(f"Mapa {mapa['seita']} · Ascendente {mapa['ascendente']['posicao']} (regente {mapa['ascendente']['regente']})"
          f" · Meio do Céu {mapa['meio_do_ceu']['posicao']}")
    for n, p in mapa["planetas"].items():
        extra = ""
        if "dignidades" in p:
            extra = f" · {', '.join(p['dignidades'])}" + (f" · {p['papel_na_seita']}" if p["papel_na_seita"] else "")
        print(f"  {n:<11} {p['posicao']:<18} Casa {p['casa']:<2}{' R' if p['retrogrado'] else ''}{extra}")
    for k, v in mapa["partes"].items():
        print(f"  {k}: {v['posicao']} (Casa {v['casa']})")
    print(f"  Temperamento: {mapa['temperamento']['principal']} / {mapa['temperamento']['secundario']}")
    print(f"  Fase da Lua: {mapa['fase_da_lua']['descricao']}")
    print(f"Dados completos salvos em {a.saida} ({len(mapa['transitos'])} trânsitos de {ano_ini} a {ano_fim}).")


if __name__ == "__main__":
    main()
