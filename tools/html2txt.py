"""html2txt.py IN.htm OUT.txt — EDGAR HTML -> grep-friendly text (tables as ' | ' rows, one block per line)."""
import sys, html.parser, re
BLOCK = {'p','div','br','tr','li','h1','h2','h3','h4','h5','h6','table','section'}
class P(html.parser.HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.out=[]; s.cell=False; s.skip=0
    def handle_starttag(s,t,a):
        if t in ('script','style'): s.skip+=1
        if t in BLOCK: s.out.append('\n')
        if t in ('td','th'): s.out.append(' | ')
    def handle_endtag(s,t):
        if t in ('script','style'): s.skip=max(0,s.skip-1)
        if t in BLOCK: s.out.append('\n')
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
p=P(); p.feed(open(sys.argv[1],encoding='utf-8',errors='ignore').read())
t=''.join(p.out).replace('\xa0',' ')
t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'( \| )+(\s*\| )*',' | ',t); t=re.sub(r'\n\s*\n+','\n',t)
open(sys.argv[2],'w').write(t); print(sys.argv[2], len(t), 'chars')
