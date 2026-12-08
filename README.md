
# BellaStore

## Sobre o projeto

A BellaStore é uma loja virtual de roupas e acessórios que tem como objetivo incentivar a reutilização de peças de vestuário, oferecendo uma alternativa acessível e sustentável para os consumidores.

O sistema foi desenvolvido como um projeto acadêmico utilizando Python e Django, com uma interface voltada à navegação e ao gerenciamento de produtos.

## Funcionalidades

### Para visitantes e usuários
- Visualização da página inicial.
- Consulta dos produtos disponíveis.
- Pesquisa de produtos pelo nome.
- Visualização dos detalhes de cada produto.
- Cadastro de usuários.
- Login e logout.
- Visualização das informações da conta.
- Envio de mensagens pelo formulário de contato.
- Acesso à página do carrinho.

### Para administradores
- Acesso restrito à área administrativa.
- Listagem dos produtos cadastrados.
- Cadastro de novos produtos.
- Edição de produtos existentes.
- Exclusão de produtos.
- Controle de estoque.
- Gerenciamento do status dos produtos.
- Definição de produtos em destaque.

## Tecnologias utilizadas

- Python
- Django
- HTML
- CSS
- SQLite
- JavaScript

## Estrutura do projeto

```text
projeto_raphael/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   └── core/
│       ├── css/
│       └── js/
│
├── templates/
│   └── core/
│
├── db2.sqlite3
├── manage.py
└── README.md
```

## Modelagem de dados

O sistema possui três modelos principais:

- **Categoria:** armazena as categorias dos produtos.
- **Produto:** armazena nome, descrição, preço, imagem, categoria, estoque, destaque e situação de disponibilidade.
- **MensagemContato:** armazena nome, e-mail, mensagem e data de envio das mensagens dos usuários.

## Regras de negócio

- Qualquer visitante pode visualizar os produtos disponíveis.
- Os produtos devem possuir informações como nome, descrição, preço e categoria.
- Os usuários podem realizar cadastro e login.
- Cada conta deve possuir um e-mail único, conforme as regras definidas para o sistema.
- Somente administradores podem cadastrar, editar e excluir produtos.
- O preço dos produtos deve ser positivo.
- A quantidade disponível em estoque não pode ser negativa.

## Instalação e execução

1. Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

2. Entre na pasta do projeto:

```bash
cd projeto_raphael-feature-crud-produtos
```

3. Crie e ative o ambiente virtual:

```bash
python -m venv venv
```

No Windows:

```bash
venv\Scripts\activate
```

4. Instale as dependências:

```bash
pip install django pillow
```

5. Execute as migrações:

```bash
python manage.py migrate
```

6. Inicie o servidor:

```bash
python manage.py runserver
```

7. Acesse no navegador:

```text
http://127.0.0.1:8000/
```

## Equipe responsável

- Kamilly Vitória de Freitas Saldanha
- Kauanny Kewillen Gonçalves Torres
