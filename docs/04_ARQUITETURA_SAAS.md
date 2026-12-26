# 04 — Arquitetura proposta do microSaaS

Sugestão inicial; adaptar à stack que o dono preferir. (Ele já usa Cloudflare.)

## 1. Fluxo do cliente
1. Landing page → escolhe o plano.
2. Formulário: nome, data, hora + grau de certeza, cidade (autocomplete), perguntas, eventos marcantes
   opcionais, consentimento LGPD.
3. **Pré-visualização grátis**: tese em 1 parágrafo + 3 anos do passado (isca e teste de precisão).
4. Checkout (Pix e cartão).
5. Geração assíncrona (fila) → e-mail com link do PDF + área do cliente.
6. Pós-venda: avaliação "isso bateu?", oferta de atualização anual, sinastria, retificação.

## 2. Componentes
| Componente | Função | Sugestão |
|---|---|---|
| Front-end | Landing, formulário, área do cliente | Next.js / Astro em Cloudflare Pages |
| API | Pedidos, pagamentos, status | Cloudflare Workers ou FastAPI |
| Motor de cálculo | Efemérides, técnicas | **Python** (pyswisseph) num serviço próprio (container) — Workers não rodam C nativo do Swiss Ephemeris |
| Biblioteca de textos | JSON versionado | Git + banco (D1/Postgres) para consulta |
| Motor de síntese | Escolhe peças e escreve | API do Claude, com prompts por módulo |
| Checagem de qualidade | Regras automáticas | Python (regex, listas, dedup semântico) + segunda chamada de IA revisora |
| Gerador de PDF | Layout premium | reportlab (já existe) ou HTML→PDF (WeasyPrint/Playwright) para design mais rico |
| Armazenamento | PDFs | R2 (Cloudflare) com link assinado e expiração |
| Fila | Geração assíncrona | Cloudflare Queues / Celery |
| Pagamento | Pix, cartão | Mercado Pago, Stripe, Asaas |
| E-mail | Entrega | Resend / SES |

## 3. Pipeline de geração (por pedido)
```
dados → validar → geocodificar + fuso histórico → calcular (JSON técnico)
      → selecionar peças da biblioteca por módulo
      → síntese por módulo (IA) com fatos do JSON como única fonte de verdade
      → checagem automática (regras A, B, C) → reescrita se falhar
      → revisão cruzada entre módulos (dedup, coerência)
      → montar PDF → armazenar → entregar
```

## 4. Princípios do motor de síntese
- O JSON técnico é a **fonte única de verdade**: a IA nunca calcula posições nem datas.
- Um prompt por módulo, com: fatos do mapa relevantes, peças da biblioteca selecionadas, regras de
  qualidade, conclusões já usadas em módulos anteriores (para não repetir).
- Saída estruturada (JSON com parágrafos + lista de fatores usados por frase) para permitir os testes A1/B2.
- Temperatura baixa para módulos técnicos; um pouco mais alta para tese e história.

## 5. Custo por mapa (estimativa a validar)
Premium de 300 páginas ≈ 90 a 120 mil palavras de saída. Com a biblioteca fazendo o grosso, a IA escreve a
síntese (~30 a 40%). Medir no MVP e definir preço com margem mínima de 70%.

## 6. Modelo de dados (resumo)
- `cliente(id, email, nome, consentimentos, criado_em)`
- `pessoa_mapa(id, cliente_id, nome, data, hora, certeza_hora, cidade, lat, lon, tz, autorizacao_terceiro)`
- `pedido(id, cliente_id, pessoa_mapa_id, plano, perguntas[], eventos[], status, valor, pago_em)`
- `mapa_calculado(id, pessoa_mapa_id, json_tecnico, versao_motor)`
- `entrega(id, pedido_id, pdf_url, versao_biblioteca, gerado_em)`
- `feedback(id, pedido_id, bateu_passado, comentarios, criado_em)`

## 7. Segurança e LGPD
Criptografar dados de nascimento em repouso; links de PDF com expiração; exclusão sob pedido; logs sem
dados pessoais; contrato com processadores (IA, pagamento, e-mail).
