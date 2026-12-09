# Site da Genuine Digital (lp-genuine)

Site estático (Vite) publicado na Vercel. `main` vai direto para www.genuinedigital.com.br, que recebe tráfego pago: mudança grande vai antes para um branch de prévia.

## Interface: regra obrigatória

Antes de criar, alterar ou revisar qualquer interface deste projeto (HTML, CSS, JS visual, imagens de seção):

1. Leia `.claude/skills/mobile-first-design-system/SKILL.md` e use os tokens de `tokens.css`. Nada de valor solto de espaço, fonte, cor ou raio.
2. Desenhe primeiro para 360–390px; amplie com `min-width`.
3. Antes de entregar, rode a auditoria nas 8 larguras e olhe os prints:
   ```bash
   npx vite build && (npx vite preview --port 4173 &) && sleep 2
   python3 .claude/skills/mobile-first-design-system/scripts/audit.py http://localhost:4173/ --out /tmp/audit --block leadconnectorhq.com,msgsndr.com
   ```
   Zero FALHA. AVISO só com justificativa na resposta.
4. Na entrega, diga quais larguras foram testadas e o que foi corrigido.

Skills de apoio instaladas em `.claude/skills/`: `frontend-design` (direção visual), `web-design-guidelines` (checklist Vercel), `ui-ux-pro-max` (padrões, paletas, fontes).

## Identidade

Host Grotesk; títulos em peso 300; tinta #0A0A0A; vermelho #ED1131 raro e nunca em números. Detalhes em `tokens.css`.

## Cuidados

- Formulário do topo é um iframe de terceiros (não citar o fornecedor para clientes). Não remover o script de embed.
- Meta Pixel no `<head>` e o evento da página `obrigado.html` não podem sair.
- Sem travessão (—) em textos do site.
