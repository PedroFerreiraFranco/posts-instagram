# Conteúdo das lâminas. Gerar com: python3 modelo/faz.py 2026-12-31-agentes-no-github
L=[
'''<div class="a s" style="left:82px;top:112px;font-size:50px;font-weight:700">PRs iniciados por agentes de IA</div>
<div class="a t g" style="left:62px;top:180px;font-size:440px;line-height:1.05">90%</div>
<div class="a" style="left:82px;right:80px;top:700px;font-size:84px;font-weight:800;line-height:1.14">recebem merge em até 2 semanas</div>
<div class="a s" style="left:82px;right:80px;top:930px;font-size:48px;font-weight:550;line-height:1.3">Mais do que os PRs sem agente detectado</div>
<div class="a s" style="left:82px;top:1112px;font-size:25px;opacity:.9">Fonte: GitHub Octoverse 2026, dados de set. 2026</div>''',
tit("90% contra","86%")+barra("Iniciados por agente",90,"#14F7A1",440)+barra("Sem agente detectado",86,"#7C8CFF",670)+'''<div class="a s" style="left:80px;right:100px;top:920px;font-size:44px;font-weight:550;line-height:1.32">Parcela dos pull requests com merge em até 2 semanas.</div>''',
tit("Em fevereiro","era o contrário",f=100)+barra("Com agente",83,"#14F7A1",440)+barra("Sem agente detectado",86,"#7C8CFF",670)+'''<div class="a" style="left:80px;right:100px;top:920px;font-size:50px;font-weight:700;line-height:1.3">Em 7 meses, os agentes passaram na frente.</div>''',
tit("Isso não prova","que é melhor",f=104)+f'''<div class="a" style="left:80px;right:70px;top:430px;display:flex;flex-direction:column;gap:46px">{item("O dado mede merge em 2 semanas, não a qualidade do código",1)}{item("O relatório não diz quem revisou nem quem aprovou",2)}{item("Só conta os agentes que o GitHub consegue detectar",3)}</div>''',
tit("A pergunta","que fica")+'''<div class="a t" style="left:76px;right:60px;top:500px;font-size:98px;line-height:1.12">Estamos <span class="g">revisando melhor</span></div>
<div class="a t" style="left:76px;right:60px;top:780px;font-size:98px;line-height:1.12">ou só aprovando mais?</div>''',
tit("O que","você acha?")+'''<div class="a s" style="left:80px;top:430px;width:880px;font-size:58px;font-weight:600;line-height:1.35">Me conta nos comentários.</div>
<div class="a" style="left:80px;right:80px;top:760px;text-align:center;background:#14F7A1;color:#04130c;padding:56px 40px;border-radius:44px"><div style="font-size:38px;font-weight:700">Veja como eu trabalho</div><div class="t" style="font-size:88px;margin-top:14px">pedroffranco.com</div></div>''']
