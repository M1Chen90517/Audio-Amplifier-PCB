const bridge=require('./bridge'),assert=require('node:assert/strict');
let count=0;
for(const r of [8,16,32])for(const a of [0,0.1,0.25,0.5,1,1.5,2]){
 let sum=0;
 for(let i=0;i<360;i++){
  const s=bridge(a,r,i*Math.PI/180);
  assert.equal(s.plus+s.minus,0);
  assert(Math.abs(s.diff)<=2*a);
  sum+=s.diff*s.diff/r;
  count++;
 }
 assert(Math.abs(sum/360-bridge(a,r,0).power)<1e-10);
}
console.log('PASS',count,'samples across 21 ideal sine cases');
