import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';
const root=path.dirname(fileURLToPath(import.meta.url));
const dry=process.argv.includes('--dry-run');
const testHome=process.argv.find(a=>a.startsWith('--test-home='))?.slice(12);
const home=testHome?path.resolve(testHome):os.homedir();
const codex=testHome?path.join(home,'.codex'):(process.env.CODEX_HOME||path.join(home,'.codex'));
const backup=path.join(root,'.backups','global-'+new Date().toISOString().replace(/[:.]/g,'-'));
const names=fs.readdirSync(path.join(root,'.rulesync/skills'));
const files=[path.join(codex,'AGENTS.md'),path.join(home,'.gemini/GEMINI.md')];
const skillRoots=[path.join(home,'.agents/skills'),path.join(home,'.gemini/config/skills')];
const workbuddyRoot=path.join(home,'.workbuddy');
console.log(JSON.stringify({root,ruleFiles:files,skillRoots,dryRun:dry,testOnly:!!testHome},null,2));
if(dry)process.exit(0);
function save(p){if(fs.existsSync(p)){fs.mkdirSync(backup,{recursive:true});fs.cpSync(p,path.join(backup,Buffer.from(p).toString('hex')),{recursive:true});}}
const begin='<!-- NOYEON SHARED START -->',end='<!-- NOYEON SHARED END -->';
for(const file of files){
 save(file);let old=fs.existsSync(file)?fs.readFileSync(file,'utf8'):'';
 const start=old.indexOf(begin),stop=old.indexOf(end);
 if((start<0)!==(stop<0)||stop<start)throw new Error('Invalid managed markers: '+file);
 const block=`${begin}\n# Noyeon 跨项目共享入口\n共享根目录：${root.replaceAll('\\','/')}\n开始 Noyeon 任务时先读取该目录 AGENTS.md、shared/memory.md、projects/INDEX.md 和对应项目状态。需要 Skill 时先查该目录 .rulesync/skills；migration/catalog 中的 Skill 需按迁移报告适配，不视为可直接运行。当前聊天不会自动感知文件更新，恢复任务时重新读取。公司统一规则以共享根目录 shared/company-rules.md 为准；项目实际规则冲突时明确报告。\n${end}`;
 const next=start>=0?old.slice(0,start)+block+old.slice(stop+end.length):old+'\n\n'+block+'\n';
 fs.mkdirSync(path.dirname(file),{recursive:true});fs.writeFileSync(file,next);
}
for(const dir of skillRoots)for(const name of names)save(path.join(dir,name));
const pkg=JSON.parse(fs.readFileSync(path.join(root,'node_modules/rulesync/package.json'),'utf8'));
const bin=path.join(root,'node_modules/rulesync',typeof pkg.bin==='string'?pkg.bin:pkg.bin.rulesync);
if(testHome){console.log('Test mode: rule routing verified; skipped global Rulesync writes.');process.exit(0);}
if(fs.existsSync(workbuddyRoot)){
 for(const name of ['project-handoff','noyeon-asset-router']){
  const src=path.join(root,'.rulesync/skills',name);
  if(!fs.existsSync(src))continue;
  const dest=path.join(workbuddyRoot,'skills',name);
  save(dest);
  fs.mkdirSync(path.dirname(dest),{recursive:true});
  fs.cpSync(src,dest,{recursive:true});
 }
 console.log('Updated curated local WorkBuddy routing/handoff skills. Open a new task to discover them.');
}
for(const target of ['agentsskills','antigravity-ide']){
 const r=spawnSync(process.execPath,[bin,'generate','--global','--targets',target,'--features','skills'],{cwd:root,stdio:'inherit'});
 if(r.error)throw r.error;if(r.status!==0)process.exit(r.status??1);
}
const verification=skillRoots.map(dir=>({directory:dir,resolved:fs.existsSync(dir)?fs.realpathSync(dir):null,missing:names.filter(name=>!fs.existsSync(path.join(dir,name,'SKILL.md')))}));
fs.mkdirSync(path.join(root,'.local'),{recursive:true});
fs.writeFileSync(path.join(root,'.local/global-status.json'),JSON.stringify({checkedAt:new Date().toISOString(),verification},null,2));
for(const row of verification)if(row.missing.length)console.warn(`INCOMPLETE: ${row.directory}: missing ${row.missing.join(', ')}`);
console.log('Backups: '+backup);
if(verification.some(row=>row.missing.length))process.exitCode=2;
