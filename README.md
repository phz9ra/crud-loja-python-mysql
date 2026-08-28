<div align="center">

# CRUD Loja — Python + MySQL

Sistema de gerenciamento de produtos executado no terminal, desenvolvido em Python com persistência em MySQL.

![Python](https://img.shields.io/badge/Python-0D1117?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-0D1117?style=for-the-badge&logo=mysql&logoColor=white)

</div>

---

## `> sobre_o_projeto`

Projeto acadêmico focado na prática de operações **CRUD** e integração entre Python e banco de dados relacional.

A aplicação permite cadastrar, consultar, editar e remover produtos por meio de um menu interativo no terminal.

## `> funcionalidades`

- Cadastro de produtos
- Listagem dos produtos armazenados
- Atualização de nome, descrição e preço
- Exclusão de produtos por ID
- Validação básica de entradas
- Persistência dos dados em MySQL

## `> stack`

- **Python**
- **MySQL**
- **mysql-connector-python**

## `> estrutura`

```text
.
├── main.py
├── banco.sql
├── requirements.txt
└── README.md
```

## `> executando_localmente`

1. Crie o banco utilizando o arquivo `banco.sql`.
2. Ajuste, se necessário, as credenciais da conexão MySQL em `main.py`.
3. Instale o conector:

```bash
pip install mysql-connector-python
```

4. Execute:

```bash
python main.py
```

## `> objetivo`

O projeto foi desenvolvido como exercício prático de backend, banco de dados e manipulação de dados com Python.

---

<div align="center">

Desenvolvido por **Pedro Henrique** · [@phz9ra](https://github.com/phz9ra)

</div>
