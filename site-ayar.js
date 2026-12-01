/* Turkuaz Web Bursa: yönetim uygulamasından yapılan site ayarlarını uygular. */
(function(){
'use strict';
var OLD_WA='905423954447',OLD_TEL_TEXT='0542 395 44 47',KEY='tw-site-settings';
function fmt(d){return d.length===12&&d.indexOf('90')===0?'0'+d.slice(2,5)+' '+d.slice(5,8)+' '+d.slice(8,10)+' '+d.slice(10):'+'+d}
function apply(s){
  if(!s||typeof s!=='object')return;
  var h=document.querySelector('.home-hero .hero-text h1'),p=document.querySelector('.home-hero .hero-text > p');
  if(h){if(h.dataset.o===undefined)h.dataset.o=h.innerHTML;if(typeof s.heroTitle==='string'&&s.heroTitle)h.textContent=s.heroTitle;else h.innerHTML=h.dataset.o}
  if(p){if(p.dataset.o===undefined)p.dataset.o=p.innerHTML;if(typeof s.heroDesc==='string'&&s.heroDesc)p.textContent=s.heroDesc;else p.innerHTML=p.dataset.o}
  document.documentElement.style.setProperty('--cyan',/^#[0-9a-fA-F]{6}$/.test(s.accent||'')?s.accent:'#06ddd8');
  var b=document.getElementById('tw-banner');
  if(s.bannerOn&&s.bannerText){
    if(!b){b=document.createElement('div');b.id='tw-banner';b.style.cssText='background:#1f7ae0;color:#fff;text-align:center;padding:9px 14px;font:600 14px/1.35 system-ui,sans-serif';document.body.insertBefore(b,document.body.firstChild)}
    b.textContent=s.bannerText;
  }else if(b)b.remove();
  var wa=/^\d{10,15}$/.test(s.wa||'')?s.wa:null,ph=/^\d{10,15}$/.test(s.phone||'')?s.phone:null;
  var links=document.querySelectorAll('a[href]');
  for(var i=0;i<links.length;i++){var a=links[i],href=a.getAttribute('href')||'';
    if(a.dataset.oh===undefined)a.dataset.oh=href;
    var base=a.dataset.oh;
    if(base.indexOf('wa.me/'+OLD_WA)>-1)a.setAttribute('href',wa?base.replace(OLD_WA,wa):base);
    if(base.indexOf('tel:')===0){a.setAttribute('href',ph?'tel:+'+ph:base);
      if(a.dataset.ot===undefined)a.dataset.ot=a.textContent;
      if(a.dataset.ot.indexOf(OLD_TEL_TEXT)>-1)a.textContent=ph?a.dataset.ot.replace(OLD_TEL_TEXT,fmt(ph)):a.dataset.ot}
  }
}
var cached=null;try{cached=JSON.parse(localStorage.getItem(KEY)||'null')}catch(e){}
function start(){
  apply(cached);
  fetch('/analytics-config.json',{cache:'no-store'}).then(function(r){return r.json()}).then(function(c){
    if(!c||!/^https:\/\/[a-z0-9.-]+\/?$/i.test(c.worker||''))return;
    return fetch(c.worker.replace(/\/$/,'')+'/v1/settings').then(function(r){return r.json()}).then(function(s){
      try{localStorage.setItem(KEY,JSON.stringify(s))}catch(e){}apply(s)});
  }).catch(function(){});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
addEventListener('message',function(e){if(e.origin!==location.origin||!e.data||e.data.type!=='TW_PREVIEW')return;apply(e.data.settings)});
})();
