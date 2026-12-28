import {DEFAULT,normalize,edit,changed,distinct,neighbor} from './model.mjs';
const $=s=>document.querySelector(s);
const menu=$('[data-menu]'),nav=$('[data-nav]');menu.hidden=false;menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.dataset.open=String(open)});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.dataset.open==='true'){menu.setAttribute('aria-expanded','false');nav.dataset.open='false';menu.focus()}});
const bench=$('[data-bench]');
if(bench){
 const assets=Object.freeze({arc:new URL('./arc-tile.svg',import.meta.url).href,step:new URL('./step-tile.svg',import.meta.url).href,seed:new URL('./seed-tile.svg',import.meta.url).href});
 const names=Object.freeze({arc:'Arc Field',step:'Step Field',seed:'Seed Field'});
 const params=new URLSearchParams(location.search);let state=normalize({...DEFAULT,motif:params.get('motif')}),history=[],focusIndex=0;
 const buttons=[...document.querySelectorAll('button[data-tile]')],motif=$('#motif'),repeat=$('#repeat'),undo=$('[data-undo]'),status=$('[data-status]');
 function render(){
  motif.value=state.motif;repeat.checked=state.repeat;
  buttons.forEach((button,i)=>{const turn=state.turns[i];button.dataset.turn=String(turn);button.dataset.flip=String(state.flips[i]);button.tabIndex=i===focusIndex?0:-1;button.setAttribute('aria-label','Tile '+(Math.floor(i/4)+1)+', '+(i%4+1)+'; '+turn*90+' degrees'+(state.flips[i]?', mirrored':', not mirrored')+'. Rotate clockwise.');button.querySelector('img').src=assets[state.motif]});
  $('[data-summary]').textContent=names[state.motif]+' / '+(state.repeat?'Synchronized 2×2 repeat':'Independent tiles');
  $('[data-count]').textContent=changed(state)+' of 16 rotated tiles / '+distinct(state)+' distinct orientations / '+state.flips.filter(Boolean).length+' mirrored';
  undo.disabled=history.length===0;
 }
 function apply(action,value,message){const next=edit(state,action,value);if(JSON.stringify(next)===JSON.stringify(state))return;history=[...history,state].slice(-40);state=next;render();status.textContent=message}
 motif.addEventListener('input',()=>apply('motif',motif.value,'Motif changed.'));
 repeat.addEventListener('input',()=>apply('repeat',repeat.checked,repeat.checked?'2×2 repeat synchronized from the upper-left tiles.':'Independent tile editing enabled.'));
 buttons.forEach((button,i)=>{
  button.addEventListener('click',()=>{focusIndex=i;apply('rotate',i,'Tile '+(i+1)+' rotated.');button.focus()});
  button.addEventListener('focus',()=>{focusIndex=i;buttons.forEach((b,j)=>b.tabIndex=j===i?0:-1)});
  button.addEventListener('keydown',e=>{if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.key))return;e.preventDefault();focusIndex=neighbor(i,e.key);buttons[focusIndex].focus()})
 });
 $('[data-mirror]').addEventListener('click',()=>apply('mirror',null,'Board mirrored horizontally.'));
 undo.addEventListener('click',()=>{if(!history.length)return;state=history.pop();render();status.textContent='Previous pattern restored.'});
 $('[data-reset]').addEventListener('click',()=>apply('reset',null,'Original pattern restored.'));render();bench.hidden=false;
}
