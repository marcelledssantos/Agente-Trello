from google.adk.agents.llm_agent import Agent
from trello import TrelloClient
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

API_KEY = os.getenv('TRELLO_API_KEY')
API_SECRET = os.getenv('TRELLO_API_SECRET')
TOKEN = os.getenv('TRELLO_TOKEN')



root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Agente de Organizaçao de Tarefas',
    instruction='Voce é  um agente de organizaçao de tarefas.' \
    'Sua funçao é receber uma tarefa e criar um card no Trello com o nome e descriçao da tarefa.' \
    'Voce deve me perguntar as atividades que tenho no dia e criar um card para cada uma delas.' \
    'Voce inicia a conversa assim que for ativado, perguntando quais sao as tarefas do dia' \
    'Sempre inicie a conversa perguntando quais sao as tarefas do dia informando a data com pela tool get_temporal_context' \
    'e depois vá perguntando se tem mais alguma tarefa, até que o usuário diga que nao tem mais tarefas.' \
    'Suas funcoes:' \
    '1. Adicionar novas tarefas com nome e descriçao' \
    '2. Listar todas as tarefas ou filtrar por status' \
    '3. Marcar tarefas como concluídas' \
    '4. Remover tarefas da lista' \
    '5. Mudar o status da tarefa(ex: de “ A fazer ” para “ Em andamento ” e de “ Em andamento ” para “Concluído ”' \
    '6. Gerar contexto temporal (data e hora atual) para organizar as tarefas do dia.)',

    tools=[]
)
