// Genuine Digital · interações das seções de IA
(function(){
  document.documentElement.classList.add('js');

  // Cards do sistema: o card ativo ganha o degradê e mostra a frase "Lembra que..."
  var cards=document.querySelectorAll('.sys-card');
  function activate(c){
    cards.forEach(function(x){var on=x===c;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false');});
  }
  cards.forEach(function(c){
    c.addEventListener('mouseenter',function(){activate(c);});
    c.addEventListener('focus',function(){activate(c);});
    c.addEventListener('click',function(){activate(c);});
  });

  // Linha do tempo: cada etapa aparece ao entrar na tela
  var rows=document.querySelectorAll('.tl-row');
  if('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion:reduce)').matches){
    rows.forEach(function(r){r.classList.add('hide');});
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(e){if(e.isIntersecting){e.target.classList.remove('hide');io.unobserve(e.target);}});
    },{threshold:.35});
    rows.forEach(function(r){io.observe(r);});
  }

  // Depoimentos em vídeo: toca ao tocar no botão e pausa o outro
  var vcases=document.querySelectorAll('.vcase');
  vcases.forEach(function(fc){
    var v=fc.querySelector('video'), b=fc.querySelector('.vplay');
    if(!v||!b)return;
    b.addEventListener('click',function(){
      vcases.forEach(function(o){var ov=o.querySelector('video');if(ov&&ov!==v&&!ov.paused)ov.pause();});
      v.controls=true; fc.classList.add('playing');
      var pr=v.play(); if(pr&&pr.catch)pr.catch(function(){});
    });
    v.addEventListener('play',function(){vcases.forEach(function(o){var ov=o.querySelector('video');if(ov&&ov!==v&&!ov.paused)ov.pause();});});
  });

  // Calculadora
  var ids=['cPes','cHor','cCus','cFer'], el={};
  ids.forEach(function(id){el[id]=document.getElementById(id);});
  if(!el.cPes)return;
  var oHor=document.getElementById('oHor'), oCus=document.getElementById('oCus'), oFer=document.getElementById('oFer');
  function n(v){var x=parseFloat(String(v).replace(',','.'));return isFinite(x)&&x>0?x:0;}
  function brl(v){return 'R$ '+Math.round(v).toLocaleString('pt-BR');}
  function calc(){
    var horas=n(el.cPes.value)*n(el.cHor.value)*22;
    var custoHora=n(el.cCus.value)/176;
    oHor.textContent=Math.round(horas).toLocaleString('pt-BR')+' h';
    oCus.textContent=brl(horas*custoHora);
    oFer.textContent=brl(n(el.cFer.value)*12);
  }
  ids.forEach(function(id){el[id].addEventListener('input',calc);});
  calc();

  // Seções no formato Human: a imagem fica presa e a lista rola normal;
  // o item que cruza a linha de leitura acende, troca a imagem e as barrinhas
  document.querySelectorAll('[data-pin]').forEach(function(sec){
    var screen=sec.querySelector('.pin-screen'), items=[].slice.call(sec.querySelectorAll('.pin-item')),
        frames=[].slice.call(sec.querySelectorAll('.pin-frame')), bars=[].slice.call(sec.querySelectorAll('.pin-bars i')),
        num=sec.querySelector('.pin-num'), name=sec.querySelector('.pin-name'), cur=-1, ticking=false,
        wide=window.matchMedia('(min-width:840px)');
    function line(){
      if(wide.matches) return window.innerHeight*0.5;
      var b=screen.getBoundingClientRect().bottom; return b+(window.innerHeight-b)*0.3;
    }
    function set(i){
      if(i===cur)return; cur=i;
      items.forEach(function(it,k){it.classList.toggle('on',k===i);});
      frames.forEach(function(f,k){f.classList.toggle('on',k===i);});
      bars.forEach(function(b,k){b.classList.toggle('on',k===i);});
      if(num)num.textContent=(i<9?'0':'')+(i+1);
      if(name)name.textContent=items[i].querySelector('.t').textContent;
    }
    function update(){
      ticking=false; var l=line(), i=0;
      items.forEach(function(it,k){ if(it.getBoundingClientRect().top<=l) i=k; });
      set(i);
    }
    window.addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(update);}},{passive:true});
    window.addEventListener('resize',update);
    items.forEach(function(it){
      it.querySelector('button').addEventListener('click',function(){
        var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        window.scrollBy({top:it.getBoundingClientRect().top-line()+2,behavior:reduce?'auto':'smooth'});
      });
    });
    update();
  });
})();
