# Conteúdo das lâminas. Gerar com: python3 modelo/faz.py 2027-01-03-mcp
L=[
capa("O MCP agora tem","0 sessões","e escala como um serviço HTTP comum","O que mudou no protocolo que liga a IA às suas ferramentas","Fonte: especificação MCP, 28/07/2026",f=200),
tit("O que é","MCP?")+texto('Um protocolo aberto que liga <span class="v">modelos de IA</span> a ferramentas e dados.')+nota("Foi aberto em novembro de 2024 e hoje está sob a Linux Foundation."),
tit("O que","mudou?")+'''<div class="a c" style="left:80px;right:80px;top:420px;padding:50px"><div class="s" style="font-size:38px;font-weight:700">Antes</div><div style="font-size:54px;font-weight:700;line-height:1.24;margin-top:16px">Handshake inicial e ID de sessão</div></div>
<div class="a c" style="left:80px;right:80px;top:770px;padding:50px;border-color:#14F7A1;background:rgba(20,247,161,.1)"><div class="v" style="font-size:38px;font-weight:800">Agora</div><div style="font-size:54px;font-weight:700;line-height:1.24;margin-top:16px">Cada pedido já leva a versão e as capacidades do cliente</div></div>''',
tit("Na","prática")+texto('Qualquer pedido pode ir para <span class="v">qualquer instância</span> do servidor.')+nota("Um balanceador de carga simples dá conta. Não precisa prender o cliente a um servidor."),
tit("E se eu preciso","de estado?",f=100)+lista(["A ferramenta cria um identificador","O modelo recebe esse identificador","Ele volta como argumento na próxima chamada"],440,60),
tit("O que rever","no seu servidor",f=100)+lista(["Código que depende de sessão","Roots, Sampling e Logging, agora obsoletos","Transporte HTTP+SSE antigo"],440,60)+nota("Os recursos obsoletos ainda funcionam por pelo menos 12 meses.",900),
fecho("Já criou um","servidor MCP?","Estou estudando isso. Me conta como foi o seu.","Veja meus projetos"),
]
