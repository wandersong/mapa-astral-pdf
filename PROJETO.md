# PROJETO — MicroSaaS de Mapa Astral Premium (astrologia tradicional)

## 1. A ideia em uma frase

Um mapa astral **premium, individual e cruzado**, pela astrologia tradicional, que responde às perguntas
da própria pessoa e mostra **quando** as coisas tendem a acontecer, em vez de um catálogo de textos por
posição como os sites gratuitos.

## 2. O problema que resolve

- Os mapas gratuitos e os mais conhecidos (Astrolink, Personare, Astro.com) entregam **textos soltos por
  posição** ("Sol em Gêmeos é…", "Lua em Libra é…") e **listas de adjetivos**. Servem para muita gente.
- Uma pessoa que leu nosso PDF antigo disse que ele "lembrava o Astrolink". Motivo: a estrutura era a mesma
  (qualidades / defeitos / planeta na casa X). **A estrutura precisa mudar, não só a quantidade.**

## 3. Diferenciais obrigatórios (o que nenhum gratuito faz)

1. **Tese do mapa**: abertura com a ideia central que só aquele mapa tem, incluindo suas contradições.
2. **Síntese cruzada**: cada conclusão cita de 2 a 3 fatores do mapa ("por quê").
3. **Astrologia tradicional**: seita, dignidades, regentes, Partes, profecções, firdárias, casas por signo inteiro.
4. **Tempo**: linha do tempo de 10 anos, meses favoráveis e de cautela, o ano de cada área da vida.
5. **Teste de precisão no passado**: anos marcantes da vida da pessoa antes de falar do futuro.
   Base para retificação de horário (produto extra).
6. **Perguntas do cliente**: no pedido, a pessoa escreve de 3 a 5 perguntas; o PDF responde cada uma.
7. **Selo de qualidade**: "leitura cruzada, não automática" (ver `docs/02_REGRAS_DE_QUALIDADE.md`).
8. **Continuidade**: atualização anual no aniversário (receita recorrente) e chat com o próprio mapa.
9. **Experiência premium**: design bonito, resumo em áudio, versão "explicada para uma criança de 10 anos".

## 4. Oferta sugerida (validar com o mercado)

| Produto | Conteúdo | Preço sugerido |
|---|---|---|
| Mapa Essencial | Tese, personalidade, amor, carreira, dinheiro, ano atual (~40 páginas) | R$ 47 a 67 |
| Mapa Completo | Tudo do Essencial + todos os módulos de vida + 2 anos de previsão + teste do passado + perguntas (~120 páginas) | R$ 97 a 147 |
| Mapa Premium | Tudo + 10 anos de previsão + Revolução Solar + biblioteca completa de planetas, casas e aspectos (~300 páginas) | R$ 197 a 297 |
| Atualização anual | Novo ano de profecção, trânsitos e Revolução Solar no aniversário | R$ 39 a 59 por ano |
| Sinastria / Amizade / Sociedade | Comparação entre dois mapas + mapa composto | R$ 67 a 127 |
| Retificação de horário | Ajuste da hora por eventos da vida | R$ 97+ |

Referência de preço da concorrência (dez/2026): Astrolink Premium R$ 19,90 por mês (R$ 11,90 no plano de
6 meses); Guia do Ano 2027 R$ 89,90; Mapa de Carreira R$ 69,90. Detalhes em `docs/05_CONCORRENCIA_ASTROLINK.md`.

**Como vender**: prometer **profundidade, método e personalização**, nunca "acerto garantido".

## 5. Roadmap

### Fase 0: fundação (antes de qualquer tela)
- [ ] Confirmar a licença do Swiss Ephemeris (ver item 7).
- [ ] Formulário de nascimento com **cidade** (geocodificação) e **fuso histórico** (horário de verão).
- [ ] Reescrever o formato do PDF: tese, texto corrido, perguntas respondidas (sem listas de adjetivos).

### Fase 1: MVP (Mapa Completo)
- [ ] Biblioteca núcleo (~600 textos): Ascendente, planeta em signo (com seita), planeta em casa,
      regentes das casas, aspectos. Ver `docs/03_BIBLIOTECA_DE_TEXTOS.md`.
- [ ] Motor de síntese com IA + checagem automática das regras de qualidade.
- [ ] Geração de PDF por módulos.
- [ ] Checkout (Pix e cartão), entrega por e-mail e área do cliente.
- [ ] Revisão humana por amostragem nos primeiros 50 mapas.

### Fase 2: Premium
- [ ] Biblioteca completa (~2.000 textos), previsões de 10 anos, Revolução Solar, Partes extras.
- [ ] Teste de precisão e retificação.
- [ ] Sinastria, amizade, sociedade e mapa composto.

### Fase 3: recorrência
- [ ] Atualização anual automática no aniversário.
- [ ] Chat com o próprio mapa.
- [ ] Resumo em áudio.

## 6. Métricas para acompanhar
- Conversão do formulário para compra.
- Taxa de "isso bateu" no teste de precisão (pergunta opcional ao cliente).
- Reclamações por tipo (erro de cálculo, texto genérico, traço que não bateu).
- Custo de IA por mapa e margem por produto.

## 7. Pendências legais e de risco (resolver antes de lançar)

- **Swiss Ephemeris / pyswisseph**: licença **AGPL** ou **licença comercial** da Astrodienst. Um SaaS de
  código fechado provavelmente precisa da licença comercial. **Confirmar no site da Astrodienst.**
- **LGPD**: data, hora, local de nascimento + nome são dados pessoais. Precisa de política de privacidade,
  termos de uso, consentimento explícito, prazo de retenção e opção de exclusão. Atenção quando alguém pede
  o mapa **de outra pessoa**: exigir declaração de que tem autorização dela.
- **Avisos obrigatórios** no site e no PDF: entretenimento e autoconhecimento; não substitui orientação
  médica, psicológica, jurídica ou financeira.
- **Código de Defesa do Consumidor**: direito de arrependimento de 7 dias para compras online.
- **Conteúdo sensível**: nunca prever morte, doenças graves ou datas de tragédias. Em temas de crise
  emocional, indicar o CVV (188).
- **Imagens de famosos**: não usar fotos de pessoas públicas no produto ou no marketing sem autorização.
