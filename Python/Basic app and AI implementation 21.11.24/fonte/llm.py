from transformers import pipeline
from json import load, dumps
from fonte.var import *
import torch

class llmodel:

    def __init__(self, 
                 model_id:str=llmodel_path,
                 need_files:bool=True
                 ) -> None:

    
        self.loaded = True
        
        # inicia e carrega o modelo para o uso
        self.pipe = pipeline(
            "text-generation",
            model=model_id,
            torch_dtype= torch.bfloat16,
            device_map="auto"
        )

        self.init_messages(need_files)


    def init_messages(self,need_files):
        if need_files:
            self.loadfiles()
        
        self.messages = [
            {"role": "system", "content": f"""\
Você é um assistente que responde de forma CONCISA e educada.
Você é um auxiliar de database para exercícios e treinos físicos.
Database: {self.database}
Contexto: """},{}]


    def loadfiles(self) -> None:
        '''Carrega os arquivos json e retorna em self.database'''
        try:    

            with open(DATAPATH_treinos,'r') as treinos:
                treinos = load(treinos)
                treinos = dumps(treinos, indent=2)

        except Exception as error:
            treinos = 'não tem treinos cadastrados'
            with open('error_log.txt','a',encoding='UTF-8') as error_log:
                error_log.write(error)

        try:
            with open(DATAPATH_exercicios,'r') as exercicios:
                exercicios = load(exercicios)
                exercicios = dumps(exercicios, indent=4)

        except Exception as error:
            exercicios = 'não tem exercicios cadastrados'
            with open('error_log.txt','a',encoding='UTF-8') as error_log:
                error_log.write(error)

        self.database = f"informações: \n{treinos}\n\n{exercicios}\n\n"


    def concatenate_context(self) -> None:
        self.messages[0]["content"] += f'{self.outputs[0]["generated_text"][1]} | {self.outputs[0]["generated_text"][2]}\n'


    def generate_response(self, prompt:str) -> str:
        """messages = [
        {"role": "system", "content": "Você é um assistente que responde de forma CONCISA e educada."}, \n
        {"role": "user", "content": "Qual é a capital da França?"}]"""
        #Set up prompt
        self.messages[1] = {"role": "user", "content": f"{prompt}"}

        # Gera resposta
        self.outputs = self.pipe(
            self.messages,
            max_new_tokens=150
        )

        self.concatenate_context()

        #retorna texto gerados
        return (self.outputs[0]["generated_text"][2]['content'])


# def hide_hours_of_dead_work():
#     """Working... but not as intended, the model was answering itself and going beyond the tokens given\n
#     might fix it later... if i can...
#     """
    
#     # from transformers import AutoTokenizer, AutoModelForCausalLM
#     # import json as j
#     # import torch
#     # # from fonte.var import *
#     # from var import *
#     # import os

#     #           + Rest  In  Peace +

#     # class llmodel:

#     #     def __init__(self, model_path=llmodel_path, context_file=True, max_context_length=30000) -> None:

#     #         self.device = "cuda" if torch.cuda.is_available() else "cpu"
#     #         self.max_context_length = max_context_length

#     #         # prepara o tokenizer e model
#     #         self.tokenizer = AutoTokenizer.from_pretrained(model_path)
#     #         self.model = AutoModelForCausalLM.from_pretrained(model_path, torch_dtype=torch.float16).to(self.device)

#     #         # prepara a fonte com contexto
#     #         self.context = f""""""
#     #         if context_file:
#     #             self.loadfiles()


#     #     def loadfiles(self) -> None:

#     #         with open(DATAPATH_treinos,'r') as treinos:
#     #             treinos = j.load(treinos)
#     #             treinos = j.dumps(treinos, indent=2)

#     #         with open(DATAPATH_treinos,'r') as exercicios:
#     #             exercicios = j.load(exercicios)
#     #             exercicios = j.dumps(exercicios, indent=4)

#     #         self.context += f"informações e formato de formatação:\n{treinos}\n\n{exercicios}\n\n"


#     #     def trim_context(self) -> None:
#     #         """evita que os tokens passe do limite. 
#     #         coloquei em 30k mas em teoria vai até 128k tokens"""
#     #         if len(self.context) > self.max_context_length:
#     #             self.context = self.context[-self.max_context_length:]


#     #     def generate_response(self, prompt:str, max_new_tokens=500, temperature=0.3, top_k=20, top_p=0.9) -> str:
#     #         """
#     #         gera a resposta em relação ao contexto e informações dos arquivos json.\n
#     #         max_new_tokens=20 é o tamanho em tokens da resposta | 1 to model limit (128k | not recomended)\n
#     #         temperature=0.3 é o equivalente a criatividade | 0 to 1.0 - 2.0\n
#     #         top_k=20 faz com que somente os 20 tokens mais provaveis sajam escolhidos | 1 to 50 - 100\n
#     #         top_p=0.9 não tenho total certeza mas parece que pode considerar a soma de tokens menos provaveis que da 0.9 (90%) na lista de top_k | 0.0 to 1.0

#     #         """
#     #         # termina o prompt
#     #         full_prompt = self.context + f"""Você é um assistente virtual que responde de forma concisa e educada.
#     # Estrutura da conversa:
#     # User: [mensagem do usuário]
#     # Model: [sua resposta]

#     # User: {prompt}
#     # Model:
#     # """

#     #         # Tokeniza e move para o gpu/cpu
#     #         inputs = self.tokenizer(full_prompt, return_tensors="pt").to(self.device)

#     #         # Gera a resposta
#     #         with torch.no_grad():
#     #             outputs = self.model.generate(
#     #                 **inputs,
#     #                 max_new_tokens=max_new_tokens,
#     #                 temperature=temperature,
#     #                 top_k=top_k,
#     #                 top_p=top_p
#     #             )

#     #         # transforma os tokens em texto
#     #         response:str = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            

#     #         # print(response) 
#     #         #atualiza o contexto
#     #         self.context += f"\n\n{prompt}"
#     #         self.trim_context()  # Trim context if too large

#     #         return response

#     #     def clear_context(self):
#     #         """limpa self.context."""
#     #         self.context = ""      

#     # os.system('cls')
#     # first_run = True
#     # while True:
#     #     if first_run == True: 
#     #         llama = llmodel()
#     #     prompt = input('\n: ')
#     #     if prompt == '/bye':
#     #         break
#     #     first_run = False
#     #     response = llama.generate_response(prompt)
#     #     print(response)
#     pass
