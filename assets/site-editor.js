(function(){'use strict';
var $=function(i){return document.getElementById(i)};
function show(v){$('viewStats').classList.toggle('hidden',v!=='stats');$('viewEdit').classList.toggle('hidden',v!=='edit');
 $('tabStats').classList.toggle('on',v==='stats');$('tabEdit').classList.toggle('on',v==='edit');if(v==='edit')load()}
$('tabStats').onclick=function(){show('stats')};$('tabEdit').onclick=function(){show('edit')};
function val(){return{heroTitle:$('eTitle').value.trim(),heroDesc:$('eDesc').value.trim(),accent:$('eAccent').value,
 bannerOn:$('eBannerOn').checked,bannerText:$('eBanner').value.trim(),wa:$('eWa').value.replace(/\D/g,''),phone:$('ePhone').value.replace(/\D/g,'')}}
function fill(s){s=s||{};$('eTitle').value=s.heroTitle||'';$('eDesc').value=s.heroDesc||'';$('eAccent').value=s.accent||'#06ddd8';
 $('eBannerOn').checked=!!s.bannerOn;$('eBanner').value=s.bannerText||'';$('eWa').value=s.wa||'';$('ePhone').value=s.phone||''}
function preview(){var f=$('ePreview');try{f.contentWindow.postMessage({type:'TW_PREVIEW',settings:val()},location.origin)}catch(e){}}
['eTitle','eDesc','eAccent','eBannerOn','eBanner','eWa','ePhone'].forEach(function(i){$(i).addEventListener('input',preview);$(i).addEventListener('change',preview)});
$('ePreview').addEventListener('load',function(){setTimeout(preview,400)});
var loaded=false;
function load(){var a=window.TWAuth&&window.TWAuth.get();if(!a||!a.worker){$('eMsg').textContent='Bağlantı hazırlanıyor, birkaç saniye sonra tekrar dene.';return}
 if(loaded)return;
 fetch(a.worker+'/v1/settings',{cache:'no-store'}).then(function(r){return r.json()}).then(function(s){loaded=true;fill(s);preview()}).catch(function(){$('eMsg').textContent='Sunucuya ulaşılamadı.'})}
function save(body,ok){var a=window.TWAuth.get();$('eMsg').textContent='Kaydediliyor...';
 fetch(a.worker+'/v1/settings',{method:'POST',headers:{'Authorization':'Bearer '+a.key,'Content-Type':'application/json'},body:JSON.stringify(body)})
 .then(function(r){return r.json().then(function(j){if(!r.ok)throw Error(j.error||r.status);return j})})
 .then(function(){$('eMsg').textContent=ok;try{localStorage.removeItem('tw-site-settings')}catch(e){}})
 .catch(function(e){$('eMsg').textContent='Kaydedilemedi: '+e.message})}
$('ePublish').onclick=function(){var v=val();if(v.wa&&v.wa.length<10||v.phone&&v.phone.length<10){$('eMsg').textContent='Numara en az 10 haneli olmalı.';return}save(v,'✓ Yayınlandı. Site birkaç saniyede güncellenir.')};
$('eReset').onclick=function(){if(!confirm('Tüm değişiklikler silinip site orijinal haline dönsün mü?'))return;fill({});save({},'✓ Orijinale dönüldü.');preview()};
})();
