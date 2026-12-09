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
})();
