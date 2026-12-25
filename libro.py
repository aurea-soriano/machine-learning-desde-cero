"""Genera un libro HTML autónomo a partir de los notebooks ejecutados."""
from pathlib import Path
from html import escape
from base64 import b64encode
import os
import markdown
import nbformat

os.chdir(Path(__file__).resolve().parent)
def md(s):
    return markdown.markdown(s,extensions=['tables','fenced_code'])
def gif(nombre):
    raw = b64encode(Path(f'figuras/{nombre}.gif').read_bytes()).decode()
    return f'<img alt="Animación de {nombre}" src="data:image/gif;base64,{raw}">'
paginas = []
def pagina(titulo,cuerpo):
    paginas.append((titulo,cuerpo))

pagina('Cómo usar este libro',"""<h1>Machine Learning clásico</h1>
<p class="intro">De la primera predicción a un experimento reproducible con datos del Perú.</p>
<p>Empieza por la práctica 00 o elige un capítulo en el índice. Abre los bloques de código para ver cómo se obtuvo cada resultado. Los ejemplos de Python se ejecutan en los notebooks del repositorio.</p>
<h2>Laboratorio de decisiones</h2>
<p>Un sistema marca una pieza como defectuosa cuando su probabilidad alcanza el umbral. Una falsa alarma cuesta 1 y omitir un defecto cuesta 8. Mueve el control y busca el menor costo posible en estas ocho piezas simuladas.</p>
<div class="lab"><label>Umbral <b id="u"></b><input id="slider" type="range" min="0" max="100" value="50"></label>
<div id="piezas"></div><p id="saldo" aria-live="polite"></p></div>
<details><summary>Ver una solución</summary>Con un umbral de 0,20 se detectan los tres defectos y se generan dos falsas alarmas. El costo es 2. Por encima de 0,22 se pierde al menos un defecto.</details>
<h2>¿Qué aprende un modelo?</h2><p>Las líneas verticales unen cada dato con su predicción. Observa cómo se acortan al actualizar los pesos.</p>"""+gif('gradiente'))
pagina('Fundamentos matemáticos',md(Path('MATEMATICA.md').read_text()))
for ruta in sorted(Path('notebooks').glob('*.ipynb')):
    n = ruta.name[:2]
    libro = nbformat.read(ruta,4)
    titulo = libro.cells[0].source.splitlines()[0][2:]
    partes = []
    for i,c in enumerate(libro.cells):
        if c.cell_type=='markdown':
            partes.append(md(c.source))
            if i==0 and n in ['11','13','15']:
                partes.append(gif({'11':'gradiente','13':'frontera','15':'centroides'}[n]))
        else:
            partes.append('<details><summary>Ver código Python · '+str(c.execution_count)+'</summary><pre>'+escape(c.source)+'</pre></details>')
            for out in c.outputs:
                if out.output_type=='stream':
                    partes.append('<pre class="out">'+escape(out.text)+'</pre>')
                else:
                    partes.append('<img alt="Resultado de '+escape(titulo)+'" src="data:image/png;base64,'+out.data['image/png']+'">')
    if n in ['18','19']:
        partes.append(md(Path('datos/README.md').read_text()))
    pagina(n+' · '+titulo,''.join(partes))
for nombre,archivo in [('Investigación','INVESTIGACION'),('Proyecto final','PROYECTO')]:
    pagina(nombre,md(Path(archivo+'.md').read_text()))
html="""<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Machine Learning clásico · Libro de prácticas</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#faf9f5;color:#183347;font:17px/1.6 system-ui}aside{position:fixed;width:300px;height:100vh;overflow:auto;padding:22px 16px;background:#112f40;color:white}aside strong,small{letter-spacing:.12em;font-size:12px;font-weight:700}a{color:#00675e}nav a{display:block;color:#e4f1f0;text-decoration:none;padding:8px;font-size:14px;border-radius:6px;margin:3px 0}nav a:hover,nav a.activo{background:#245368;color:#ffdfa6}#busca{width:100%;padding:11px;border:0;border-radius:6px;margin:16px 0;font-size:16px}
main{margin-left:300px;padding:45px 6vw;max-width:1180px}h1,h2{font-family:Georgia,serif;line-height:1.13;letter-spacing:-.02em}h1{font-size:clamp(32px,4vw,56px);margin:22px 0}h2{font-size:29px;margin-top:36px}small,.intro{color:#067269}.intro{font-size:21px}img{display:block;max-width:100%;margin:22px auto;border-radius:10px}
pre{overflow:auto;font:14px/1.6 monospace;background:#102e3f;color:white;padding:18px;border-radius:8px}
.out,.lab{background:#e1efec;color:#153e43;border-left:4px solid #0d8075}
.lab{padding:20px}input[type=range]{width:100%;accent-color:#0d8075}
#piezas{display:flex;flex-wrap:wrap;gap:6px}#piezas span{background:white;padding:6px 9px;border-radius:6px;font-size:14px}#piezas .err{background:#ffcfb3;color:#712d0b}
summary{cursor:pointer;color:#00675e;font-weight:600}details{margin:20px 0}table{display:block;overflow:auto;border-collapse:collapse;font-size:15px}td,th{padding:10px;border:1px solid #cedbd8;text-align:left}th{background:#e2edeb}
footer{display:flex;justify-content:space-between;border-top:1px solid #b5c8c5;padding-top:20px;margin:32px 0}button{background:#046961;color:white;border:none;border-radius:6px;padding:12px 17px;cursor:pointer;font-size:15px}button:disabled{opacity:.35}#menu{display:none}
@media(max-width:800px){aside{display:none;position:relative;width:100%;height:50vh}aside.abierto{display:block}main{margin:0;padding:22px}#menu{display:block;margin:14px 22px}body{font-size:16px}}
@media print{aside,footer,#menu{display:none}main{margin:0;padding:0}}
</style><body><button id="menu">☰ Índice</button><aside><strong>ML CLÁSICO / 21 PRÁCTICAS</strong>
<input id="busca" type="search" aria-label="Buscar en capítulos" placeholder="Buscar tema o algoritmo"><nav>"""
html+=''.join(f'<a href="#p{i}">{escape(t)}</a>' for i,(t,_) in enumerate(paginas))
html+='</nav></aside><main><small id="avance"></small>'
html+=''.join(f'<article hidden>{s}</article>' for _,s in paginas)
html+="""<footer><button id="prev">← Anterior</button><button id="next">Siguiente →</button></footer></main>
<script>
const $=s=>document.querySelector(s),caps=[...document.querySelectorAll('article')],links=[...document.querySelectorAll('nav a')];
let pos=0;
function abrir(){
pos=Math.max(0,Math.min(caps.length-1,Number(location.hash.slice(2))||0));pos=Math.floor(pos);
caps.forEach((el,i)=>{el.hidden=i!==pos;links[i].classList.toggle('activo',i===pos)});
$('#avance').textContent='LECTURA '+(pos+1)+' / '+caps.length;
$('#prev').disabled=!pos;$('#next').disabled=pos===caps.length-1;
$('aside').classList.remove('abierto');$('aside').scrollTop=Math.max(0,links[pos].offsetTop-230);window.scrollTo(0,0)}
window.onhashchange=abrir;
$('#menu').onclick=()=>$('aside').classList.toggle('abierto');
$('nav').onclick=()=>$('aside').classList.remove('abierto');
$('#next').onclick=()=>location.hash='p'+(pos+1);
$('#prev').onclick=()=>location.hash='p'+(pos-1);
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
$('#busca').oninput=e=>links.forEach((a,i)=>a.hidden=!norm(caps[i].textContent+' '+a.textContent).includes(norm(e.target.value)));
function mover(){
let u=$('#slider').value/100,fp=0,fn=0;$('#u').textContent=u.toFixed(2);
$('#piezas').innerHTML=[.04,.12,.18,.22,.31,.46,.65,.92].map((p,i)=>{
let y=[3,6,7].includes(i),pred=p>=u;fp+=Number(!y&&pred);fn+=Number(y&&!pred);
return '<span class="'+(y!==pred?'err':'')+'">'+p.toFixed(2)+' · '+(y?'Defecto':'Sana')+' '+(pred===y?'✓':'×')+'</span>'}).join('');
$('#saldo').textContent=fp+' falsas alarmas · '+fn+' defectos omitidos · Costo total '+(fp+8*fn)}
$('#slider').oninput=mover;mover();abrir()
</script></body></html>"""
Path('index.html').write_text(html.replace('*{box-sizing','[hidden]{display:none!important}*{box-sizing'),encoding='utf8')
