# API Biblioteca

Projeto desenvolvido utilizando FastAPI para gerenciamento simples de autores e livros.

## Tecnologias utilizadas

- Python
- FastAPI
- Poetry
- Uvicorn

## Funcionalidades

- Cadastro de autores
- Listagem de autores
- Atualização de autores
- Remoção de autores

- Cadastro de livros
- Listagem de livros
- Atualização de livros
- Remoção de livros

## Como executar

Instale as dependências:

```bash
python -m poetry install
```

Execute o projeto:

```bash
python -m poetry run uvicorn app.main:app --reload
```

Acesse:

```txt
http://127.0.0.1:8000/docs
```