# Conteúdo das lâminas. Gerar com: python3 modelo/faz.py 2026-12-29-forward-deployed-engineer
lista = lambda itens, top, gap=42: f'<div class="a" style="left:80px;right:70px;top:{top}px;display:flex;flex-direction:column;gap:{gap}px">' + "".join(item(t, n) for n, t in enumerate(itens, 1)) + '</div>'
par = lambda de, para: f'<div class="c" style="padding:34px 44px"><div class="v" style="font-size:38px;font-weight:800">{de}</div><div style="font-size:48px;font-weight:700;line-height:1.24;margin-top:10px">{para}</div></div>'
L=[
f'''<img class="a" src="recorte.png" style="right:-150px;top:520px;width:760px;-webkit-mask-image:linear-gradient(#000 72%,transparent 97%)">
<div class="a s" style="left:82px;top:112px;font-size:46px;font-weight:700">A vaga de dev que cresceu</div>
<div class="a t g" style="left:62px;top:150px;font-size:400px;line-height:1.05">42x</div>
<div class="a" style="left:82px;top:640px;font-size:60px;font-weight:800;line-height:1.15;width:470px">Forward<br>Deployed<br>Engineer</div>
<div class="a s" style="left:82px;top:890px;font-size:42px;font-weight:550;width:420px;line-height:1.3">E como estou me preparando para ela</div>
<div class="a s" style="left:82px;top:1112px;font-size:25px;width:460px;opacity:.85">Fonte LinkedIn, 2023 a 2025</div>''',
tit("O que é","um FDE?")+'''<div class="a" style="left:80px;top:430px;width:900px;font-size:66px;font-weight:700;line-height:1.28">É o dev que trabalha <span class="v">junto do cliente</span>, entende o problema e leva a solução até a produção.</div>
<div class="a c" style="left:80px;right:80px;top:930px;padding:40px 46px;font-size:42px;line-height:1.35;color:#d5dee8">Ele não recebe tudo definido. Parte do trabalho é descobrir o que construir.</div>''',
tit("Precisa ser","sênior?")+'''<div class="a t" style="left:76px;top:440px;font-size:138px">Nem sempre.</div>
<div class="a c" style="left:80px;right:80px;top:700px;padding:46px 50px;border-color:#14F7A1;background:rgba(20,247,161,.1)"><div class="v" style="font-size:38px;font-weight:800">Palantir, em Varsóvia</div><div style="font-size:52px;font-weight:700;line-height:1.26;margin-top:16px">Tem vaga de FDE para recém-formados, e o anúncio não pede anos de experiência</div></div>''',
tit("O que essa","vaga pede")+lista(["Programar bem em pelo menos uma linguagem","Vontade de resolver o problema do cliente","Autonomia","Conforto com problema mal definido","Viajar de 25% a 50% do tempo"],440),
tit("De onde","eu parto")+lista(["Pesquisa em robótica educacional, de 2022 a 2026","Aulas de robótica para crianças e adolescentes","Sites e CRMs para clientes em Portugal e no Brasil","Mestrado sobre falhas em um robô industrial"],440,50),
tit("O que isso tem","a ver com FDE?",f=96)+'<div class="a" style="left:80px;right:80px;top:390px;display:flex;flex-direction:column;gap:30px">'+par("Dar aula","Explicar algo difícil de um jeito simples")+par("Fazer freelance","Ouvir o cliente e entregar funcionando")+par("Pesquisar","Testar, medir e corrigir")+'</div>',
tit("O que eu estou","estudando",f=100)+'<div class="a" style="left:80px;right:60px;top:440px;display:flex;flex-wrap:wrap;gap:26px">'+"".join(f'<span class="c" style="padding:30px 44px;font-size:52px;font-weight:700;border-radius:99px">{x}</span>' for x in("APIs de LLM","Prompts","Tool use","Agentes","MCP","RAG","Avaliação de agentes"))+'</div>',
'''<img class="a" src="recorte.png" style="left:230px;top:560px;width:620px;-webkit-mask-image:linear-gradient(#000 70%,transparent 96%)">'''+tit("Também está","começando?",f=106)+'''<div class="a s" style="left:80px;top:370px;font-size:46px;font-weight:600;line-height:1.35">Me conta em que fase você está<br>e veja meus projetos no site</div>
<div class="a" style="left:0;right:0;top:1090px;text-align:center"><span style="display:inline-block;background:#14F7A1;color:#04130c;padding:20px 48px;border-radius:99px;font-size:54px;font-weight:800">pedroffranco.com</span></div>''']
