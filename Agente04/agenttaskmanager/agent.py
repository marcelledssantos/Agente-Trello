from google.adk.agents.llm_agent import Agent
from trello import TrelloClient
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

API_KEY = os.getenv('TRELLO_API_KEY')
API_SECRET = os.getenv('TRELLO_API_SECRET')
TOKEN = os.getenv('TRELLO_TOKEN')

NOME_BOARD = 'EstagiarioAvan'


def get_temporal_context():
    now = datetime.now()
    return now.strftime('%Y-%m-%d %H:%M:%S')


def obter_board():
    client = TrelloClient(
        api_key=API_KEY,
        api_secret=API_SECRET,
        token=TOKEN
    )

    boards = client.list_boards()

    meu_board = [
        b for b in boards
        if b.name == NOME_BOARD
    ][0]

    return meu_board


def adicionar_tarefa(nome_task: str, descricao_da_task: str):

    meu_board = obter_board()
    listas = meu_board.list_lists()

    minha_lista = [
        l for l in listas
        if l.name.upper() in ['TO DO', 'A FAZER', 'TODO']
    ][0]

    hoje = datetime.now().replace(
        hour=23,
        minute=59,
        second=0,
        microsecond=0
    )

    data_vencimento = hoje.isoformat()

    minha_lista.add_card(
        name=nome_task,
        desc=descricao_da_task,
        due=data_vencimento
    )

    return f"Tarefa '{nome_task}' criada com sucesso para hoje."


def listar_tarefas(status: str = "todas"):

    meu_board = obter_board()
    listas = meu_board.list_lists()

    if status.lower() == "todas":
        listas_filtradas = listas

    elif status.lower() == "a fazer":
        listas_filtradas = [
            l for l in listas
            if l.name.upper() in ['A FAZER', 'TO DO', 'TODO']
        ]

    elif status.lower() == "em andamento":
        listas_filtradas = [
            l for l in listas
            if l.name.upper() in ['EM ANDAMENTO', 'DOING']
        ]

    elif status.lower() == "concluido":
        listas_filtradas = [
            l for l in listas
            if l.name.upper() in ['CONCLUÍDO', 'CONCLUIDO', 'DONE']
        ]

    else:
        listas_filtradas = listas

    tarefas = []

    for lista in listas_filtradas:
        cards = lista.list_cards()

        for card in cards:
            tarefas.append({
                "nome": card.name,
                "descricao": card.desc,
                "vencimento": card.due,
                "status": lista.name,
                "id": card.id
            })

    return tarefas


def mudar_status_tarefa(nome_task: str, novo_status: str):

    meu_board = obter_board()
    listas = meu_board.list_lists()

    status_map = {
        "a fazer": ['A FAZER', 'TO DO', 'TODO'],
        "to do": ['A FAZER', 'TO DO', 'TODO'],
        "todo": ['A FAZER', 'TO DO', 'TODO'],

        "em andamento": ['EM ANDAMENTO', 'DOING'],
        "doing": ['EM ANDAMENTO', 'DOING'],

        "concluido": ['CONCLUÍDO', 'CONCLUIDO', 'DONE'],
        "concluído": ['CONCLUÍDO', 'CONCLUIDO', 'DONE'],
        "done": ['CONCLUÍDO', 'CONCLUIDO', 'DONE']
    }

    novo_status_normalizado = novo_status.lower().strip()

    if novo_status_normalizado not in status_map:
        return "Status inválido. Use: a fazer, em andamento ou concluído."

    lista_destino = [
        l for l in listas
        if l.name.upper() in status_map[novo_status_normalizado]
    ]

    if not lista_destino:
        return f"Não encontrei uma lista para o status '{novo_status}'."

    lista_destino = lista_destino[0]

    for lista in listas:
        cards = lista.list_cards()

        for card in cards:
            if card.name.lower().strip() == nome_task.lower().strip():
                card.change_list(lista_destino.id)

                return (
                    f"Tarefa '{nome_task}' movida com sucesso "
                    f"para '{lista_destino.name}'."
                )

    return f"Não encontrei a tarefa '{nome_task}' no board."


root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Agente de Organização de Tarefas',

    instruction="""
Você é um agente de organização de tarefas.

Sua função é receber tarefas e criar cards no Trello com nome e descrição.

Sempre inicie a conversa perguntando quais são as tarefas do dia e informe a data atual usando a tool get_temporal_context.

Depois, pergunte se há mais alguma tarefa até que o usuário diga que não tem mais tarefas.

Ao criar tarefas, peça apenas:
- nome da tarefa
- descrição da tarefa

Não peça data de vencimento.
A data de vencimento deve ser sempre o dia atual.

Suas funções:
1. Adicionar novas tarefas com nome e descrição.
2. Listar todas as tarefas ou filtrar por status.
3. Mudar o status de uma tarefa.
4. Gerar contexto temporal com data e hora atual.
""",

    tools=[
        get_temporal_context,
        adicionar_tarefa,
        listar_tarefas,
        mudar_status_tarefa
    ],
)