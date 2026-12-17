import os

ENTRY = """// main.mjs: one pass, one Set lookup per row, first occurrence wins.
import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
const file=readdirSync('/input').find(f=>f.endsWith('.in'));
const lines=readFileSync(`/input/${file}`,'utf8').split('\\n');
if(lines.at(-1)==='')lines.pop(); // final newline, not a row
if(lines.length>1&&(lines.at(-1)===''||lines.at(-1)==='\\r'))lines.pop(); // trailing empty line
const seen=new Set(),out=[];
for(let i=0;i<lines.length;i++){
  const raw=lines[i],row=raw.endsWith('\\r')?raw.slice(0,-1):raw; // CRLF -> LF
  if(i===0){out.push(row);continue;} // header once, unchanged, not in seen
  const before=seen.size;seen.add(row);
  if(seen.size>before)out.push(row); // first occurrence, order kept
}
mkdirSync('/output',{recursive:true});
writeFileSync(`/output/${file.slice(0,-3)}.out`,out.length?out.join('\\n')+'\\n':'');"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
