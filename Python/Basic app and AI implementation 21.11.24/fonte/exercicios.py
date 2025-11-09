from fonte.var import DATAPATH_exercicios as DATAPATH_base
import json as j
import textwrap as tw
import os


MENU = '''=========================
|  E X E R C I C I O S  |
=========================
| 1 | Buscar            |
| 2 | Cadastrar         |
| 3 | Atualizar         |
| 4 | Excluir           |
-------------------------
| x | Sair              |
========================='''


def clear() -> None:
    os.system('cls')


def selecionarScript(program: str):

        if program in [1,'1','01']:

            clear()
            output = outputExercicios()
            exercicios_instance = exercicios_dados(instace=True)

            print(output.formatarTodosExercicios())
            selecao = input('Selecione exercicio: ')
            apuracao = exercicios_instance.deep_search(selecao)
            if not apuracao == None and not selecao in ('x','X'):
                clear()
                print(output.print_um_exercicio(id=apuracao))
                input('exit: ')


        elif program in [2,'2','02']:
            clear()
            output = outputExercicios()
            exercicio = exercicios_dados()

            print(output.print_um_exercicio(dados=exercicio.dados))

            if input('confirma y/n: ').upper() in ('Y','YES','SIM','S'):
                exercicio.cadastrar()


        elif program in [3,'3','03']:

            exercicio = exercicios_dados(instace=True)
            output = outputExercicios()

            clear()
            print(output.formatarTodosExercicios())
            while True:
                selecao = input('Selecione exercicio: ')
                if selecao == '':
                    return
                apuracao = exercicio.deep_search(selecao)
                exercicio = exercicios_dados(id=apuracao)
                print(outputExercicios.print_um_exercicio(dados=exercicio.dados))
                if input('\n>> Esse Mesmo? y/n: ').lower() in ("y",'yes','sim','s'):
                    break
                clear()
            print('\nNovo Exercício\n')
            substituicao_exercicio = exercicios_dados()
            exercicio.alterar(substituicao_exercicio.dados)


        elif program in [4,'4','04']:          
            exercicio = exercicios_dados(instace=True)
            output = outputExercicios()

            clear()
            print(output.formatarTodosExercicios())
            selecao = input('Selecione exercicio: ')
            if selecao == '':
                return
            apuracao = exercicio.deep_search(selecao)
            exercicio = exercicios_dados(id=apuracao)
            exercicio.excluir_Exercicio()


class exercicios_dados:
    
    
    def __init__(self, id:int=None, DATAPATH:str=DATAPATH_base, instace:bool=False) -> None:
        
        self.output = outputExercicios()
        self.DATAPATH = DATAPATH
        
        if not instace:
            
            
            if id == None:
                
                self.dados = self.inputInfo()
            
                with open(self.DATAPATH,'r',encoding='UTF-8') as file:
                    try:
                        self.file = j.load(file)
                    except:
                        self.file = {}
            
            
            else:
                with open(self.DATAPATH,'r',encoding='UTF-8') as file:
                    self.file = j.load(file)
                    self.dados = self.file[str(id)]
                    self.id:int = id

            self.nome = self.dados['nome']
            self.repeticao = self.dados['repeticao']
            self.descricao = self.dados['descricao']
            
            try:
                self.id
            except:
                self.novo_id = self.fetchNewId()


    def inputInfo(self, limite_letras_nome=12, limite_letras_repeticoes=18) -> dict:
        
        nome = input(f'Nome <= {limite_letras_nome}: ')
        while len(nome) > limite_letras_nome:
            nome = input('O Nome tem que ter menos de 13 caracteres\nNome: ')
        
        
        repeticoes = input(f'Repetições <= {limite_letras_repeticoes}: ')
        while len(repeticoes) > limite_letras_repeticoes:
            repeticoes = input('A Repetição tem que ter menos de 20 caracteres\nRepetições: ')
        
        
        descricao = input('Descrição:\n\n')

        dados_completos = {'nome': nome, 'repeticao': repeticoes, 'descricao': descricao}

        return dados_completos

    
    def fetchNewId(self) -> int:
       

        with open(self.DATAPATH,'r',encoding='UTF-8') as file:
            try:
                dados:dict = j.load(file)
                keys = [int(i) for i in dados]
                novo_id = max(keys) + 1
            except:
                novo_id = 0

        return novo_id

    
    def cadastrar(self, data=None) -> None:

        # data: é o dicionario contendo o  'id'  'nome'  'rep'  'tipo'  do arquivo

        #clear()
    

        novo_cadrasto = {}
        novo_cadrasto['id'] = self.novo_id
    
        if data == None:
            novo_cadrasto['nome'] = self.nome
            novo_cadrasto['repeticao'] = self.repeticao
            novo_cadrasto['descricao'] = self.descricao

        else:
            novo_cadrasto['nome'] = data['nome']
            novo_cadrasto['repeticao'] = data['repeticao']
            novo_cadrasto['descricao'] = data['descricao']

        self.file[str(self.novo_id)] = novo_cadrasto


        with open(self.DATAPATH,'w',encoding='UTF-8') as novo_file:
            j.dump(self.file,novo_file,indent=4)

    
    def alterar(self, alteracao: dict) -> None:

        # print the list of exercises

        id = self.id
        nome = alteracao['nome']
        repeticao = alteracao['repeticao']
        descricao = alteracao['descricao']

        novo_ex = {'id': id , 'nome': nome ,'repeticao': repeticao ,'descricao': descricao}

        old = self.output.print_um_exercicio(id)                   #!!!
        new = self.output.print_um_exercicio(id, dados=novo_ex)      #!!!

        print(self.output.comparar(new,old))

        certeza = input('\nSobrescrever y/n: ')

        if certeza in ('Yes','Y','y','Sim','S','s'):
            with open(self.DATAPATH,'r',encoding='UTF-8') as file:
                dados = j.load(file)

            dados[str(id)] = novo_ex            

            with open(self.DATAPATH,'w',encoding='UTF-8') as file:
                j.dump(dados,file,indent=4)


    def re_Id(self) -> None:
        with open(self.DATAPATH,'r',encoding='UTF-8') as file:
            dados = j.load(file)
        new_dados = {}

        id = -1
        for i in dados:
            id += 1
            dados[i]['id'] = id
            new_dados[id] = dados[i]

        with open(self.DATAPATH,'w',encoding='UTF-8') as file:
            j.dump(new_dados,file,indent=4)


    def excluir_Exercicio(self) -> None:

        certeza = input('Apagar y/n: ').upper()
        
        if certeza in ('Yes','Y','S','SIM'):
            
            del self.file[str(self.id)]

            with open(self.DATAPATH,'w',encoding='UTF-8') as novo_file:
                j.dump(self.file,novo_file,indent=4)
            
            self.re_Id()

    @classmethod
    def deep_search(self, input: str) -> int:
        try: 
            self.DATAPATH
        except:
            self.DATAPATH = DATAPATH_base

        with open(self.DATAPATH,'r',encoding='UTF-8') as file:
            dados:dict = j.load(file)


        if input in [i for i in dados]:
            return int(input)


        opcoes = []
        opcoes.append(input)
        opcoes.append(input.title())
        opcoes.append(input.capitalize())
        opcoes.append(input.lower())
        opcoes.append(input.upper())
        opcoes.append(input.replace(' ',''))



        for id in dados:
            if dados[id]['nome'] in opcoes:
                return int(id)



class outputExercicios:

    def __init__(self, id:int=None, DATAPATH:str=DATAPATH_base) -> None:

        self.id = id #?

        self.DATAPATH = DATAPATH
        
        with open(self.DATAPATH, 'r', encoding='UTF-8') as file:
            self.dados_base = j.load(file)

    def formatarTodosExercicios(self, format:bool=True) -> str:
        # self.DATAPATH = DATAPATH_base
        # faz a formatação de todos os exercicios
        # pode receber self.DATAPATH
        
        #clear()
        #25
        
        with open(self.DATAPATH,'r',encoding='UTF-8') as file:
            dados = j.load(file)
        
        # self.ids = []
        exercicios = []
        for chave in dados:
            str(chave)
            linha = '| '
            linha = linha+ chave+ ': '
            linha = linha+ dados[chave]['nome']
            linha = linha+ ' '*(24-len(linha))+'|'
            exercicios.append(linha)
            # self.ids.append(chave)
        
        exercicios = '\n'.join(exercicios)
        self.BASETodos =f'''=========================
|  E X E R C I C I O S  |
=========================
|                       |  
{exercicios}
|                       |
-------------------------
| x | Sair              |
========================='''
        

        if not format:
            print(self.BASETodos)

        return self.BASETodos

    @classmethod
    def print_um_exercicio(self, id:int=None, dados:dict[int,str]=None, format:bool=True) -> str:
        #clear()
    
        try:
            self.DATAPATH
        except:
            self.DATAPATH = DATAPATH_base


        if dados == None:
            with open(self.DATAPATH,'r',encoding='UTF-8') as file:
                dados = j.load(file)
                id = str(id)
                dados_exercicio = dados[id]
        else:
            dados_exercicio = dados
            id = 'None'


        nome = dados_exercicio['nome']
        repeticao = dados_exercicio['repeticao']
        descricao = dados_exercicio['descricao']
        max_len = 23

        # nome = str(nome)
        # descricao = str(descricao)

    #cabeçalho

        cab_nome = nome.upper()
        cab_nome = ' '.join(cab_nome)
        len_nome = len(cab_nome)
        spaces = ' '*((max_len-len_nome)//2)

        if (max_len-len_nome) % 2 == 0:
            cabecalho = f'|{spaces}{cab_nome}{spaces}|'
        else:
            cabecalho = f'|{spaces+" "}{cab_nome}{spaces}|'

    #Exercicios

        exercicio = []

        exercicio.append(f'|ID: {id}{" "*((max_len-4)-len(id))}|')
        exercicio.append(f'|Rep: {repeticao}{" "*((max_len-5)-len(repeticao))}|')
        exercicio.append(f'{"-"*(max_len+2)}')
        exercicio.append(f'|   D E S C R I Ç Â O   |')
        exercicio.append(f'{"-"*(max_len+2)}')
        descricao = tw.wrap(descricao,width=21)
        for i in descricao:
            if len(i) == 21:
                exercicio.append(f'| {i} |')
            else:
                exercicio.append(f'| {i}{" "*((max_len-1)-len(i))}|')

        exercicio = '\n'.join(exercicio)

        #print

        BASE =f'''=========================
{cabecalho}
=========================
{exercicio}
|                       |
-------------------------
| x | Sair              |
========================='''


        if not format:
            print(BASE)

        return BASE


    def comparar(self, new:str, old:str):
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

        return comparacao
    