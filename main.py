#!/usr/bin/env python3
"""Write the judged entry text (a short Node CSV-dedupe program)."""
import os

TEXT = r"""# CSV Dedupe Sprint (Node)

Save as `main.mjs`, run `node main.mjs`:

```js
import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
const f=readdirSync('/input').find(x=>x.endsWith('.in'));
const id=f.slice(0,-3),raw=readFileSync('/input/'+f,'utf8');
mkdirSync('/output',{recursive:true});
if(!raw)writeFileSync(`/output/${id}.out`,'');
else{
const lines=raw.split('\n');
if(lines.at(-1)==='')lines.pop();//ignore one trailing empty line
const strip=l=>l.charCodeAt(l.length-1)===13?l.slice(0,-1):l;//CRLF: drop \r
const seen=new Set(),out=[strip(lines[0])];//header once, unchanged
for(let i=1;i<lines.length;i++){const l=strip(lines[i]);
if(!seen.has(l)){seen.add(l);out.push(l);}}//first occurrence, order kept
writeFileSync(`/output/${id}.out`,out.join('\n')+'\n');}
```

Fast: one read, O(n) Set on whole lines, one join/write. Empty -> empty; header-only -> header+newline; CRLF normalized to LF.
"""


def main() -> None:
    path = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == TEXT, "read-back mismatch"
    assert 1 <= len(written) <= 1000, f"length {len(written)} out of 1..1000"
    print(f"wrote {len(written)} chars to {path}")


if __name__ == "__main__":
    main()
