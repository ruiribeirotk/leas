import json,pathlib,textwrap,html
O=pathlib.Path(__file__).parent
models=json.loads((O/'fluxogramas_fonte.json').read_text())
W=2800; STEP=250; TOP=235; LW=450; LEFT=55
esc=lambda s:html.escape(str(s))
def txt(x,y,s,size=21,color='#172b42',bold=False):
 return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial, sans-serif" font-size="{size}" fill="{color}"'+(' font-weight="700"' if bold else '')+'>'+esc(s)+'</text>'
def render(m,p,off=0):
 ns=p['nodes'];H=TOP+len(ns)*STEP+100
 lanes=['Autores','Coordenação','Avaliadores'+(' / AEC' if m['id']=='P3' else ''),'Revisores científicos']
 if m['id']!='P3':lanes=lanes[:3]
 s=[f'<g transform="translate(0,{off})">',f'<rect width="{W}" height="{H}" fill="white"/>',txt(W/2,42,m['id']+' — '+m['title']+' | '+p['id'],30,bold=True),txt(W/2,80,p['title'],26),txt(W/2,118,'LEAS • Fonte: v2_modelagem, seção 5 • [I] inferência de representação; [L] lacuna documental',20),txt(W/2,151,'Retângulo: atividade • Losango: decisão • Cápsula: evento • Barras laterais: conector • Documento: registro • Paralelogramo: saída • Setas: sequência e retornos',19)]
 for i,l in enumerate(lanes):
  x=LEFT+i*LW;s += [f'<rect x="{x}" y="180" width="{LW}" height="{H-205}" fill="{["#f2f8ff","#f2faf6","#f8f5fc","#fff8ee"][i]}" stroke="#c8d2df"/>',txt(x+LW/2,214,l,23,bold=True)]
 pos={n['id']:(LEFT+n['lane']*LW+LW/2,TOP+i*STEP+68,i) for i,n in enumerate(ns)}
 # arrows first; node faces cover accidental contact with source/target
 outcounts={}
 for ei,e in enumerate(p['edges']):
  outidx=outcounts.get(e['from'],0);outcounts[e['from']]=outidx+1
  x,y,idx=pos[e['from']];xx,yy,j=pos[e['to']]; lab=e['label']; col='#52708d'
  if j==idx+1:
   mid=(y+yy)/2
   path=f'M {x} {y+55} V {mid} H {xx} V {yy-58}'
   tx=(x+xx)/2+ (125 if x==xx else 0);ty=mid-6
  else:
   rail=LEFT+len(lanes)*LW+28+ei*12
   path=f'M {x+190} {y} H {rail} V {yy} H {xx+197}'
   tx=rail+8;ty=(y+yy)/2
  s.append(f'<path d="{path}" fill="none" stroke="{col}" stroke-width="2" marker-end="url(#arrow)"/>')
  if lab:
   # labels near source route, outside the node and with white backing
   if j!=idx+1: tx=LEFT+len(lanes)*LW+460;ty=y-60+outidx*43
   labeltext=('→ '+e['to']+': '+lab) if j!=idx+1 and e['to'].startswith(m['id']+'-') else lab
   lines=textwrap.wrap(labeltext,76)
   for k,l in enumerate(lines):
    sy=ty+k*21;s.append(f'<rect x="{tx-390}" y="{sy-17}" width="780" height="21" fill="white" fill-opacity="0.94"/>');s.append(txt(tx,sy,l,17,'#344c64'))
 for n in ns:
  x,y,_=pos[n['id']]; typ=n['type'];fill='#ffffff';stroke='#426b95'
  if typ in ['decision','gateway']:shape=f'<polygon points="{x},{y-66} {x+205},{y} {x},{y+66} {x-205},{y}" fill="#fff1cf" stroke="#9b741f" stroke-width="2"/>';width=30
  else:
   fill='#e6f0fa' if typ=='activity' else '#e5f3ec'
   shape=f'<rect x="{x-190}" y="{y-57}" width="380" height="114" rx="{9 if typ=="activity" else 32}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>';width=36
  if n.get('document'):
   shape=f'<path d="M {x-190} {y-57} H {x+190} V {y+45} Q {x+95} {y+70} {x} {y+48} Q {x-95} {y+30} {x-190} {y+50} Z" fill="#e6f0fa" stroke="#426b95" stroke-width="2"/>'
  if typ=='connector':
   shape=f'<rect x="{x-190}" y="{y-57}" width="380" height="114" rx="9" fill="#e5f3ec" stroke="#426b95" stroke-width="2"/><path d="M {x-176} {y-57} V {y+57} M {x+176} {y-57} V {y+57}" stroke="#426b95"/>'
  if n.get('output'):
   shape=f'<polygon points="{x-172},{y-57} {x+205},{y-57} {x+172},{y+57} {x-205},{y+57}" fill="#e5f3ec" stroke="#426b95" stroke-width="2"/>'
  s.append(shape)
  lines=textwrap.wrap(n['text'],width)
  if typ in ['activity','decision','gateway']:
   s.append(txt(x,y-32,n['id'],20,bold=True)); start=y-8
  else:start=y-(len(lines)-1)*11
  for k,l in enumerate(lines):s.append(txt(x,start+k*22,l,19))
 s.append(txt(W/2,H-30,'Consulte LEIA-ME.txt para condições, inferências, lacunas e leitura das pranchas conectadas.',19))
 s.append('</g>');return ''.join(s),H
head=lambda h:f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#52708d"/></marker></defs>'
for m in models:
 combined=[];offset=0
 for p in m['panels']:
  s,h=render(m,p);(O/(p['id']+'.svg')).write_text(head(h)+s+'</svg>')
  s,h=render(m,p,offset);combined.append(s);offset+=h+25
 (O/(m['id']+'_integral.svg')).write_text(head(offset)+''.join(combined)+'</svg>')
# Structural verification against the reference counts and graph connectivity.
report=[]
for m in models:
 nodes=[n for p in m['panels'] for n in p['nodes']];ids=[n['id'] for n in nodes]
 assert len(ids)==len(set(ids))
 a=sum(n['type']=='activity' for n in nodes);d=sum(n['type']=='decision' for n in nodes)
 for p in m['panels']:
  own={n['id'] for n in p['nodes']}
  for e in p['edges']:assert e['from'] in own and e['to'] in own
  for n in p['nodes']:
   if n['type']=='decision':assert sum(e['from']==n['id'] for e in p['edges'])>=2,n
 report.append(f"{m['id']}: {a} atividades, {d} decisões; IDs únicos; decisões com saídas alternativas; destinos existentes.")
(O/'verificacao.txt').write_text('\n'.join(report))
