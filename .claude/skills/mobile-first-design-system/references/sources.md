# Fontes e números usados nesta skill

Pesquisa feita em dez/2026. Cada linha diz o que a fonte afirma e onde a skill aplica.

## WCAG 2.2 (W3C) — requisitos [NORMA]

| Critério | O que exige | Onde aplica |
|---|---|---|
| 1.4.3 Contraste (mínimo), AA | Texto com 4.5:1; texto grande com 3:1 | §13, tokens de cor |
| 1.4.4 Redimensionar texto, AA | Texto ampliável a 200% | §1 (sem bloquear zoom) |
| 1.4.10 Reflow, AA | Sem rolagem em duas direções em 320 CSS px de largura (equivale a 1280px com zoom de 400%) | §7, largura 320 da auditoria |
| 1.4.11 Contraste não textual, AA | Componentes e estados com 3:1 | §9 bordas de campo, §13 |
| 1.4.12 Espaçamento de texto, AA | Sem perda com entrelinha 1.5×, parágrafo 2×, letras 0.12×, palavras 0.16× da fonte | §3 |
| 2.4.7 / 2.4.11 Foco visível / não encoberto | Foco visível e não escondido por elemento fixo | §8, §10 |
| 2.5.7 Movimentos de arrastar, AA | Alternativa de toque simples para gestos | §11 |
| 2.5.8 Tamanho do alvo (mínimo), AA | Alvo ≥ 24×24 CSS px, ou espaçado de forma que um círculo de 24px centrado não toque outro alvo | §8, FALHA `tap-24` |
| 2.5.5 Tamanho do alvo (aprimorado), AAA | 44×44 CSS px | §8 (adotado como padrão da Genuine) |
| 3.3.2 Rótulos ou instruções, A | Campos com rótulo | §9 |
| 1.3.5 Identificar propósito do campo, AA | `autocomplete` em dados do usuário | §9 |

Links: w3.org/WAI/WCAG22/Understanding/target-size-minimum · /reflow · /text-spacing · w3.org/WAI/WCAG22/quickref

## Apple Human Interface Guidelines [EVIDÊNCIA]

- Controles com pelo menos 44×44 pt para serem tocados com precisão (developer.apple.com/design/tips).
- iOS: texto padrão 17 pt, mínimo 11 pt (HIG › Typography). Fontes em peso fino pedem tamanhos maiores que os recomendados.
- Contraste na HIG: até 17 pt, 4.5:1; 18 pt ou negrito, 3:1 (HIG › Accessibility).
- Layout deve caber na tela: conteúdo principal sem zoom nem rolagem lateral.

## Google Material Design 3 [EVIDÊNCIA]

- Alvo de toque mínimo 48×48 dp (~9 mm), com 8 dp ou mais entre alvos; a área tocável pode ser maior que o desenho do ícone (support.google.com/accessibility/android/answer/7101858).
- Escala tipográfica M3: body large 16sp; display large 57/64; headline large 32/40 (developer.android.com › Material 3).
- Margens horizontais no mobile: 16 dp (Material layout metrics).
- Classes de tamanho de janela: compacto < 600 dp, médio 600–839, expandido 840–1199, grande 1200–1599, extra-grande ≥ 1600 (developer.android.com › window size classes). Base dos breakpoints da §7.
- Densidade: cada nível de densidade reduz 4 dp de altura do componente; base de 4/8 dp.

## Nielsen Norman Group [EVIDÊNCIA]

- Alvo de toque mínimo de 1 cm × 1 cm para seleção rápida e precisa (nngroup.com/articles/touch-target-size); alvos pequenos aumentam tempo e erro.
- Leitura em F continua válida no desktop e no mobile: as primeiras linhas e o lado esquerdo recebem mais atenção (nngroup.com/articles/f-shaped-pattern-reading-web-content). Base das regras de densidade e de alinhamento à esquerda.

## Baymard Institute [EVIDÊNCIA]

- Rótulos dentro do campo (inline/placeholder) causaram problemas em todos os testes, inclusive mobile; o rótulo some ao digitar (baymard.com › mobile-forms-avoid-inline-labels).
- No mobile, rótulo acima do campo (baymard.com › mobile-form-usability-label-position).
- Muitos campos visíveis intimidam; reduza o número de campos (baymard.com/blog/input-fields).
- Validação inline: evite validar cedo demais, tire a mensagem quando corrigido, mostre validação positiva (baymard.com › inline-form-validation).

## Vercel Web Interface Guidelines [EVIDÊNCIA]

Instalada como skill `web-design-guidelines` (arquivo `references/command.md`). Pontos usados aqui: foco visível com `:focus-visible`; `prefers-reduced-motion`; animar só `transform`/`opacity`; nunca `transition: all`; `text-wrap: balance`; `tabular-nums`; imagens com `width`/`height` e `loading="lazy"`; `touch-action: manipulation`; `env(safe-area-inset-*)`; nunca bloquear zoom; nunca bloquear colar; botão de envio habilitado até a requisição.

## Ergonomia do polegar [EVIDÊNCIA]

- Steven Hoober (Designing Mobile Interfaces; "How do users really hold mobile devices?"): maioria do uso é com o polegar; a zona confortável é o centro e a parte de baixo da tela.

## Contrastes medidos dos tokens Genuine

| Cor | Fundo | Razão |
|---|---|---|
| #0A0A0A | #FFFFFF | 19.8:1 |
| #56585D | #FFFFFF | 7.1:1 |
| #6B6E73 | #FFFFFF | 5.1:1 |
| #6B6E73 | #F2F2F1 | 4.6:1 |
| #8A8C91 | #FFFFFF | 3.4:1 (só texto ≥ 24px) |
| #8F9196 | #FFFFFF | 3.2:1 (bordas de controle) |
| #FFFFFF | #B80C26 | 6.7:1 |
| #FFFFFF | #ED1131 | 4.4:1 (só texto ≥ 24px) |
| #C9CBCF | #0A0A0A | 12.2:1 |
