# 🤖 Agente de Organização de Tarefas com Google ADK + Trello

Agente inteligente desenvolvido com Google ADK e integração com Trello para criação e gerenciamento automático de tarefas utilizando linguagem natural.

---

## 🚀 Funcionalidades

- ✅ Criar tarefas automaticamente no Trello
- ✅ Listar tarefas
- ✅ Filtrar tarefas por status
- ✅ Alterar status das tarefas
- ✅ Contexto temporal automático
- ✅ Conversa interativa com Gemini 2.5 Flash

---

## 🛠️ Tecnologias

- Python 3
- Google ADK
- Gemini 2.5 Flash
- Trello API
- py-trello
- python-dotenv

---

## 📁 Estrutura do Projeto

```bash
Agente-Trello/
│
├── agent.py
├── .env
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Configuração do Ambiente

### 1. Clone o repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd Agente-Trello
```

---

### 2. Crie o ambiente virtual

Linux / Mac:

```bash
python3 -m venv .lab-dio
source .lab-dio/bin/activate
```

Windows:

```bash
python -m venv .lab-dio
.lab-dio\Scripts\activate
```

---

### 3. Instale as dependências

```bash
pip install google-adk
pip install py-trello
pip install python-dotenv
```

ou:

```bash
pip install -r requirements.txt
```

---

## 🔐 Configuração das Credenciais

Crie um arquivo `.env` na raiz do projeto:

```env
TRELLO_API_KEY=sua_api_key
TRELLO_API_SECRET=sua_api_secret
TRELLO_TOKEN=seu_token
```

---

## 📌 Estrutura esperada no Trello

O agente procura automaticamente um board chamado:

```text
EstagiarioAvan
```

E listas com os seguintes nomes:

```text
A Fazer
Em Andamento
Concluído
```

Também são aceitas versões em inglês:

```text
TO DO
DOING
DONE
```

---

## ▶️ Executando o Projeto

Ative o ambiente virtual:

```bash
source .lab-dio/bin/activate
```

Execute o ADK:

```bash
adk web
```

Abra no navegador:

```text
http://127.0.0.1:8000
```

---

## 💬 Exemplos de Uso

### Criar tarefa

```text
Preciso estudar Python hoje
```

---

### Listar tarefas

```text
Liste minhas tarefas
```

ou:

```text
Liste minhas tarefas em andamento
```

---

### Alterar status

```text
Mude a tarefa "Estudar Python" para concluído
```

---

## ✅ Funcionalidades Implementadas

- [x] Criar tarefas
- [x] Listar tarefas
- [x] Filtrar tarefas por status
- [x] Alterar status de tarefas
- [x] Contexto temporal automático
- [x] Integração com Gemini
- [x] Integração com Trello

---

## 🔒 Segurança

O projeto utiliza `.env` para armazenar credenciais sensíveis.

O `.gitignore` já está configurado para impedir o envio de:

- Tokens
- API Keys
- Ambientes virtuais
- Arquivos temporários

---

## 🚧 Melhorias Futuras

- [ ] Remover tarefas
- [ ] Editar tarefas
- [ ] Prioridades
- [ ] Etiquetas
- [ ] Integração com Google Calendar
- [ ] Dashboard Web
- [ ] Notificações automáticas

---

## 👩‍💻 Autor

Marcelle Santos

- GitHub: https://github.com/marcelledssantos
- LinkedIn: https://www.linkedin.com/in/marcelle-s-antos
