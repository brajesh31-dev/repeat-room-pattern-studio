export const MOTIFS=Object.freeze(['arc','step','seed']);
export const DEFAULT=Object.freeze({motif:'arc',repeat:false,turns:Object.freeze(Array(16).fill(0)),flips:Object.freeze(Array(16).fill(false))});
const orientation=n=>Number.isInteger(n)&&n>=0&&n<=3?n:0;
export function normalize(raw={}){
 const value=raw&&typeof raw==='object'?raw:{};
 const turns=Array.from({length:16},(_,i)=>orientation(Array.isArray(value.turns)?value.turns[i]:0));
 const flips=Array.from({length:16},(_,i)=>Array.isArray(value.flips)&&value.flips[i]===true);
 const repeat=value.repeat===true;
 if(repeat)for(let i=0;i<16;i++){const j=(Math.floor(i/4)%2)*4+i%2;turns[i]=turns[j];flips[i]=flips[j]}
 return {motif:MOTIFS.includes(value.motif)?value.motif:DEFAULT.motif,repeat,turns,flips}
}
export function edit(raw,action,value){
 const state=normalize(raw);
 if(action==='motif')return normalize({...state,motif:value});
 if(action==='repeat')return normalize({...state,repeat:value===true});
 if(action==='reset')return normalize(DEFAULT);
 if(action==='mirror'){
  const turns=[],flips=[];
  for(let i=0;i<16;i++){const j=Math.floor(i/4)*4+3-i%4;turns.push((4-state.turns[j])%4);flips.push(!state.flips[j])}
  return normalize({...state,turns,flips})
 }
 if(action!=='rotate'||!Number.isInteger(value)||value<0||value>=16)return state;
 const i=value,turns=[...state.turns],flips=[...state.flips],next=(turns[i]+1)%4;
 if(state.repeat){const row=Math.floor(i/4)%2,col=i%2;for(let j=0;j<16;j++)if(Math.floor(j/4)%2===row&&j%2===col){turns[j]=next;flips[j]=flips[i]}}
 else turns[i]=next;
 return normalize({...state,turns,flips})
}
export function distinct(state){return new Set(normalize(state).turns).size}
export function changed(state){return normalize(state).turns.filter(n=>n!==0).length}
export function neighbor(i,key){if(!Number.isInteger(i)||i<0||i>15)return 0;const r=Math.floor(i/4),c=i%4;if(key==='ArrowRight')return r*4+(c+1)%4;if(key==='ArrowLeft')return r*4+(c+3)%4;if(key==='ArrowDown')return ((r+1)%4)*4+c;if(key==='ArrowUp')return ((r+3)%4)*4+c;return i}
