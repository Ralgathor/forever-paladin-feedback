const fs=require('fs');const h=fs.readFileSync(process.argv[2],'utf8');
const grab=(name,open,close)=>{const i=h.indexOf('const '+name+'=');let j=h.indexOf(open,i),d=0,k=j;for(;k<h.length;k++){if(h[k]===open)d++;else if(h[k]===close){d--;if(!d)break;}}return eval('('+h.slice(j,k+1)+')');};
const RAW_BETA=grab('RAW_BETA','[',']'),PROPOSED=grab('PROPOSED','{','}'),PROPOSED_NEW=grab('PROPOSED_NEW','[',']');
const mk=new Function('RAW_BETA','PROPOSED','PROPOSED_NEW','m',h.slice(h.indexOf('function makeTalents(m){')+'function makeTalents(m){'.length,h.indexOf('function setTalents')).replace(/}\s*$/,''));
const out={};for(const m of ['beta','prop'])out[m]=mk(RAW_BETA,PROPOSED,PROPOSED_NEW,m).map(t=>({key:t.key,name:t.name,tree:t.tree,tier:t.tier,col:t.col,ranks:t.ranks,req:t.req||null}));
fs.writeFileSync(process.argv[3],JSON.stringify(out));
