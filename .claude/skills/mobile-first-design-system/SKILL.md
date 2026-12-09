---
name: mobile-first-design-system
description: Sistema de design mobile-first da Genuine Digital. Leia ANTES de criar, alterar ou revisar qualquer interface (site, landing page, seção, componente, e-mail HTML, dashboard): define tokens, escala tipográfica, espaçamento 4/8px, toque, formulários, navegação, contraste, conversão e o protocolo de auditoria obrigatório em 320, 360, 375, 390, 414, 430, 768px e desktop.
---

# Mobile-first design system

Interfaces da Genuine são desenhadas **primeiro para um celular na mão de um empresário ocupado**, depois ampliadas para tablet e desktop. "Responsivo" não basta: a versão mobile é a versão principal.

Esta skill tem três partes:
1. **Regras** (abaixo), cada uma marcada com o peso dela.
2. **Tokens** em `tokens.css`: a única fonte de valores. Nenhum componente usa número solto.
3. **Auditoria** em `scripts/audit.py`: obrigatória antes de entregar.

Skills complementares instaladas no projeto (use junto quando couber): `frontend-design` (direção estética), `web-design-guidelines` (checklist Vercel de código de interface), `ui-ux-pro-max` (busca de padrões, paletas e fontes).

## Como ler o peso de cada regra

| Marca | Significado | Pode quebrar? |
|---|---|---|
| **[NORMA]** | Requisito de acessibilidade WCAG 2.2 nível AA (ou proibição técnica equivalente) | Nunca. Falha na auditoria bloqueia a entrega. |
| **[EVIDÊNCIA]** | Boa prática com base em pesquisa ou diretriz de plataforma (Apple HIG, Material 3, NN/g, Baymard, Vercel) | Só com motivo escrito no commit ou na resposta. |
| **[ESTÉTICA]** | Escolha de identidade da Genuine | Pode mudar com pedido do Rafael ou nova direção de marca. |

## Fluxo obrigatório

1. **Antes de desenhar**: leia esta skill e `tokens.css`. Se o projeto ainda não importa os tokens, importe (copie `tokens.css` para o projeto e carregue antes dos outros CSS).
2. **Desenhe em 360–390px primeiro.** Escreva o CSS base para o celular; use `@media (min-width: …)` para ampliar. Evite empilhar `max-width` de correção.
3. **Use só tokens.** Espaço, fonte, raio, cor, duração: `var(--…)`. Valor novo? Adicione ao `tokens.css` com comentário do porquê, nunca direto no componente.
4. **Rode a auditoria** (seção "Protocolo de auditoria") em todas as larguras e **olhe os prints**. Zero FALHA; cada AVISO resolvido ou justificado.
5. **Entregue** dizendo o que foi verificado e em quais larguras.

---

## 1. Escala tipográfica mobile

| Token | Mobile → desktop | Uso | Peso |
|---|---|---|---|
| `--fs-display` | 40 → 88px | Só o título do hero | [ESTÉTICA] |
| `--fs-h1` | 36 → 64px | Título de página (1 por página) | [ESTÉTICA] |
| `--fs-h2` | 28 → 44px | Título de seção | [ESTÉTICA] |
| `--fs-h3` | 20 → 24px | Subtítulo, título de bloco | [ESTÉTICA] |
| `--fs-title` | 18 → 20px | Título de card, pergunta de FAQ | [EVIDÊNCIA] |
| `--fs-body-lg` | 16 → 18px | Lead, texto de destaque | [EVIDÊNCIA] |
| `--fs-body` | 16px | Todo texto corrido | [EVIDÊNCIA] |
| `--fs-small` | 14px | Rótulo de campo, meta, apoio curto (≤ 2 linhas) | [EVIDÊNCIA] |
| `--fs-caption` | 12px | Etiqueta, legenda, © | [EVIDÊNCIA] |

- **Texto corrido nunca abaixo de 16px no mobile.** [EVIDÊNCIA] Material usa 16sp como corpo grande; a Apple usa 17pt como tamanho padrão no iOS. Texto em peso 300 (light) pede o lado de cima da faixa.
- **Nada abaixo de 12px.** [EVIDÊNCIA] O mínimo absoluto da Apple é 11pt; 12px dá margem para o peso light da Host Grotesk. A auditoria marca < 12px como FALHA.
- **Texto ampliável até 200% sem perda.** [NORMA] (WCAG 1.4.4). Use `rem`/`clamp` com parte em `rem`, nunca só `vw`. Nunca `user-scalable=no` nem `maximum-scale=1`.
- **Campos de formulário com 16px.** [EVIDÊNCIA] Abaixo disso o Safari iOS dá zoom ao focar.
- Números em tabela ou comparação: `font-variant-numeric: tabular-nums`. [EVIDÊNCIA]

## 2. Hierarquia de títulos

- **Um `h1` por página**, sem pular níveis (h2 → h3, nunca h2 → h4). [NORMA] (WCAG 1.3.1, estrutura).
- **No máximo 3 níveis visuais por tela de celular.** [EVIDÊNCIA] Mais que isso o olho não acha o ponto de entrada.
- **Contraste de tamanho entre níveis de ao menos 1,25×.** [EVIDÊNCIA] h2 28px → h3 20px → corpo 16px.
- **Título de seção com até ~8 palavras e no máximo 3 linhas em 360px.** [ESTÉTICA] Se passar, corte texto antes de diminuir a fonte.
- Títulos em `text-wrap: balance`; parágrafos em `text-wrap: pretty`. [EVIDÊNCIA] (Vercel)
- Rótulo acima do título (eyebrow) só quando informa algo que o título não diz. [ESTÉTICA]

## 3. Line-height e legibilidade

| Token | Valor | Uso |
|---|---|---|
| `--lh-display` | 1.04 | Hero |
| `--lh-heading` | 1.15 | h1–h3 |
| `--lh-title` | 1.3 | Card, FAQ |
| `--lh-body` | 1.5 | Corpo |
| `--lh-small` | 1.45 | 12–14px |

- **Corpo com entrelinha ≥ 1.5.** [EVIDÊNCIA] (técnica WCAG C21).
- **Nada pode quebrar quando o usuário aumenta espaçamento** (entrelinha 1.5×, parágrafo 2×, letras 0.12em, palavras 0.16em). [NORMA] (WCAG 1.4.12). Não fixe `height` em caixas de texto; use `min-height`.
- **Linha de 45 a 75 caracteres** (`--measure: 65ch`). [EVIDÊNCIA] No celular isso acontece sozinho; no desktop limite com `max-width: var(--measure)`.
- Light (300) só a partir de 18px ou em títulos. Texto ≤ 16px em 400. [ESTÉTICA]
- Parágrafo no mobile: no máximo 4 linhas. Mais que isso, quebre ou corte. [EVIDÊNCIA] (NN/g: leitura em F; as primeiras linhas recebem a maior parte da atenção)

## 4. Espaçamento (base 4px, layout em 8px)

Escala: `--sp-1` 4 · `--sp-2` 8 · `--sp-3` 12 · `--sp-4` 16 · `--sp-5` 20 · `--sp-6` 24 · `--sp-8` 32 · `--sp-10` 40 · `--sp-12` 48 · `--sp-16` 64 · `--sp-20` 80 · `--sp-24` 96 · `--sp-32` 128.

- **Todo espaço é um token.** [EVIDÊNCIA] Múltiplos de 8 para layout; 4 só para ajuste fino (ícone ↔ texto, etiqueta).
- **Papéis, não números**: `--stack-xs` (8) rótulo↔campo · `--stack-sm` (12) título↔texto · `--stack-md` (24) bloco↔bloco · `--stack-lg` (40→48) cabeçalho da seção↔conteúdo · `--section-y` (64→128) entre seções.
- **Proximidade**: o espaço dentro de um grupo é sempre menor que o espaço entre grupos (pelo menos 2×). [EVIDÊNCIA] (Gestalt)
- **Seção no mobile**: 64px em cima e embaixo; seção "colada" (mesma cor de fundo da anterior) usa 48px. [ESTÉTICA]

## 5. Margens, paddings e gaps

| Largura | `--gutter` | `--card-pad` | `--grid-gap` |
|---|---|---|---|
| 320–359 | 16 | 20 | 16 |
| 360–599 | 20 | 20 | 16 |
| 600–839 | 24 | 24 | 20 |
| 840–1199 | 32 | 24 | 24 |
| ≥ 1200 | 40 | 32 | 24 |

- **Margem lateral mínima de 16px.** [EVIDÊNCIA] (Material usa 16dp de margem no compacto.)
- Conteúdo full-bleed (imagem, vídeo, hero) pode encostar na borda; **texto nunca**. [ESTÉTICA]
- Card: padding interno ≥ o gap entre cards. [EVIDÊNCIA]

## 6. Grid e alinhamento

- Mobile: **1 coluna**, com 2 colunas só para itens curtos e iguais (números, logos, miniaturas). [EVIDÊNCIA]
- Tablet (600+): 2 colunas. Desktop (840+): 12 colunas, conteúdo em `max-width` de 1200px.
- **Alinhamento à esquerda por padrão.** [EVIDÊNCIA] (leitura em F). Centralize só títulos curtos (≤ 3 linhas), números e CTAs isolados.
- Um eixo de alinhamento por seção: não misture texto centralizado com lista alinhada à esquerda no mesmo bloco. [ESTÉTICA]

## 7. Breakpoints e responsividade

Mobile-first com `min-width`, alinhado às classes de janela do Material 3:

| Classe | Faixa | Media query |
|---|---|---|
| Compacto | < 600 (subfaixa 360) | base, `(min-width:360px)` |
| Médio | 600–839 | `(min-width:600px)` |
| Expandido | 840–1199 | `(min-width:840px)` |
| Grande | ≥ 1200 | `(min-width:1200px)` |

- **Sem rolagem lateral em 320px.** [NORMA] (WCAG 1.4.10 Reflow). Teste sempre 320.
- **Altura importa no celular**: considere telas de 568–667px de altura (iPhone SE, Safari com barras). O que precisa estar na primeira tela tem que caber em 600px. [EVIDÊNCIA]
- Use `100svh`/`100dvh`, nunca `100vh` sozinho em seção de tela cheia. [EVIDÊNCIA]
- Prefira `clamp()` e grid/flex a breakpoints extras. Breakpoint novo só quando o layout quebra, nunca por aparelho. [EVIDÊNCIA]

## 8. Botões e áreas de toque

| Token | Valor | Uso |
|---|---|---|
| `--tap-min` | 44px | Menor alvo permitido na Genuine |
| `--tap` | 48px | Botão e campo padrão |
| `--tap-hero` | 56px | CTA principal do hero e do formulário |
| `--tap-gap` | 8px | Distância mínima entre alvos |

- **Alvo ≥ 24×24px ou com espaço equivalente em volta.** [NORMA] (WCAG 2.5.8). FALHA na auditoria.
- **Alvo ≥ 44×44px.** [EVIDÊNCIA] Apple HIG pede 44×44pt; Material pede 48×48dp (~9mm) com 8dp de folga; NN/g recomenda ao menos 1×1cm. A área clicável pode ser maior que o desenho (padding).
- **8px entre alvos vizinhos.** [EVIDÊNCIA]
- CTA principal no mobile: **largura total** ou ≥ 60% da largura, altura 56px, texto 16px peso 500. [ESTÉTICA]
- Rótulo do botão diz o resultado ("Agendar raio-X", não "Enviar"). [EVIDÊNCIA]
- Todo elemento clicável tem `:hover` (desktop), `:active` (toque) e `:focus-visible` com contorno visível. [NORMA] (WCAG 2.4.7)
- `touch-action: manipulation` e `-webkit-tap-highlight-color` definidos. [EVIDÊNCIA] (Vercel)

## 9. Formulários

- **Rótulo visível acima do campo**, nunca só placeholder. [NORMA] (WCAG 3.3.2) + [EVIDÊNCIA] (Baymard: rótulo dentro do campo some ao digitar e causa erro).
- **Uma coluna no mobile.** [EVIDÊNCIA]
- **O mínimo de campos possível**: lead B2B = nome, WhatsApp, empresa, faturamento (≤ 5). [EVIDÊNCIA] (Baymard: muitos campos visíveis intimidam).
- `type` e `inputmode` corretos (`tel`, `email`, `numeric`), `autocomplete` preenchido. [EVIDÊNCIA] + [NORMA] (WCAG 1.3.5)
- Campo: altura `--field-h` (48), fonte 16px, borda com contraste ≥ 3:1 (`--c-line-strong`). [NORMA] (WCAG 1.4.11)
- **Validação inline** ao sair do campo, mensagem ao lado do campo, sem apagar o que foi digitado. [EVIDÊNCIA] (Baymard)
- Botão de envio sempre habilitado até o clique; depois, estado "Enviando…". [EVIDÊNCIA] (Vercel)
- Formulário de terceiros (iframe): não dá para mexer dentro; garanta altura sem barra de rolagem interna e um título fora do iframe.

## 10. Navegação mobile

- Barra superior com **logo à esquerda e menu à direita**, altura 56–64px. [EVIDÊNCIA]
- A barra **some ao rolar para baixo e volta ao rolar para cima** (ganha tela). [EVIDÊNCIA]
- Menu aberto: itens com ≥ 48px de altura, CTA no fim, fecha com toque fora e com Esc. [EVIDÊNCIA] + [NORMA] (teclado)
- `scroll-margin-top` nos alvos de âncora para o título não ficar embaixo da barra. [EVIDÊNCIA]
- Elemento fixo nunca cobre o item com foco nem o conteúdo final: reserve `padding-bottom` igual à altura dele + `env(safe-area-inset-bottom)`. [NORMA] (WCAG 2.4.11)

## 11. Ergonomia e alcance do polegar

- A maioria das pessoas usa o polegar; o terço de baixo da tela é o mais fácil de alcançar, o canto superior oposto o mais difícil. [EVIDÊNCIA] (Hoober)
- **CTA principal na metade de baixo** da primeira tela ou em barra fixa inferior. [EVIDÊNCIA]
- Ação destrutiva ou rara pode ficar no topo; ação de conversão, não. [EVIDÊNCIA]
- Gestos (arrastar, deslizar) sempre com alternativa de toque simples. [NORMA] (WCAG 2.5.7)

## 12. Densidade de informação

- **Uma ideia por tela de celular** (≈ 700px de rolagem). [ESTÉTICA]
- Primeira tela: no máximo **1 título + 1 frase + 1 CTA + 1 prova** (selo, número ou logo). [EVIDÊNCIA] (NN/g: a atenção se concentra no topo)
- Listas: no máximo 3 a 5 itens visíveis; o resto em "ver mais" ou acordeão. [EVIDÊNCIA]
- Se uma seção passa de 1,5 tela no celular, corte texto antes de reduzir fonte ou espaço. [ESTÉTICA]
- Página inteira de landing: mire em ≤ 12 telas de 390px. [ESTÉTICA]

## 13. Contraste e acessibilidade

| Par | Razão | Regra |
|---|---|---|
| Texto < 24px (ou < 18,66px em negrito) | ≥ 4.5:1 | [NORMA] WCAG 1.4.3 |
| Texto grande | ≥ 3:1 | [NORMA] WCAG 1.4.3 |
| Borda de campo, ícone que informa, foco | ≥ 3:1 | [NORMA] WCAG 1.4.11 |
| Texto sobre foto | scrim até a razão acima no pior ponto | [NORMA] |

Cores aprovadas: `--c-ink` 19.8:1 · `--c-ink-soft` 7.1:1 · `--c-muted` 5.1:1. **`--c-faint` (#8A8C91) tem 3.4:1 e é proibido em texto menor que 24px.** O vermelho `#ED1131` dá 4.4:1 com branco: botão vermelho com texto branco usa `--c-brand-deep`.

Também [NORMA]: imagem informativa com `alt`; ícone decorativo com `aria-hidden`; vídeo com controles acessíveis e sem som automático; `prefers-reduced-motion` respeitado; ordem de foco igual à ordem visual; cor nunca é o único sinal.

## 14. Hierarquia visual

- **Um ponto focal por tela.** O CTA primário é o elemento mais contrastante da tela; não pode haver dois botões pretos lado a lado. [EVIDÊNCIA]
- Hierarquia por **tamanho e espaço** primeiro, peso depois, cor por último. [ESTÉTICA]
- Botão primário (preto cheio) · secundário (contorno) · terciário (link). No máximo 1 primário por tela. [EVIDÊNCIA]
- Vermelho da marca: no máximo um acento por tela; nunca em número, métrica ou texto pequeno. [ESTÉTICA]

## 15. Usabilidade e redução de fricção

- O usuário entende em 5 segundos: **o que é, para quem é, o que fazer**. [EVIDÊNCIA]
- Nada que exija zoom, rolagem lateral ou toque preciso. [NORMA]/[EVIDÊNCIA]
- Carregamento: imagem acima da dobra com `fetchpriority="high"`; o resto `loading="lazy"`; todas com `width`/`height`. Vídeo com `preload="none"` e pôster. [EVIDÊNCIA] (Vercel, CLS)
- Animação só de `transform` e `opacity`, com versão sem movimento. [EVIDÊNCIA]
- **Nunca travar a rolagem.** Efeito de "seção presa" = só a mídia fica `position: sticky` enquanto o conteúdo (lista, texto) continua rolando normal com o dedo; o item que cruza a linha de leitura acende e troca a mídia (padrão Human/Apple). Não prender a tela inteira trocando itens por distância de rolagem: a pessoa sente que o site travou. [EVIDÊNCIA] + pedido do Rafael
- Links de âncora rolam suave e o título de destino aparece inteiro. [EVIDÊNCIA]

## 16. Experiência de conversão

- **Caminho até o formulário em ≤ 1 rolagem a partir do hero.** No mobile o hero pode ser só a promessa; o formulário vem no bloco seguinte com título próprio. [ESTÉTICA]
- **Prova perto da ação**: selo, número ou depoimento a até uma tela do formulário. [EVIDÊNCIA]
- **CTA repetido** a cada 2–3 seções, sempre com o mesmo rótulo. [EVIDÊNCIA]
- Botão flutuante no mobile: aparece depois do hero, some quando o formulário está visível, não cobre conteúdo. [EVIDÊNCIA]
- Diga o que acontece depois do envio ("te chamamos no WhatsApp em até 5 minutos"). [EVIDÊNCIA]
- Página de obrigado com o próximo passo e o evento de conversão do Pixel.

---

## Protocolo de auditoria visual (obrigatório)

Toda criação, alteração ou revisão de interface passa por isto antes de ser entregue ou publicada.

### Larguras

| Largura | Altura | Representa |
|---|---|---|
| 320 | 568 | iPhone SE 1ª geração, zoom 400% (WCAG Reflow) |
| 360 | 740 | Android pequeno/médio |
| 375 | 667 | iPhone SE 2ª/3ª, iPhone 8 |
| 390 | 844 | iPhone 12–16 |
| 414 | 896 | iPhone Plus/Max antigos |
| 430 | 932 | iPhone Pro Max |
| 768 | 1024 | Tablet retrato |
| 1440 | 900 | Desktop |

### Passos

1. **Build e servidor local** (ex.: `npx vite build && npx vite preview --port 4173`).
2. **Rodar o script** num Chromium real:
   ```bash
   python3 .claude/skills/mobile-first-design-system/scripts/audit.py http://localhost:4173/ \
     --out /tmp/audit --block leadconnectorhq.com,msgsndr.com
   ```
   Ele mede: overflow horizontal e elemento fora da tela · zoom bloqueado · alvo < 24px (FALHA) e < 44px (AVISO) · alvos sobrepostos · fonte < 12px · texto corrido < 16px no mobile · entrelinha < 1.3 · linha > 85 caracteres · contraste < 4.5:1 / 3:1 · campo < 16px · campo sem rótulo · imagem sem dimensão · textos encostados · h1 único e ordem dos títulos · elementos fixos · o que aparece na primeira tela.
3. **Abrir e olhar os prints** (`<largura>_first.png` e `<largura>_sheet_NN.png`). O script não vê estética: confira a olho
   - espaçamento irregular entre seções e dentro de cards;
   - proporção (imagem esticada, card alto demais, coluna espremida);
   - palavra sozinha na última linha de título;
   - sobreposição e corte (texto atrás de botão fixo, sombra cortada);
   - hierarquia (o CTA é o que mais chama atenção?);
   - densidade (cada tela tem uma ideia só?).
4. **Testar em navegador real interativo** quando disponível (painel de navegador do Claude, Chrome): abrir menu, rolar seções animadas, tocar nos acordeões, focar campos, rodar com `prefers-reduced-motion`.
5. **Corrigir e repetir** até: 0 FALHA; AVISO só com justificativa; prints revisados nas 8 larguras.
6. **Registrar na entrega**: larguras testadas, falhas encontradas e corrigidas, avisos aceitos e por quê.

### Critério de aceite

- [ ] 0 FALHA em todas as larguras
- [ ] Sem rolagem lateral em 320px
- [ ] Primeira tela em 390×844 mostra promessa + CTA (e o CTA não está cortado)
- [ ] Nenhum texto corrido < 16px no mobile, nada < 12px
- [ ] Todo alvo ≥ 44px no mobile (ou justificado)
- [ ] Contraste conferido também sobre fotos e gradientes (no print)
- [ ] Movimento com alternativa reduzida
- [ ] Prints das 8 larguras revisados

## Referências

Detalhes, números e links em `references/sources.md`.
