# API Biblioteca

Projeto desenvolvido com FastAPI para gerenciamento de autores e livros, utilizando banco de dados SQLite, SQLAlchemy para mapeamento ORM e Alembic para controle de migrações.

## Tecnologias Utilizadas

* Python
* FastAPI
* Poetry
* Uvicorn
* SQLAlchemy
* SQLite
* Alembic

## Estrutura do Projeto

```txt
app/
├── core/
├── models/
├── routers/
├── schemas/
├── main.py

alembic/
alembic.ini
```

## Funcionalidades

### Autores

* Cadastro de autores
* Listagem de autores
* Atualização de autores
* Remoção de autores

### Livros

* Cadastro de livros
* Listagem de livros
* Atualização de livros
* Remoção de livros

## Banco de Dados

O projeto utiliza SQLite como banco de dados local e SQLAlchemy para manipulação dos dados.

As migrações do banco são gerenciadas pelo Alembic.

## Como Executar

Instalar as dependências:

```bash
python -m poetry install
```

Executar a aplicação:

```bash
python -m poetry run uvicorn app.main:app --reload
```

Acessar a documentação:

```txt
http://127.0.0.1:8000/docs
```

## Autor

Projeto acadêmico desenvolvido para a disciplina de Desenvolvimento de APIs com FastAPI.
