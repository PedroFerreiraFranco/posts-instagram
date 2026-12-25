# Conteúdo das lâminas. Gerar com: python3 modelo/faz.py 2027-01-06-mercado-ue
L=[
capa("Mercado de tecnologia na UE","10,45 mi","de especialistas em TIC trabalham na UE","É aqui que estou tentando entrar","Fonte: Eurostat, dados de 2025",f=230),
tit("Ainda cresce,","mas devagar")+barra("2023",4.0,top=400,maximo=5)+barra("2024",4.5,"#22D3EE",600,5)+barra("2025",2.6,"#7C8CFF",800,5)+'<div class="a s" style="left:80px;right:80px;top:1020px;font-size:40px;font-weight:550;line-height:1.3">Crescimento do número de especialistas em relação ao ano anterior</div>',
tit("Onde eles","estão?")+barra("Alemanha",22.2,top=370,maximo=25)+barra("França",13.7,"#14F7A1",555,25)+barra("Espanha",10.2,"#22D3EE",740,25)+barra("Itália",8.7,"#7C8CFF",925,25),
tit("Onde pesam mais","no emprego?",f=96)+barra("Suécia",8.9,top=370,maximo=10)+barra("Luxemburgo",8.7,"#14F7A1",555,10)+barra("Finlândia",7.8,"#22D3EE",740,10)+barra("Média da UE",5.0,"#7C8CFF",925,10),
tit("Quem são","essas pessoas?",f=104)+barra("Têm entre 15 e 34 anos",36.0,top=440)+barra("Têm ensino superior",68.8,"#22D3EE",680)+nota("Mais de 1 em cada 3 está na faixa mais jovem.",930),
tit("O que eu","tiro disso")+lista(["Procurar vaga em mais de um país","Terminar o mestrado","Mostrar projetos no ar, não só currículo"],440,60),
fecho("Em que país você","procuraria vaga?","Me conta nos comentários.","Veja meus projetos",f=98),
]
