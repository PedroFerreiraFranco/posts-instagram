# Conteúdo das lâminas. Gerar com: python3 modelo/faz.py 2027-01-09-avaliar-agentes
L=[
capa("Para testar um agente de IA","20 a 50","tarefas simples já bastam para começar","Tiradas de falhas reais, não inventadas","Fonte: Anthropic Engineering, jan. 2026",f=280),
tit("O que é","um eval?")+texto('É um teste para IA: uma <span class="v">tarefa</span>, um <span class="v">critério de sucesso</span> e uma <span class="v">nota</span>.')+nota("Como a resposta varia, a mesma tarefa roda mais de uma vez."),
tit("De onde tirar","as tarefas?",f=104)+lista(["Dos testes manuais que você já faz","Dos erros que os usuários relatam","Dos pedidos mais comuns"],440,60),
tit("O que é um","bom critério?",f=104)+texto('Dois especialistas olham o resultado e chegam ao <span class="v">mesmo veredito</span>.')+nota("Se quase nada passa, desconfie primeiro do teste, depois do agente."),
tit("Erros","comuns")+lista(["Testar só quando o agente deve agir, e nunca quando não deve","Cobrar o caminho exato, e não o resultado","Rodar uma vez só","Não ler o que o agente fez"],420,48),
tit("Por que estou","estudando isso",f=104)+texto('Fazer uma demo é a parte fácil. Quero saber <span class="v">provar que funciona</span>.',450,76),
fecho("Como você testa","sua IA?","Me conta nos comentários.","Veja meus projetos",f=104),
]
