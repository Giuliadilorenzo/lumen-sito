/* Apertura della home: cento fili sono cento clic. Al nodo quasi tutti cadono, pochi arrivano in fondo. */
(function(){
var c=document.getElementById('fili');if(!c||!c.getContext)return;
var x=c.getContext('2d'),box=c.parentNode,btn=document.getElementById('sciogli'),num=document.getElementById('fili-n'),arr=box.querySelector('.ap-2');
var fermo=matchMedia('(prefers-reduced-motion:reduce)').matches,N=100,W,H,k=0,meta=0,t=0,vivo=true,mx=-1;
var seme=7;function r(){seme=(seme*16807)%2147483647;return seme/2147483647}
var F=[];for(var i=0;i<N;i++)F.push({i:i,a:r(),b:r(),f:r()*6.28,v:.5+r()*.8});
var PRIMA=[47,62],DOPO=[47,62,33,55,71]; // esempio dichiarato in pagina: da 2 a 5 ordini su 100
function misura(){var d=Math.min(devicePixelRatio||1,2);W=box.clientWidth;H=box.clientHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);
var n=nodo();btn.style.left=(n.x-Math.min(W*.085,H*.2)*.7)+'px';btn.style.top=(n.y+Math.min(W*.085,H*.2)*1.62+40)+'px';arr.style.top=(n.y-arr.offsetHeight-H*.05)+'px'}
function nodo(){return{x:W*(W<860?.42:.5),y:H*(W<860?.4:.42)}}
function filo(f,passa){
var n=nodo(),s=(f.i+.5)/N,o=fermo?0:Math.sin(t*f.v+f.f),y0=H*.02+s*H*.8,g=(s-.5)*H*.05*(1+k*2.4),
 R=Math.min(W*.085,H*.2)*(.62+.5*f.a)*(1-k),L=Math.min(W*.085,H*.2)*1.02;
x.beginPath();x.moveTo(-10,y0+o*5);
x.bezierCurveTo(W*.2,y0+o*9,n.x-W*.24,n.y+g+o*2,n.x-L,n.y+g);
// il nodo: due anelli, uno sopra e uno sotto, che si chiudono quando lo si scioglie
var P=[];for(var q0=0;q0<=56;q0++){var u=q0/56,e=Math.sin(Math.PI*u);
 P.push([n.x+(2*u-1)*L+R*1.5*e*Math.sin(4*Math.PI*u)+(f.b-.5)*R*.3*e,n.y+g*Math.cos(Math.PI*u)+(u<.5?-1:1)*R*.72*(1-Math.cos(4*Math.PI*u))+o*2*e])}
for(var m=1;m<56;m++)x.quadraticCurveTo(P[m][0],P[m][1],(P[m][0]+P[m+1][0])/2,(P[m][1]+P[m+1][1])/2);
var ex=n.x+L,ey=n.y-g;
if(passa){var yf=n.y+(DOPO.indexOf(f.i)-1)*H*.024*(1+k);x.bezierCurveTo(ex+W*.1,ey+o*3,W*.86,yf-o*3,W+10,yf)}
else{var q=f.a*.72+s*.28,xf=ex+W*.015+q*(W*.93-ex),l=H*(1.02-.28*f.b*f.b);
x.bezierCurveTo(ex+(xf-ex)*.8,ey,xf+o*3,n.y+H*.06,xf+o*5,n.y+H*.32);x.lineTo(xf+o*9,l+H*.06)}
x.stroke()}
function disegna(){
x.clearRect(0,0,W,H);x.lineCap='round';
var gr=x.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#BAD6F1');gr.addColorStop(.5,'#BAD6F1');gr.addColorStop(.97,'#BAD6F118');
var vivi=meta?DOPO:PRIMA;
F.forEach(function(f){if(vivi.indexOf(f.i)<0){x.strokeStyle=gr;x.globalAlpha=.34+.5*f.b;x.lineWidth=W<860?1:1.35;filo(f,false)}});
x.globalAlpha=1;x.strokeStyle='#FF4B2B';x.lineWidth=W<860?2.6:3.6;vivi.forEach(function(i){filo(F[i],true)})}
var ult=0;function giro(ora){if(!vivo)return;var d=Math.min(.05,(ora-ult)/1000||0);ult=ora;t+=d*1.1;k+=(meta-k)*Math.min(1,d*4);disegna();requestAnimationFrame(giro)}
btn.addEventListener('click',function(){meta=meta?0:1;btn.textContent=meta?'Rifai il nodo':'Sciogli il nodo';num.textContent=meta?'5 ordini':'2 ordini';if(fermo){k=meta;disegna()}});
new ResizeObserver(function(){misura();disegna()}).observe(box);misura();
if(fermo)disegna();else new IntersectionObserver(function(e){var era=vivo;vivo=e[0].isIntersecting;if(vivo&&(!era||!ult))requestAnimationFrame(giro)}).observe(box);
})();
