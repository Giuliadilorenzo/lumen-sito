(() => {
 const $=s=>document.querySelector(s), form=$('#jform'), status=$('#jstatus'), info=$('#jfeedback');
 const stamp=()=>+new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Rome'}).format(new Date()).replaceAll('-','');
 const days=[...document.querySelectorAll('.jdays details')], key='lumen-gennaio-2027';
 function openDay(){
   const i=days.findIndex(d=>'#'+d.id===location.hash);
   const target=days[i<0?Math.max(0,Math.min(29,stamp()-20270101)):i];
   target.open=true;
   if(i>=0)target.scrollIntoView({block:'start'});
 }
 openDay();window.addEventListener('hashchange',openDay);
 function refresh(save){
   const flags=days.map(d=>{const done=d.querySelector('input').checked;d.classList.toggle('done',done);return done});
   const n=flags.filter(Boolean).length;
   $('#jcount').textContent=n+' su 30';$('.jprogress progress').value=n;
   if(save)try{localStorage.setItem(key,JSON.stringify(flags))}catch{$('#jlocal').textContent='Salvataggio non disponibile in questo browser.'}
   if(save)info.textContent=n===30?'Trenta giorni! Ora scegli cosa portare con te a febbraio.':'';
 }
 let flags=[];try{flags=JSON.parse(localStorage.getItem(key)||'[]')||[]}catch{}
 days.forEach((d,i)=>{const box=d.querySelector('input');box.checked=flags[i]===true;box.onchange=()=>refresh(true)});refresh(false);
 $('#jreset').onclick=()=>{if(confirm('Cancellare le spunte di tutti i giorni?')){days.forEach(d=>d.querySelector('input').checked=false);refresh(true)}};
 let state;
 window.addEventListener('beforeprint',()=>{state=days.map(d=>d.open);days.forEach(d=>d.open=true)});
 window.addEventListener('afterprint',()=>days.forEach((d,i)=>d.open=state?.[i]||false));
 $('#jprint').onclick=()=>window.print();
 $('#jshare').onclick=async()=>{const url='https://ehilumen.com/gennaio/?utm_source=passaparola&utm_medium=share&utm_campaign=kakebo27';try{
 if(navigator.share)await navigator.share({text:'Facciamo i conti insieme? Proviamo il Kakebo per 30 giorni.',url});
 else{await navigator.clipboard.writeText(url);info.textContent='Link copiato!'}}catch(e){if(e.name!=='AbortError')info.textContent='Copia questo link: https://ehilumen.com/gennaio/'}};
 if(stamp()>20270130){form.hidden=true;$('.jcard h3').textContent='Prova al tuo ritmo.';$('.jcard>p').textContent='Le iscrizioni sono chiuse. Il PDF e le attività restano disponibili.';$('.jhero .jbutton').textContent='Prendi il PDF ↓';$('.jfiles a:last-child').hidden=true}
 form.addEventListener('submit',async e=>{
   e.preventDefault();const button=form.querySelector('button');if(button.disabled)return;
   button.disabled=true;status.textContent='Un attimo…';
   try{
    if(form.elements.lumen_vuoto)form.elements.lumen_vuoto.value='';
    const res=await fetch(form.action,{method:'POST',body:new FormData(form)});
    const data=await res.json();if(!res.ok||!data.ok)throw Error();
    form.reset();form.hidden=true;status.textContent=data.sent?'Ci sei! Controlla la posta o scarica subito il PDF qui sotto.':'Iscrizione registrata. Scarica subito il kit qui sotto, la mail di conferma non è partita.';
    status.focus();window.lumenTrack?.('CompleteRegistration',{content_name:'gennaio-2027'});
   }catch{status.textContent='Iscrizione non confermata. Riprova o scrivi a ciao@ehilumen.com. Puoi già scaricare il PDF.'}
   finally{button.disabled=false}
 });
})();