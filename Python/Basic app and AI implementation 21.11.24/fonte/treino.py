from fonte.var import DATAPATH_treinos as DATAPATH
from fonte.var import DATAPATH_exercicios
import fonte.exercicios as exer
import json as j

def clear():
    import os
    os.system('cls')

MENU = '''=========================
|     T R E I N O S     |
=========================
| 1 | Buscar            |
| 2 | Cadastrar         |
| 3 | Atualizar         |
| 4 | Excluir           |
-------------------------
| x | Sair              |
=========================
'''


def printTreinos() -> int:
    clear()
    #25
    with open(DATAPATH,'r',encoding='UTF-8') as file:
        dados = j.load(file)
    
    ids = []
    treinos = []
    for chave in dados:
        str(chave)
        linha = f'| {chave}: '
        linha = linha+ dados[chave]['nome']
        linha = linha+ ' '*(24-len(linha))+'|'
        treinos.append(linha)
        ids.append(chave)
    
    treinos = '\n'.join(treinos)
    BASE =f'''
=========================
|     T R E I N O S     |
=========================
|                       |  
{treinos if len(treinos) > 0 else "| Nada Aqui...          |"}
|                       |
-------------------------
| x | Sair              |
=========================
'''
    
    print(BASE)

    if len(treinos) <= 0 :
        return None
    
    id = input('Selecionar Treino\nID: ')

    if id == '':
        return False

    if id in ids:
        print_um_treino(id=id)
        return id
    
    id = deep_search(id)
    if id in ids:
        print_um_treino(id=id)
        return id

def print_um_treino(id=None,dados=None,format=False) -> str:
    id = str(id)
    clear()

    if dados == None:
        with open(DATAPATH,'r',encoding='UTF-8') as file:
            dados = j.load(file)
            dados_treino = dados[id]#!!
    else:
        dados_treino = dados
    
    nome = dados_treino['nome']
    exercicios = dados_treino['exercicios']
    series = dados_treino['series']
    rep = dados_treino['rep']
    dia = dados_treino['dia']
    id = id
    max_len = 23

#cabeçalho
    
    cab_nome = nome.upper()
    cab_nome = ' '.join(cab_nome)
    len_nome = len(cab_nome)
    spaces = ' '*((max_len-len_nome)//2)

    if (max_len-len_nome) % 2 == 0:
        cabecalho = f'|{spaces}{cab_nome}{spaces}|'
    else:
        cabecalho = f'|{spaces+" "}{cab_nome}{spaces}|'

#treino

    treino = []
        
    treino.append(f'|ID: {id}{" "*((max_len-4)-len(id))}|')
    treino.append(f'|Dia: {dia}{" "*((max_len-5)-len(dia))}|')
    treino.append(f'|Rep: {rep}{" "*((max_len-5)-len(rep))}|')
    treino.append(f'|Series: {series}{" "*((max_len-8)-len(series))}|')
    treino.append(f'{"-"*(max_len+2)}')
    treino.append('|  E X E R C I C I O S  |')
    treino.append(f'{"-"*(max_len+2)}')
    n = 0
    for i in exercicios:
        n += 1
        ex = f'|{n}: {exercicios[i]["nome"]}'
        treino.append(f'{ex}{" "*(max_len-len(ex)+1)}|')

    treino = '\n'.join(treino)


    BASE =f'''=========================
{cabecalho}
=========================
{treino}
-------------------------
| x | Sair              |
========================='''
    
    if format:
        return BASE
    else:    
        print(BASE)
    

def comparar(new:str,old:str) -> None:
    list_new = new.split('\n')
    list_old = old.split('\n')


    if len(list_new) > len(list_old):
        size = len(list_new)
        smol = len(list_old)
        bigger = True
    else:
        size = len(list_old)
        smol = len(list_new)
        bigger = False

    dif = size - smol

    if bigger:
        for i in range(dif):
            list_old.append(f'{" "*25}')
    else: 
        for i in range(dif):
            list_new.append(f'{" "*25}')


    comparacao = []
    comparacao.append(f'\n         N O V O                      V E L H O        \n')
    
    for i in range(size):
        comparacao.append(f'{list_new[i]}     {list_old[i]}')

    comparacao = '\n'.join(comparacao)

    print(comparacao)

    
def getTreino() -> dict:

    clear()
    nome = input('Cadastrando Treino\n\nNome: ')

    continuar = 'SIM'
    exercicios = []
    while continuar in ('S','Y','YES','SIM',''):
        clear()
        output = exer.outputExercicios()
        print(output.formatarTodosExercicios())
        exercicio_selecionado = input('Adicionar: ')
        exercicio_selecionado = exer.exercicios_dados.deep_search(exercicio_selecionado)
        exercicios.append(exercicio_selecionado)
        
        continuar = input('Adicionar outro? y/n: ').upper()

    clear()
    series = input('Cadastrando Treino\n\nNumero de series: ')

    clear()
    rep = input('Cadastrando Treino\n\nRepetições: ')

    clear()
    dia = input('Cadastrando Treino\n\nDia da semana: ')


    # with open(DATAPATH_exercicios,'r',encoding='UTF-8') as file:
    #     exercicios_banco = j.load(file)


    exercicios_dict = {}
    for i in range(len(exercicios)):
        ex = exer.exercicios_dados(exercicios[i])
        id = i
        exercicio_nome = ex.nome
        repeticao = ex.repeticao
        descricao = ex.descricao
                
        exercicios_dict[str(i)] = {'id': id, 'nome': exercicio_nome, "repeticao": repeticao, 'descricao': descricao}

    
    return {'nome': nome, 'exercicios': exercicios_dict, 'series': series, 'rep': rep, 'dia': dia}


def cadastrarTreino() -> None:

    novo_cadrasto = {}

    clear()

    data = getTreino()

    nome = data['nome']
    exercicios = data['exercicios']
    series = data['series']
    rep = data['rep']
    dia = data['dia']


    with open(DATAPATH,'r',encoding='UTF-8') as file:
        try:
            dados = j.load(file)
            ids = []
            for i in range(len(dados)):
                ids.append(i)    
            id = max(ids)+1
        except:
            dados = {}
            id = 0


    novo_cadrasto['id'] = id
    novo_cadrasto['nome'] = nome
    novo_cadrasto['exercicios'] = exercicios
    novo_cadrasto['series'] = series
    novo_cadrasto['rep'] = rep
    novo_cadrasto['dia'] = dia

    dados[str(id)] = novo_cadrasto

    print_um_treino(dados=novo_cadrasto)

    if (input('Confirmar y/n: ').lower()) in ('y','yes','sim','s',''):
        with open(DATAPATH,'w',encoding='UTF-8') as file:
            j.dump(dados,file,indent=4)


def alterar_treino(id) -> None:

    data = getTreino()

    id = str(id)
    nome = data['nome']
    dia = data['dia']
    rep = data['rep']
    series = data['series']
    exercicios = data['exercicios']

    novo_tr = {'id': id, 'nome': nome, 'dia': dia, 'rep': rep, 'series': series, 'exercicios': exercicios }

    old = print_um_treino(id, format=True)
    new = print_um_treino(id,dados=novo_tr,format=True)

    comparar(new,old)

    certeza = input('\nSobrescrever y/n: ')

    if certeza in ('Yes','Y','y','Sim','S','s'):
        with open(DATAPATH,'r',encoding='UTF-8') as file:
            dados = j.load(file)

        dados[id] = novo_tr            

        with open(DATAPATH,'w',encoding='UTF-8') as file:
            j.dump(dados,file,indent=4)


def excluir_treino(id) -> None:
    certeza = input('Apagar y/n: ')
    
    if certeza in ('Yes','Y', 'y', 'sim', 'S', 's'):
        with open(DATAPATH,'r',encoding='UTF-8') as file:
            dados = j.load(file)
        
        del dados[id]

        with open(DATAPATH,'w',encoding='UTF-8') as file:
            j.dump(dados,file,indent=4)
        
        re_Id()

def re_Id() -> None:
    with open(DATAPATH,'r',encoding='UTF-8') as file:
        dados = j.load(file)
    new_dados = {}

    id = -1
    for i in dados:
        id += 1
        dados[i]['id'] = id
        new_dados[id] = dados[i]



    with open(DATAPATH,'w',encoding='UTF-8') as file:
        j.dump(new_dados,file,indent=4)


def deep_search(input:str) -> int:

    with open(DATAPATH,'r',encoding='UTF-8') as file:
        dados = j.load(file)

    opcoes = []
    opcoes.append(input.upper())
    opcoes.append(input.lower())
    opcoes.append(input.capitalize())
    opcoes.append(input.title())
    opcoes.append(input.replace(' ',''))
    opcoes.append(input)

    result = None
    for id in dados:
        for op in opcoes:
            if dados[id]['nome'] ==  op:
                return id
    

def selecionarFuncao(program) -> None:
    if program in [1,'1','01']:
        calceled = printTreinos()
        if calceled == False:
            return
        
        while True:    
            _input = input('Para Sair -> X\n\nExercicio: ')
            if _input.lower() == "x":
                break
            _input = exer.exercicios_dados.deep_search(_input)
            exercicio = exer.exercicios_dados(_input)
            print(exer.outputExercicios.print_um_exercicio(dados=exercicio.dados))
            input()
    
    elif program in [2,'2','02']:
        cadastrarTreino()
        input()
    elif program in [3,'3','03']:
        id = printTreinos()
        if id == None:
            input()
            return
        print('\nNOVO: ')
        alterar_treino(id)        
    elif program in [4,'4','04']:
        id = printTreinos()
        excluir_treino(id)


