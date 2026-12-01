import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.dirname(fileURLToPath(import.meta.url));
const library=process.argv.includes('--library');
const query=process.argv.slice(2).filter(x=>x!=='--library').join(' ').trim().toLowerCase();
if(!query){console.error('Usage: node asset-search.mjs "关键词"');process.exit(1);}
const source=path.join(root,'.local/asset-sources.json');
const terms=query.split(/[\s,，]+/).filter(Boolean);
if(library){
 const libraryFile=path.join(root,'.local/reference-libraries.json');
 if(!fs.existsSync(libraryFile)){console.log('本机尚无参考合集索引。');process.exit(0);}
 const results=JSON.parse(fs.readFileSync(libraryFile,'utf8')).flatMap(x=>x.entries).filter(x=>terms.some(t=>(x.name+' '+x.file).toLowerCase().includes(t))).slice(0,10);
 console.log(JSON.stringify(results.map(x=>({...x,status:'UNREVIEWED_LIBRARY_REFERENCE'})),null,2));
 process.exit(0);
}
const data=fs.existsSync(source)?JSON.parse(fs.readFileSync(source,'utf8')):{assets:[]};
const sharedDir=path.join(root,'.rulesync/skills');
for(const name of fs.readdirSync(sharedDir)){
 const file=path.join(sharedDir,name,'SKILL.md');
 if(!fs.existsSync(file))continue;
 data.assets.push({id:'shared-'+name,name,displayTitle:fs.readFileSync(file,'utf8').match(/^#\s+([^\r\n]+)/m)?.[1]||name,kind:'shared-skill',tool:'Shared',source:file,flags:[],hash:'shared-'+name,inShared:'SHARED_SOURCE',archived:false});
}
for(const name of fs.readdirSync(path.join(root,'shared/agents'))){
 const file=path.join(root,'shared/agents',name);
 if(!name.endsWith('.md'))continue;
 data.assets.push({id:'role-'+name,name,displayTitle:fs.readFileSync(file,'utf8').match(/^#\s+([^\r\n]+)/m)?.[1]||name,kind:'role-reference',tool:'Shared',source:file,flags:[],hash:'role-'+name,inShared:'SHARED_SOURCE',archived:false});
}
const rows=data.assets.filter(x=>!x.flags.includes('POSSIBLE_SECRET')&&!x.flags.includes('SENSITIVE_FILE')).map(x=>{
 const hay=(x.name+' '+(x.displayTitle||'')+' '+x.tool+' '+path.basename(x.source)).toLowerCase();
 const matched=terms.filter(t=>hay.includes(t));
 if(!matched.length)return null;
 return{x,score:matched.length*20+(x.name.toLowerCase()===query?30:0)+(x.inShared==='SHARED_SOURCE'?40:x.inShared==='EXACT_CONTENT'?8:0)-(x.archived?15:0)-(x.ownership==='managed'?5:0)};
}).filter(Boolean).sort((a,b)=>b.score-a.score);
const seen=new Set();const chosen=[];
for(const {x} of rows){const key=x.kind+':'+x.hash;if(seen.has(key))continue;seen.add(key);chosen.push({id:x.id,name:x.name,title:x.displayTitle,kind:x.kind,tool:x.tool,status:x.archived?'ARCHIVED_REFERENCE':x.inShared==='SHARED_SOURCE'?'SHARED_SOURCE':x.inShared==='EXACT_CONTENT'?'ALREADY_IN_SHARED':'REFERENCE_ONLY',source:x.source,flags:x.flags});if(chosen.length===10)break;}
if(chosen.length){console.log(JSON.stringify(chosen,null,2));}else{console.log('当前本机索引未命中。可查看shared/asset-index.md，或按需查询已登记的大型参考合集；不要全量加载。');}
