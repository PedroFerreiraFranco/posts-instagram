"""Gera as lâminas de um carrossel 1080x1350 na identidade do @pedrofranco_dev.
Preparo: npm i @fontsource/poppins @fontsource-variable/inter (nesta pasta), pip install playwright opencv-python-headless numpy
Uso: python3 modelo/faz.py <pasta do post>. A pasta tem um laminas.py com a lista L (uma string por lâmina); as imagens saem na mesma pasta.
Para um post novo, crie a pasta com o seu laminas.py. Se o Chrome não estiver em /usr/bin/google-chrome, defina CHROME.
Funções prontas: tit (título com 2ª linha em gradiente), item (linha numerada), classe c (cartão), g (gradiente), v (verde), s (cinza), fonte (linha pequena, só na capa se precisar), barra (percentagem), lista, texto, nota, capa (número em destaque), fecho (convite e site).
Regras: a última lâmina leva sempre pedroffranco.com; as fontes vão na legenda; a foto (recorte.png) é opcional e aparece no máximo uma vez por post."""
import os,sys
AQUI=os.path.dirname(os.path.abspath(__file__)); SAIDA=os.path.abspath(sys.argv[1])
from playwright.sync_api import sync_playwright
import cv2, numpy as np, math
P=f"file://{AQUI}/node_modules/"
css=f'''<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="{P}@fontsource/poppins/800.css"><link rel="stylesheet" href="{P}@fontsource-variable/inter/index.css"><style>
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;background:#040507;color:#f4f7ff;position:relative;font-family:"Inter Variable"}}
.a{{position:absolute}}.t{{font-family:Poppins;font-weight:800;letter-spacing:-.045em;line-height:1.02}}
.g{{background:linear-gradient(100deg,#14F7A1,#22D3EE 55%,#7C8CFF);-webkit-background-clip:text;color:transparent;padding-right:.05em}}
.s{{color:#a9b6c4}}.v{{color:#14F7A1}}.c{{background:rgba(255,255,255,.055);border:2px solid rgba(255,255,255,.13);border-radius:40px}}
.n{{font-family:Poppins;font-weight:800;color:#04130c;background:#14F7A1;border-radius:50%;width:76px;height:76px;display:grid;place-items:center;font-size:36px;flex:none}}</style>'''
def y(x): return 1205+math.sin(x/1080*2.1)*34          # fio que atravessa todas as lâminas
def lamina(i,corpo):
    pts=" ".join(f"{x},{y(x+i*1080):.1f}" for x in range(-10,1100,10))
    luz=[(80,20),(90,60),(15,30),(85,75),(20,70),(60,40),(85,25),(50,55)][i%8]
    dx=130 if i==0 else 950 if i==N-1 else 540
    return css+f'''<div class="a" style="inset:0;background:radial-gradient(760px 700px at {luz[0]}% {luz[1]}%,rgba(20,247,161,.27),transparent),radial-gradient(700px 620px at {100-luz[0]}% {110-luz[1]}%,rgba(80,110,255,.2),transparent)"></div>
<svg class="a" width="1080" height="1350" style="left:0;top:0"><polyline points="{pts}" fill="none" stroke="rgba(20,247,161,.38)" stroke-width="5"/><circle cx="{dx}" cy="{y(dx+i*1080)}" r="34" fill="#14F7A1" opacity=".2"/><circle cx="{dx}" cy="{y(dx+i*1080)}" r="16" fill="#14F7A1"/></svg>
{corpo}<div class="a" style="left:80px;top:1272px;font-size:30px;font-weight:700;font-family:Poppins;letter-spacing:-.03em">Pedro<span class="v">.</span>Franco</div><div class="a s" style="right:80px;top:1274px;font-size:28px;font-weight:600">{i+1}/{N}{"" if i==N-1 else " &nbsp;→"}</div>'''
def tit(a,b="",top=110,f=108): return f'<div class="a t" style="left:76px;right:60px;top:{top}px;font-size:{f}px">{a}{"<br><span class=g>"+b+"</span>" if b else ""}</div>'
fonte=lambda t: f'<div class="a s" style="left:82px;right:80px;top:1112px;font-size:25px;line-height:1.35;opacity:.9">Fonte: {t}</div>'
barra=lambda rotulo,valor,cor="#14F7A1",top=440,maximo=100: f'''<div class="a" style="left:80px;right:80px;top:{top}px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:42px;font-weight:650">{rotulo}</span><span class="t" style="font-size:96px;color:{cor}">{str(valor).replace(".",",")}%</span></div>
<div style="height:44px;border-radius:22px;background:rgba(255,255,255,.09);margin-top:14px"><div style="height:44px;border-radius:22px;width:{valor/maximo*100:.1f}%;background:{cor}"></div></div></div>'''
item=lambda t,n: f'<div style="display:flex;align-items:center;gap:32px;font-size:46px;font-weight:650;line-height:1.22"><span class="n">{n}</span><span>{t}</span></div>'
lista=lambda itens,top=440,gap=46: f'<div class="a" style="left:80px;right:70px;top:{top}px;display:flex;flex-direction:column;gap:{gap}px">'+"".join(item(t,n) for n,t in enumerate(itens,1))+'</div>'
texto=lambda t,top=430,f=66: f'<div class="a" style="left:80px;right:80px;top:{top}px;font-size:{f}px;font-weight:700;line-height:1.28">{t}</div>'
nota=lambda t,top=930: f'<div class="a c" style="left:80px;right:80px;top:{top}px;padding:40px 46px;font-size:42px;line-height:1.35;color:#d5dee8">{t}</div>'
def capa(rotulo,destaque,frase,sub="",origem="",f=440): return f'''<div class="a s" style="left:82px;right:80px;top:112px;font-size:50px;font-weight:700">{rotulo}</div>
<div class="a t g" style="left:66px;top:{180+(440-f)//2}px;font-size:{f}px;line-height:1.05;white-space:nowrap">{destaque}</div>
<div class="a" style="left:82px;right:80px;top:680px;font-size:76px;font-weight:800;line-height:1.14">{frase}</div>
<div class="a s" style="left:82px;right:80px;top:975px;font-size:46px;font-weight:550;line-height:1.3">{sub}</div>
<div class="a s" style="left:82px;top:1112px;font-size:25px;opacity:.9">{origem}</div>'''
def fecho(a,b,convite,chamada,f=108): return tit(a,b,f=f)+f'''<div class="a s" style="left:80px;top:430px;width:880px;font-size:58px;font-weight:600;line-height:1.35">{convite}</div>
<div class="a" style="left:80px;right:80px;top:760px;text-align:center;background:#14F7A1;color:#04130c;padding:56px 40px;border-radius:44px"><div style="font-size:38px;font-weight:700">{chamada}</div><div class="t" style="font-size:88px;margin-top:14px">pedroffranco.com</div></div>'''
exec(compile(open(f"{SAIDA}/laminas.py",encoding="utf-8").read(),"laminas.py","exec"))  # define L com as funções acima
N=len(L)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome"),args=["--no-sandbox","--no-proxy-server","--allow-file-access-from-files"]); g=b.new_page(viewport=dict(width=1080,height=1350))
    for i,c in enumerate(L):
        open(f"{AQUI}/l.html","w").write(lamina(i,c)); g.goto(f"file://{AQUI}/l.html"); g.evaluate("document.fonts.ready"); g.wait_for_timeout(250); g.screenshot(path=f"{SAIDA}/{i+1}.jpg",type="jpeg",quality=95)
    b.close()
im=[cv2.resize(cv2.imread(f"{SAIDA}/{i+1}.jpg"),(540,675),interpolation=cv2.INTER_AREA) for i in range(N)]
cv2.imwrite("/tmp/carrossel.png",np.hstack(im))
