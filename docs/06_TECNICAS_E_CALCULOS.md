# 06 — Técnicas e cálculos

Referência técnica para o motor. Tudo já implementado em `scripts/astro_core.py`, exceto onde indicado.

## 1. Efemérides
- Biblioteca: **Swiss Ephemeris** (pyswisseph). Arquivos `.se1` para máxima precisão; Moshier embutido como fallback.
- **Licença**: AGPL ou comercial (Astrodienst). Ver `PROJETO.md` §7.

## 2. Tempo e lugar (fonte de erros reais!)
- Converter hora local → UT com **banco de fusos históricos** (IANA tzdata, ex.: `zoneinfo`/`pytz`), usando
  a cidade, nunca um fuso fixo.
- **Horário de verão brasileiro** variou por ano e por estado (1985–2019). Ex.: dezembro de 1992 no Sudeste
  era UTC−2. Estados do Norte e parte do Nordeste não adotavam.
- Geocodificação: lat/lon da cidade (ex.: base do IBGE para municípios brasileiros + GeoNames para o exterior).
- Teste unitário obrigatório com casos conhecidos.

## 3. Casas
- **Signo inteiro** (padrão do produto). Calcular também Placidus para comparação e para o MC.
- MC pode cair na 9ª, 10ª ou 11ª casa por signo inteiro: informar em qual.

## 4. Seita
`diurno = ((lon_sol − lon_asc) mod 360) ≥ 180` (Sol acima do horizonte).
- Diurno: luz da seita = Sol; benéfico = Júpiter; maléfico = Saturno. Fora de seita: Vênus, Marte.
- Noturno: luz da seita = Lua; benéfico = Vênus; maléfico = Marte. Fora de seita: Júpiter, Saturno.
- Mercúrio: diurno se oriental (nasce antes do Sol), noturno se ocidental.

## 5. Dignidades essenciais
- Domicílio, exaltação, triplicidade (doroteana: regente diurno, noturno, participante), termos
  (egípcios), faces (caldaicas). Exílio e queda.
- Pontuação (opcional, estilo Lilly): domicílio 5, exaltação 4, triplicidade 3, termo 2, face 1; exílio −5, queda −4; peregrino −5.

## 6. Condições acidentais
Angularidade (signo inteiro e por grau), retrogradação, sob os raios (≤ 15° do Sol), combusto (≤ 8°30'),
cazimi (≤ 17'), velocidade, oriental/ocidental, fase da Lua, aspectos dos benéficos/maléficos, recepção.

## 7. Aspectos
Ptolomaicos; orbes fixos (8/8/7/7/5) ou moieties por planeta (Sol 15, Lua 12, Mercúrio 7, Vênus 7, Marte 8,
Júpiter 9, Saturno 9: soma das metades). Aplicativo/separativo; superioridade (décima casa).

## 8. Partes
Ver tabela no módulo 08. Inverter fórmula em mapas noturnos quando aplicável.

## 9. Profecções anuais
`casa_do_ano = (idade mod 12) + 1`. Senhor do ano = regente do signo dessa casa. Mudança no aniversário.
Profecções mensais (opcional): avança um signo por mês a partir do signo do ano.

## 10. Firdárias
Ver módulo 17. Atenção: há variações para a posição dos Nodos no mapa noturno; documentar a escolha.

## 11. Trânsitos
- Saturno e Júpiter aos pontos natais, orbe 1°, varredura diária, agrupando passagens com intervalo
  < 40 dias. Registrar todas as passagens (direta, retrógrada, direta).
- Eclipses sobre luzes e ângulos (orbe 3°).
- Nodos sobre planetas (orbe 1°).

## 12. Revolução Solar
Momento em que o Sol transita o grau natal exato; calcular por busca binária no tempo.

## 13. Temperamento (contagem)
Ascendente e seu regente, Lua (signo e fase), Sol (estação), regente da natividade. Cada fator soma
quente/frio e úmido/seco; o par dominante define o temperamento.

## 14. Arcanos (não astrológico)
Soma dos dígitos de dd/mm/aaaa; reduzir somando os dígitos enquanto > 22; 22 = O Louco (Marselha).

## 15. Dedução de data a partir de imagem (skill original)
`encontrar_nascimento.py`: busca diária pelas posições lentas e rápidas, depois por passos de 2 minutos
para ajustar Lua e Ascendente. No SaaS, usar só como último recurso; preferir dados informados.
