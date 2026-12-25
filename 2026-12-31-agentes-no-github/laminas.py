# Conteúdo das lâminas. Gerar com: python3 modelo/faz.py 2026-12-31-agentes-no-github
FONTE = "GitHub Octoverse 2026, dados de set. 2026"
barra = lambda rotulo, valor, cor, top: f'''<div class="a" style="left:80px;right:80px;top:{top}px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:42px;font-weight:650">{rotulo}</span><span class="t" style="font-size:96px;color:{cor}">{valor}%</span></div>
<div style="height:44px;border-radius:22px;background:rgba(255,255,255,.09);margin-top:14px"><div style="height:44px;border-radius:22px;width:{valor}%;background:{cor}"></div></div></div>'''
L=[
f'''<img class="a" src="recorte.png" style="right:-150px;top:520px;width:760px;-webkit-mask-image:linear-gradient(#000 72%,transparent 97%)">
<div class="a s" style="left:82px;top:112px;font-size:46px;font-weight:700">PRs iniciados por agentes de IA</div>
<div class="a t g" style="left:62px;top:150px;font-size:400px;line-height:1.05">90%</div>
<div class="a" style="left:82px;top:640px;font-size:56px;font-weight:800;line-height:1.18;width:500px">recebem merge em até 2 semanas</div>
<div class="a s" style="left:82px;top:880px;font-size:42px;font-weight:550;width:430px;line-height:1.3">Mais do que os PRs sem agente detectado</div>
<div class="a s" style="left:82px;top:1112px;font-size:25px;width:400px;line-height:1.35;opacity:.9">Fonte: GitHub Octoverse 2026<br>Dados de set. 2026</div>''',
tit("90% contra","86%")+barra("Iniciados por agente",90,"#14F7A1",440)+barra("Sem agente detectado",86,"#7C8CFF",670)+'''<div class="a s" style="left:80px;right:100px;top:920px;font-size:44px;font-weight:550;line-height:1.32">Parcela dos pull requests com merge em até 2 semanas.</div>'''+fonte(FONTE+". 86% é aproximado."),
tit("Em fevereiro","era o contrário",f=100)+barra("Com agente",83,"#14F7A1",440)+barra("Sem agente detectado",86,"#7C8CFF",670)+'''<div class="a" style="left:80px;right:100px;top:920px;font-size:50px;font-weight:700;line-height:1.3">Em 7 meses, os agentes passaram na frente.</div>'''+fonte("GitHub Octoverse 2026, dados de fev. 2026. 86% é aproximado."),
tit("Isso não prova","que é melhor",f=104)+f'''<div class="a" style="left:80px;right:70px;top:430px;display:flex;flex-direction:column;gap:46px">{item("O dado mede merge em 2 semanas, não a qualidade do código",1)}{item("O relatório não diz quem revisou nem quem aprovou",2)}{item("Só conta os agentes que o GitHub consegue detectar",3)}</div>'''+fonte("GitHub Octoverse 2026, texto e metodologia"),
tit("A pergunta","que fica")+'''<div class="a t" style="left:76px;right:60px;top:500px;font-size:98px;line-height:1.12">Estamos <span class="g">revisando melhor</span></div>
<div class="a t" style="left:76px;right:60px;top:780px;font-size:98px;line-height:1.12">ou só aprovando mais?</div>''',
'''<img class="a" src="recorte.png" style="left:230px;top:560px;width:620px;-webkit-mask-image:linear-gradient(#000 70%,transparent 96%)">'''+tit("O que","você acha?",f=106)+'''<div class="a s" style="left:80px;top:370px;font-size:46px;font-weight:600;line-height:1.35">Me conta nos comentários<br>e veja como eu trabalho no site</div>
<div class="a" style="left:0;right:0;top:1090px;text-align:center"><span style="display:inline-block;background:#14F7A1;color:#04130c;padding:20px 48px;border-radius:99px;font-size:54px;font-weight:800">pedroffranco.com</span></div>''']
