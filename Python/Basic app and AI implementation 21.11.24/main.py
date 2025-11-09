import fonte.exercicios as exer
import fonte.treino as treino
from fonte.llm import llmodel


def clear():
    import os
    os.system('cls')


while True:
    clear()
    
    MENU = '''\
=========================
|      Gerenciador      |
=========================
| 1 | Exercícios        |
| 2 | Treinos           |
| 3 | LIRA AI           |
-------------------------
| x | Sair do Sistema   |
========================='''

    print(MENU)
    selecao = input('>> Selecione: ')

    if selecao in [1,'1','01']:
        clear()
        print(exer.MENU)        
        program = input(">> Selecione: ")
        exer.selecionarScript(program)
    
    elif selecao in (2,'2','02'):
        clear()
        print(treino.MENU)
        programa = input('>> Selecione: ')
        treino.selecionarFuncao(programa)

    elif selecao in (3,'3','03'):
        
        try:
            llama.loaded
        except:
            llama = llmodel()
        
        clear()
        print('-- Para sair: /bye --')
        while True:
            prompt = input('\n>> User: ')
            if prompt in ('/bye',''):
                break
            response = llama.generate_response(prompt)
            print(f'>> L I R A : {response}')
        llama.init_messages(True)

    
    elif selecao in (4,'4','04'):
        print('Alunos ainda não disponível')
    
    elif selecao in ('x','X'):
        clear()
        break

