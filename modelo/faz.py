"""Gera as lâminas de um carrossel 1080x1350 na identidade do @pedrofranco_dev.
Preparo: npm i @fontsource/poppins @fontsource-variable/inter (nesta pasta), pip install playwright opencv-python-headless numpy
Uso: python3 faz.py <pasta de saída>. Para um post novo, copie este arquivo, troque só a lista L (e N) e rode.
Funções prontas: tit (título com 2ª linha em gradiente), item (linha numerada), classe c (cartão), g (gradiente), v (verde), s (cinza)."""
import os,sys
AQUI=os.path.dirname(os.path.abspath(__file__)); SAIDA=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else AQUI; os.makedirs(SAIDA,exist_ok=True)
from playwright.sync_api import sync_playwright
import cv2, numpy as np, math
P=f"file://{AQUI}/node_modules/"; N=8
css=f'''<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="{P}@fontsource/poppins/800.css"><link rel="stylesheet" href="{P}@fontsource-variable/inter/index.css"><style>
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;background:#040507;color:#f4f7ff;position:relative;font-family:"Inter Variable"}}
.a{{position:absolute}}.t{{font-family:Poppins;font-weight:800;letter-spacing:-.045em;line-height:1.02}}
.g{{background:linear-gradient(100deg,#14F7A1,#22D3EE 55%,#7C8CFF);-webkit-background-clip:text;color:transparent;padding-right:.05em}}
.s{{color:#a9b6c4}}.v{{color:#14F7A1}}.c{{background:rgba(255,255,255,.055);border:2px solid rgba(255,255,255,.13);border-radius:40px}}
.n{{font-family:Poppins;font-weight:800;color:#04130c;background:#14F7A1;border-radius:50%;width:76px;height:76px;display:grid;place-items:center;font-size:36px;flex:none}}</style>'''
def y(x): return 1205+math.sin(x/1080*2.1)*34          # fio que atravessa todas as lâminas
def lamina(i,corpo):
    pts=" ".join(f"{x},{y(x+i*1080):.1f}" for x in range(-10,1100,10))
    luz=[(80,20),(90,60),(15,30),(85,75),(20,70),(60,40),(85,25),(50,55)][i]
    dx=130 if i==0 else 950 if i==N-1 else 540
    return css+f'''<div class="a" style="inset:0;background:radial-gradient(760px 700px at {luz[0]}% {luz[1]}%,rgba(20,247,161,.27),transparent),radial-gradient(700px 620px at {100-luz[0]}% {110-luz[1]}%,rgba(80,110,255,.2),transparent)"></div>
<svg class="a" width="1080" height="1350" style="left:0;top:0"><polyline points="{pts}" fill="none" stroke="rgba(20,247,161,.38)" stroke-width="5"/><circle cx="{dx}" cy="{y(dx+i*1080)}" r="34" fill="#14F7A1" opacity=".2"/><circle cx="{dx}" cy="{y(dx+i*1080)}" r="16" fill="#14F7A1"/></svg>
{corpo}<div class="a" style="left:80px;top:1272px;font-size:30px;font-weight:700;font-family:Poppins;letter-spacing:-.03em">Pedro<span class="v">.</span>Franco</div><div class="a s" style="right:80px;top:1274px;font-size:28px;font-weight:600">{i+1}/{N}{"" if i==N-1 else " &nbsp;→"}</div>'''
def tit(a,b="",top=110,f=108): return f'<div class="a t" style="left:76px;right:60px;top:{top}px;font-size:{f}px">{a}{"<br><span class=g>"+b+"</span>" if b else ""}</div>'
item=lambda t,n: f'<div style="display:flex;align-items:center;gap:32px;font-size:46px;font-weight:650;line-height:1.22"><span class="n">{n}</span><span>{t}</span></div>'
L=[
f'''<img class="a" src="recorte.png" style="right:-150px;top:520px;width:760px;-webkit-mask-image:linear-gradient(#000 72%,transparent 97%)">
<div class="a s" style="left:82px;top:112px;font-size:46px;font-weight:700">A vaga de dev que cresceu</div>
<div class="a t g" style="left:62px;top:150px;font-size:400px;line-height:1.05">42x</div>
<div class="a" style="left:82px;top:640px;font-size:60px;font-weight:800;line-height:1.15;width:470px">Forward<br>Deployed<br>Engineer</div>
<div class="a s" style="left:82px;top:890px;font-size:42px;font-weight:550;width:420px;line-height:1.3">O que faz e por que tem tanta empresa atrás</div>
<div class="a s" style="left:82px;top:1112px;font-size:25px;width:460px;opacity:.85">Fonte LinkedIn, 2023 a 2025</div>''',
tit("O que é","um FDE?")+'''<div class="a" style="left:80px;top:430px;width:900px;font-size:66px;font-weight:700;line-height:1.28">É o engenheiro que trabalha <span class="v">junto do cliente</span>, dentro do problema real, até o software estar em uso.</div>
<div class="a c" style="left:80px;right:80px;top:930px;padding:40px 46px;font-size:42px;line-height:1.35;color:#d5dee8">Hoje esse software costuma ser um sistema de IA ou de dados.</div>''',
tit("Qual a","diferença?")+'''<div class="a c" style="left:80px;right:80px;top:420px;padding:46px 50px"><div class="s" style="font-size:38px;font-weight:700">Dev tradicional</div><div style="font-size:54px;font-weight:700;line-height:1.24;margin-top:16px">Recebe o problema definido e constrói a solução</div></div>
<div class="a c" style="left:80px;right:80px;top:760px;padding:46px 50px;border-color:#14F7A1;background:rgba(20,247,161,.1)"><div class="v" style="font-size:38px;font-weight:800">FDE</div><div style="font-size:54px;font-weight:700;line-height:1.24;margin-top:16px">Recebe um problema de negócio e descobre o que precisa ser construído</div></div>''',
tit("Um exemplo","na prática",f=100)+f'''<div class="a" style="left:80px;right:150px;top:385px;padding:36px 44px;border-radius:40px 40px 40px 8px;background:#1b232c;font-size:44px;font-weight:600;line-height:1.3">“Meu time perde horas respondendo as mesmas perguntas.”</div>
<div class="a" style="left:80px;right:80px;top:705px;display:flex;flex-direction:column;gap:34px">{item("Senta com o time e vê o processo",1)}{item("Testa um protótipo rápido",2)}{item("Integra com os sistemas da empresa",3)}{item("Acompanha até estar em uso",4)}</div>''',
tit("O que essa","vaga pede")+f'''<div class="a" style="left:80px;right:70px;top:440px;display:flex;flex-direction:column;gap:42px">{item("Base forte de engenharia de software",1)}{item("Integração de sistemas",2)}{item("Comunicação com o cliente",3)}{item("Visão de produto",4)}{item("Autonomia com problema mal definido",5)}</div>''',
tit("Por que","agora?")+'''<div class="a" style="left:80px;right:80px;top:430px;font-size:70px;font-weight:700;line-height:1.24">Ter acesso à IA ficou fácil.</div>
<div class="a t" style="left:76px;top:660px;font-size:112px">Difícil é fazer<br><span class="g">funcionar</span> <span style="display:inline-block;position:relative;width:200px;height:96px;border-radius:50px;background:linear-gradient(90deg,#14F7A1,#22D3EE);vertical-align:-6px;margin-left:12px"><i style="position:absolute;right:8px;top:8px;width:80px;height:80px;border-radius:50%;background:#fff"></i></span></div>
<div class="a s" style="left:80px;right:100px;top:960px;font-size:48px;font-weight:550;line-height:1.32">dentro da empresa, com os dados e a rotina que ela já tem.</div>''',
tit("O que eu estou","estudando",f=100)+'<div class="a" style="left:80px;right:60px;top:400px;display:flex;flex-wrap:wrap;gap:22px">'+"".join(f'<span class="c" style="padding:24px 38px;font-size:46px;font-weight:700;border-radius:99px">{x}</span>' for x in("APIs de LLM","Prompts","Tool use","Agentes","MCP","RAG","Avaliação de agentes"))+'''</div>
<div class="a c" style="left:80px;right:80px;top:850px;padding:42px 48px;border-color:rgba(20,247,161,.6)"><div class="v" style="font-size:36px;font-weight:800">De onde eu parto</div><div style="font-size:46px;font-weight:650;line-height:1.3;margin-top:12px">Full-stack, robótica e um mestrado com dados de um robô industrial</div></div>''',
'''<img class="a" src="recorte.png" style="left:230px;top:560px;width:620px;-webkit-mask-image:linear-gradient(#000 70%,transparent 96%)">'''+tit("Você trabalharia","como FDE?",f=106)+'''<div class="a s" style="left:80px;top:370px;font-size:46px;font-weight:600;line-height:1.35">Me conta nos comentários<br>e salva pra rever depois</div>
<div class="a" style="left:0;right:0;top:1090px;text-align:center"><span style="display:inline-block;background:#14F7A1;color:#04130c;padding:18px 40px;border-radius:99px;font-size:42px;font-weight:800">@pedrofranco_dev</span></div>''']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--no-proxy-server","--allow-file-access-from-files"]); g=b.new_page(viewport=dict(width=1080,height=1350))
    for i,c in enumerate(L):
        open(f"{AQUI}/l.html","w").write(lamina(i,c)); g.goto(f"file://{AQUI}/l.html"); g.evaluate("document.fonts.ready"); g.wait_for_timeout(250); g.screenshot(path=f"{SAIDA}/{i+1}.jpg",type="jpeg",quality=95)
    b.close()
im=[cv2.resize(cv2.imread(f"{SAIDA}/{i+1}.jpg"),(540,675),interpolation=cv2.INTER_AREA) for i in range(N)]
cv2.imwrite("/tmp/carrossel.png",np.hstack(im))
