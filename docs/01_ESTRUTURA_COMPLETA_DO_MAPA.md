# 01 — Estrutura completa do mapa (versão Premium, ~300 páginas)

Este é o **índice mestre** de tudo o que o mapa deve conter. Os planos Essencial e Completo são recortes
deste documento (ver a coluna "Plano"). Cada módulo tem um arquivo próprio em `docs/modulos/` com o
roteiro detalhado, as perguntas obrigatórias, os fatores astrológicos a cruzar e exemplos.

Legenda de planos: **E** = Essencial (~40 p.), **C** = Completo (~120 p.), **P** = Premium (~300 p.).

## Visão geral dos módulos

| # | Módulo | Páginas (P) | Plano | Arquivo de roteiro |
|---|---|---|---|---|
| 0 | Capa, aviso, sumário, como ler este mapa | 4 | E C P | `modulos/00_capa_e_abertura.md` |
| 1 | A tese do mapa | 3 a 5 | E C P | `modulos/01_tese_do_mapa.md` |
| 2 | As respostas às suas perguntas | 5 a 15 | C P (E: 1 pergunta) | `modulos/02_perguntas_do_cliente.md` |
| 3 | Os dados do mapa (técnico) | 4 a 6 | E C P | `modulos/03_dados_tecnicos.md` |
| 4 | Personalidade em profundidade | 15 a 25 | E C P | `modulos/04_personalidade.md` |
| 5 | Os 7 planetas, um a um | 40 a 50 | C (resumido) P | `modulos/05_planetas.md` |
| 6 | As 12 casas e seus regentes | 35 a 45 | C (resumido) P | `modulos/06_casas.md` |
| 7 | Os aspectos, um a um | 20 a 30 | P | `modulos/07_aspectos.md` |
| 8 | As Partes (lotes) | 15 a 20 | C (Fortuna e Espírito) P | `modulos/08_partes.md` |
| 9 | Amor e relacionamentos | 15 a 20 | E C P | `modulos/09_amor.md` |
| 10 | Carreira e propósito | 15 a 20 | E C P | `modulos/10_carreira.md` |
| 11 | Dinheiro e patrimônio | 8 a 12 | E C P | `modulos/11_dinheiro.md` |
| 12 | Família, casa e origens | 8 a 10 | C P | `modulos/12_familia.md` |
| 13 | Amizades, grupos e vida social | 5 a 8 | C P | `modulos/13_amizades.md` |
| 14 | Saúde e bem-estar pela tradição | 6 a 8 | C P | `modulos/14_saude.md` |
| 15 | Espiritualidade e sentido | 6 a 10 | C P | `modulos/15_espiritualidade.md` |
| 16 | Teste de precisão: o seu passado | 8 a 12 | C P | `modulos/16_teste_do_passado.md` |
| 17 | A linha do tempo da vida (firdárias) | 8 a 10 | C P | `modulos/17_linha_do_tempo.md` |
| 18 | Os próximos 2 anos, mês a mês | 15 a 20 | E (1 ano) C P | `modulos/18_previsoes_mes_a_mes.md` |
| 19 | Os próximos 10 anos, ano a ano | 30 a 40 | P | `modulos/19_previsoes_10_anos.md` |
| 20 | Revolução Solar | 10 a 15 | P | `modulos/20_revolucao_solar.md` |
| 21 | Como usar cada planeta a favor (guia prático) | 6 a 8 | C P | `modulos/21_guia_pratico.md` |
| 22 | Curiosidades: cores, pedras, dias, arcanos, história | 5 a 8 | C P | `modulos/22_curiosidades.md` |
| 23 | Entendendo o seu mapa (mini-curso) | 8 a 10 | C P | `modulos/23_entendendo.md` |
| 24 | O mapa explicado para uma criança de 10 anos | 3 a 4 | P | `modulos/24_versao_simples.md` |
| 25 | Glossário e nota final | 4 a 6 | E C P | `modulos/25_glossario_e_nota.md` |
| | **Total** | **~300** | | |

## Ordem de leitura pensada para o cliente

A ordem acima não é aleatória:

1. **Tese** primeiro: o cliente precisa sentir nas 3 primeiras páginas que o mapa é **dele**.
2. **Perguntas dele** logo em seguida: entrega o que ele mais quer antes do conteúdo técnico.
3. **Dados técnicos** curtos e depois **personalidade**: base para o resto.
4. **Biblioteca profunda** (planetas, casas, aspectos, Partes): para quem quer estudar.
5. **Áreas da vida**: amor, carreira, dinheiro, família, amigos, saúde, espiritualidade.
6. **Passado antes do futuro**: o teste de precisão gera confiança para as previsões.
7. **Tempo**: linha da vida, 2 anos mês a mês, 10 anos, Revolução Solar.
8. **Fechamento**: guia prático, curiosidades, mini-curso, versão simples, glossário.

## Regras de montagem que valem para todos os módulos

- Cada módulo começa numa página nova, com um parágrafo de abertura que diz **o que a pessoa vai
  encontrar ali** e **por que isso importa no mapa dela** (nunca um texto genérico sobre o tema).
- Cada afirmação traz o **porquê** astrológico (os fatores) na mesma frase ou entre parênteses.
- **Não repetir** a mesma conclusão em vários módulos. Se o tema já apareceu, remeter:
  "como vimos em Personalidade, …". (Foi a repetição que multiplicou o erro da Camila por cinco.)
- Equilíbrio: para cada desafio, mostrar o **recurso** do próprio mapa.
- Se a hora de nascimento for estimada, todo trecho que depende de casa ou Ascendente leva um aviso curto.
- Datas sempre por extenso: "março de 2027", "de fim de junho a setembro de 2027".
- Tabelas só quando ajudam a comparar; o corpo do texto é **corrido**, não listas de adjetivos.

## Dados de entrada que o sistema precisa coletar

| Dado | Obrigatório | Uso |
|---|---|---|
| Nome (ou apelido) | Sim | Capa e texto |
| Data de nascimento | Sim | Tudo |
| Hora de nascimento | Sim (com campo "não sei") | Ascendente, casas, Partes, profecções |
| Grau de certeza da hora | Sim | "certidão", "a família lembra", "aproximada", "não sei" |
| Cidade de nascimento | Sim | Coordenadas e fuso histórico |
| Gênero (opcional) | Não | Parte do Casamento (fórmulas diferem) e concordância do texto |
| Cidade onde mora hoje | Não | Revolução Solar relocada e astrocartografia |
| De 3 a 5 perguntas | Plano C e P | Módulo 2 |
| 3 eventos marcantes com ano (opcional) | Não | Teste do passado e retificação |
| Consentimento LGPD | Sim | Obrigatório |
| Declaração de autorização (se for mapa de outra pessoa) | Sim nesse caso | LGPD |

Se a hora for "não sei", gerar o mapa **sem casas, sem Ascendente e sem Partes** (mapa solar), explicar o
porquê e oferecer a retificação.
