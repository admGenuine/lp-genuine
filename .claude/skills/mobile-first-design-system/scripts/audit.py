#!/usr/bin/env python3
"""
Auditoria visual mobile-first.

Abre a página num Chromium real (Playwright) em 8 larguras, tira prints e mede
problemas objetivos: overflow horizontal, alvos de toque, fontes pequenas,
contraste, campos que causam zoom no iOS, sobreposição de texto, imagens sem
dimensão, linhas longas e o que fica visível na primeira tela.

Uso:
  python3 audit.py http://localhost:4173/ --out /tmp/audit
  python3 audit.py URL --widths 320,390,1440 --chrome /usr/bin/google-chrome
  python3 audit.py URL --block leadconnectorhq.com,msgsndr.com   (bloqueia iframes externos)

Saída: OUT/report.md, OUT/report.json, OUT/<largura>_first.png (primeira tela),
OUT/<largura>_sheet_N.png (página inteira em folhas para revisão visual).
Código de saída 1 quando há qualquer FALHA (útil em CI).
"""
import argparse, asyncio, json, os, sys

VIEWPORTS = {320: 568, 360: 740, 375: 667, 390: 844, 414: 896, 430: 932, 768: 1024, 1440: 900}

CHECK_JS = r"""
(opts) => {
  const W = document.documentElement.clientWidth, H = window.innerHeight;
  const mobile = W < 768;
  const out = {fail: [], warn: [], info: {}};
  const vis = e => { if (e.checkVisibility && !e.checkVisibility({checkOpacity:true, checkVisibilityCSS:true})) return false;
    if (e.closest('details:not([open])') && !e.closest('summary')) return false;
    const s = getComputedStyle(e); if (s.display==='none'||s.visibility==='hidden'||+s.opacity===0) return false;
    const r = e.getBoundingClientRect(); return r.width>0 && r.height>0; };
  const desc = e => { let d = e.tagName.toLowerCase(); if (e.id) d += '#'+e.id;
    const c = (typeof e.className==='string'?e.className:'').trim().split(/\s+/).filter(Boolean).slice(0,2);
    if (c.length) d += '.'+c.join('.'); const t=(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ').slice(0,40);
    return t? d+' "'+t+'"' : d; };
  const abs = e => { const r = e.getBoundingClientRect(); return {x:r.left, y:r.top+scrollY, w:r.width, h:r.height, r:r.right, b:r.bottom+scrollY}; };
  const clipped = e => { for (let p=e.parentElement; p && p!==document.body; p=p.parentElement){ const s=getComputedStyle(p);
      if (/(hidden|auto|scroll|clip)/.test(s.overflowX)) return true; } return false; };

  // 1. overflow horizontal
  const sw = document.documentElement.scrollWidth;
  if (sw > W + 1) out.fail.push({rule:'overflow-x', msg:`página com ${sw}px em viewport de ${W}px (rolagem lateral)`});
  let ov = 0;
  document.querySelectorAll('body *').forEach(e => { if (ov>=8 || !vis(e) || clipped(e)) return; const r=e.getBoundingClientRect();
    if (r.right > W + 1 || r.left < -1){ ov++; out.fail.push({rule:'overflow-el', msg:`${desc(e)} sai da tela (${Math.round(r.left)}→${Math.round(r.right)})`}); } });

  // 2. viewport meta
  const vm = document.querySelector('meta[name=viewport]')?.content || '';
  if (/user-scalable\s*=\s*no|maximum-scale\s*=\s*1(\.0)?\b/.test(vm)) out.fail.push({rule:'zoom-blocked', msg:'meta viewport bloqueia zoom (WCAG 1.4.4)'});

  // 3. alvos de toque
  const T = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[tabindex]:not([tabindex="-1"])')].filter(vis);
  const inlineInText = e => e.tagName==='A' && getComputedStyle(e).display==='inline' && /^(P|LI|SPAN|SMALL|TD|DD|LABEL)$/.test(e.parentElement?.tagName||'');
  const rects = [];
  T.forEach(e => { if (inlineInText(e)) return; const r = e.getBoundingClientRect(); rects.push([e,r]);
    const m = Math.min(r.width, r.height);
    if (m < 24) out.fail.push({rule:'tap-24', msg:`${desc(e)} tem ${Math.round(r.width)}×${Math.round(r.height)}px (< 24, WCAG 2.5.8)`});
    else if (mobile && m < opts.tapMin) out.warn.push({rule:'tap-44', msg:`${desc(e)} tem ${Math.round(r.width)}×${Math.round(r.height)}px (< ${opts.tapMin} do sistema)`}); });
  for (let i=0;i<rects.length;i++) for (let j=i+1;j<rects.length;j++){ const [a,ra]=rects[i],[b,rb]=rects[j];
    if (a.contains(b)||b.contains(a)) continue;
    const ix = Math.min(ra.right,rb.right)-Math.max(ra.left,rb.left), iy = Math.min(ra.bottom,rb.bottom)-Math.max(ra.top,rb.top);
    if (ix>2 && iy>2) { const fixed = [a,b].some(x=>{for(let p=x;p;p=p.parentElement){const s=getComputedStyle(p).position;if(s==='fixed'||s==='sticky')return true;}return false;});
      if (!fixed) out.fail.push({rule:'tap-overlap', msg:`${desc(a)} sobrepõe ${desc(b)}`}); } }

  // 4. texto: tamanho, entrelinha, medida, contraste
  const lum = c => { const m = c.match(/[\d.]+/g); if(!m) return null; const [r,g,b] = m.slice(0,3).map(v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)}); return 0.2126*r+0.7152*g+0.0722*b; };
  const alpha = c => { const m = c.match(/[\d.]+/g); return m && m.length>3 ? +m[3] : 1; };
  const bgOf = e => { for (let p=e; p; p=p.parentElement){ const s=getComputedStyle(p);
      if (s.backgroundImage && s.backgroundImage!=='none') return {img:true};
      if (alpha(s.backgroundColor)>0.9) return {color:s.backgroundColor};
      if (s.position==='fixed'||s.position==='sticky') return {img:true}; } return {color:'rgb(255,255,255)'}; };
  const textEls = [...document.querySelectorAll('body *')].filter(e => vis(e) && [...e.childNodes].some(n=>n.nodeType===3 && n.textContent.trim().length>1));
  let lines=0, small=0, contrast=0, manual=0, longm=0;
  const seen = new Set();
  textEls.forEach(e => { const s=getComputedStyle(e), fs=parseFloat(s.fontSize), fw=+s.fontWeight||400;
    const r=e.getBoundingClientRect(); const key = e.tagName+fs+Math.round(r.top+scrollY);
    if (fs < 12) { out.fail.push({rule:'font-12', msg:`${desc(e)} com ${fs}px (< 12)`}); }
    else if (mobile && fs < 16 && /^(P|LI|DD|BLOCKQUOTE)$/.test(e.tagName) && (e.innerText||'').length>90 && small<12){ small++; out.warn.push({rule:'body-16', msg:`${desc(e)}: texto corrido com ${fs}px no mobile (alvo 16)`}); }
    const lh = s.lineHeight==='normal' ? 1.2 : parseFloat(s.lineHeight)/fs;
    const rg = document.createRange(); rg.selectNodeContents(e);
    const nlines = new Set([...rg.getClientRects()].filter(q=>q.width>1).map(q=>Math.round(q.top))).size;
    if (fs < 24 && nlines >= 3 && lh < 1.28 && lines<10){ lines++; out.warn.push({rule:'line-height', msg:`${desc(e)}: entrelinha ${lh.toFixed(2)} em texto de ${nlines} linhas`}); }
    const cpl = r.width/(fs*0.5);
    if (fs < 24 && nlines >= 3 && cpl > 85 && longm<6){ longm++; out.warn.push({rule:'measure', msg:`${desc(e)}: ~${Math.round(cpl)} caracteres por linha (alvo 45–75)`}); }
    const bg = bgOf(e);
    if (bg.img){ if (manual<6){ manual++; out.warn.push({rule:'contrast-manual', msg:`${desc(e)} sobre imagem/gradiente: conferir contraste no print`}); } return; }
    const L1=lum(s.color), L2=lum(bg.color); if (L1==null||L2==null) return;
    const ratio=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    const large = fs>=24 || (fs>=18.66 && fw>=700);
    const need = large?3:4.5;
    if (ratio < need && alpha(s.color)>0.5 && contrast<15){ contrast++; out.fail.push({rule:'contrast', msg:`${desc(e)}: ${ratio.toFixed(2)}:1 (mín. ${need}:1, WCAG 1.4.3)`}); } });

  // 5. campos: zoom no iOS, rótulo
  document.querySelectorAll('input:not([type=hidden]),select,textarea').forEach(e => { if(!vis(e)) return;
    const fs=parseFloat(getComputedStyle(e).fontSize);
    if (mobile && fs < 16) out.fail.push({rule:'input-16', msg:`${desc(e)} com ${fs}px: iOS dá zoom ao focar`});
    const id=e.id; const lab = (id && document.querySelector(`label[for="${id}"]`)) || e.closest('label') || e.getAttribute('aria-label') || e.getAttribute('aria-labelledby');
    if (!lab) out.fail.push({rule:'input-label', msg:`${desc(e)} sem rótulo`}); });

  // 6. imagens sem dimensão (CLS)
  let noDim=0; document.querySelectorAll('img').forEach(i => { if (!i.getAttribute('width') && !i.getAttribute('height') && noDim<6 && vis(i)){ noDim++; out.warn.push({rule:'img-dim', msg:`img ${i.getAttribute('src')?.slice(0,50)} sem width/height`}); } });

  // 7. sobreposição de textos (elementos não aninhados)
  const tb = textEls.filter(e=>getComputedStyle(e).position!=='fixed').map(e=>[e,e.getBoundingClientRect()]).filter(([e,r])=>r.width<W*1.2);
  let ovl=0;
  for (let i=0;i<tb.length && ovl<8;i++) for (let j=i+1;j<tb.length && ovl<8;j++){ const [a,ra]=tb[i],[b,rb]=tb[j];
    if (a.contains(b)||b.contains(a)) continue;
    const ix=Math.min(ra.right,rb.right)-Math.max(ra.left,rb.left), iy=Math.min(ra.bottom,rb.bottom)-Math.max(ra.top,rb.top);
    if (ix>4 && iy>4){ ovl++; out.warn.push({rule:'text-overlap', msg:`${desc(a)} encosta em ${desc(b)} (${Math.round(ix)}×${Math.round(iy)}px)`}); } }

  // 8. elementos fixos (cobrem conteúdo / zona do polegar)
  const fixed=[...document.querySelectorAll('body *')].filter(e=>vis(e)&&getComputedStyle(e).position==='fixed').map(e=>{const r=e.getBoundingClientRect();return `${desc(e)} ${Math.round(r.width)}×${Math.round(r.height)} @y${Math.round(r.top)}`;});
  out.info.fixed = fixed.slice(0,6);

  // 9. primeira tela: o que aparece acima da dobra
  const ft = [...document.querySelectorAll('h1,h2,p,a.btn,button,iframe,img,.btn')].filter(vis).map(e=>[e,e.getBoundingClientRect()]).filter(([e,r])=>r.top<H && r.bottom>0 && r.top>=0)
     .map(([e,r])=>`${desc(e)} (y ${Math.round(r.top)}–${Math.round(Math.min(r.bottom,H))}${r.bottom>H?', cortado':''})`);
  out.info.firstScreen = ft.slice(0,14);
  out.info.pageHeight = document.documentElement.scrollHeight;
  out.info.h1 = [...document.querySelectorAll('h1')].map(h=>`${(h.innerText||'').slice(0,60)} · ${getComputedStyle(h).fontSize}`);
  const heads=[...document.querySelectorAll('h1,h2,h3,h4')].map(h=>+h.tagName[1]); let jump=false; for(let i=1;i<heads.length;i++) if(heads[i]-heads[i-1]>1) jump=true;
  if (heads.filter(h=>h===1).length!==1) out.warn.push({rule:'h1', msg:`${heads.filter(h=>h===1).length} h1 na página (esperado 1)`});
  if (jump) out.warn.push({rule:'heading-order', msg:'salto de nível de título (ex.: h2 → h4)'});
  return out;
}
"""

async def run(url, widths, out, chrome, block, tap_min, sheets):
    from playwright.async_api import async_playwright
    os.makedirs(out, exist_ok=True)
    results = {}
    async with async_playwright() as p:
        kw = {'executable_path': chrome} if chrome else {}
        browser = await p.chromium.launch(**kw)
        for w in widths:
            h = VIEWPORTS.get(w, 900)
            mob = w < 768
            ctx = await browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, is_mobile=mob, has_touch=mob)
            pg = await ctx.new_page()
            for host in block:
                await pg.route(f'**/{host}/**', lambda r: r.abort())
            await pg.goto(url, wait_until='domcontentloaded')
            await pg.wait_for_timeout(900)
            await pg.screenshot(path=f'{out}/{w}_first.png')
            total = await pg.evaluate('document.documentElement.scrollHeight')
            y = 0
            while y < total:  # rola para disparar revelações e carregamentos tardios
                await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(60); y += int(h * 0.7)
                total = await pg.evaluate('document.documentElement.scrollHeight')
            await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(400)
            res = await pg.evaluate(CHECK_JS, {'tapMin': tap_min})
            results[w] = res
            if sheets:
                full = await pg.evaluate('document.documentElement.scrollHeight')
                n = 0; off = 0; chunk = 2400 if mob else 1800
                while off < full:
                    hh = min(chunk, full - off)
                    await pg.screenshot(path=f'{out}/{w}_part_{n:02d}.png', clip={'x': 0, 'y': off, 'width': w, 'height': hh}, full_page=True)
                    off += hh; n += 1
            await ctx.close()
        await browser.close()
    if sheets:
        make_sheets(out, widths)
    write_report(url, results, out)
    return results

def make_sheets(out, widths):
    try:
        from PIL import Image
    except ImportError:
        return
    import glob
    for w in widths:
        parts = sorted(glob.glob(f'{out}/{w}_part_*.png'))
        per = 3 if w < 768 else 1
        for k in range(0, len(parts), per):
            ims = [Image.open(f) for f in parts[k:k + per]]
            H = max(i.height for i in ims); Wt = sum(i.width for i in ims) + 16 * (len(ims) - 1)
            s = Image.new('RGB', (Wt, H), (120, 120, 120)); x = 0
            for i in ims: s.paste(i, (x, 0)); x += i.width + 16
            if s.width > 1600: s = s.resize((1600, int(s.height * 1600 / s.width)))
            s.save(f'{out}/{w}_sheet_{k // per:02d}.png')
        for f in parts: os.remove(f)

def write_report(url, results, out):
    with open(f'{out}/report.json', 'w') as f:
        json.dump(results, f, ensure_ascii=False, indent=1)
    L = [f'# Auditoria mobile-first\n\nURL: {url}\n', '| Largura | Falhas | Avisos | Altura da página |', '|---|---|---|---|']
    for w, r in results.items():
        L.append(f"| {w}px | {len(r['fail'])} | {len(r['warn'])} | {r['info']['pageHeight']}px |")
    for w, r in results.items():
        L.append(f'\n## {w}px\n')
        L.append('**Primeira tela:** ' + ('; '.join(r['info']['firstScreen']) or '(vazio)'))
        if r['info']['fixed']: L.append('\n**Fixos:** ' + '; '.join(r['info']['fixed']))
        for kind, label in (('fail', 'FALHA'), ('warn', 'AVISO')):
            for it in r[kind]:
                L.append(f"- {label} `{it['rule']}`: {it['msg']}")
    with open(f'{out}/report.md', 'w') as f:
        f.write('\n'.join(L) + '\n')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('url')
    ap.add_argument('--out', default='/tmp/mobile-audit')
    ap.add_argument('--widths', default=','.join(map(str, VIEWPORTS)))
    ap.add_argument('--chrome', default='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
    ap.add_argument('--block', default='')
    ap.add_argument('--tap-min', type=int, default=44)
    ap.add_argument('--no-sheets', action='store_true')
    a = ap.parse_args()
    widths = [int(x) for x in a.widths.split(',') if x]
    block = [b for b in a.block.split(',') if b]
    res = asyncio.run(run(a.url, widths, a.out, a.chrome, block, a.tap_min, not a.no_sheets))
    fails = sum(len(r['fail']) for r in res.values())
    warns = sum(len(r['warn']) for r in res.values())
    print(f'Relatório: {a.out}/report.md  ·  falhas: {fails}  ·  avisos: {warns}')
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
