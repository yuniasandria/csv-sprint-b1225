import os

ENTRY = r'''import {readFileSync,mkdirSync,writeFileSync} from 'node:fs';
const id=process.argv[2];
const text=readFileSync(`/input/${id}.in`,'utf8');
const lines=text.split('\n');
if(lines.at(-1)==='')lines.pop();
mkdirSync('/output',{recursive:true});
if(!lines.length){writeFileSync(`/output/${id}.out`,'');process.exit(0);}
const seen=new Set();
const out=[lines[0]];
for(let i=1;i<lines.length;i++){
 const row=lines[i];
 if(!seen.has(row)){seen.add(row);out.push(row);}
}
writeFileSync(`/output/${id}.out`,out.join('\n')+'\n');
'''

entry_text = ENTRY if ENTRY.endswith("\n") else ENTRY + "\n"
out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
parent = os.path.dirname(out)
if parent:
    os.makedirs(parent, exist_ok=True)
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(entry_text)
