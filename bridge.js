function bridge(peak,r,angle){
 const plus=peak*Math.sin(angle),minus=-plus;
 const rms=Math.SQRT2*peak;
 return {plus,minus,diff:plus-minus,rms,power:rms*rms/r};
}
if(typeof module!=='undefined')module.exports=bridge;
