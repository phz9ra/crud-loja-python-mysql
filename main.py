import mysql.connector
from mysql.connector import Error
# aldwaldawdawdowa

def conectar():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="mysql",
            database="loja"
        )
        return conexao
    except Error as e:
        print(f"Erro de conexão: {e}")
        return None

def inserir_produto():
    nome = input("Nome do produto: ")
    descricao = input("Descrição: ")
    try:
        preco = float(input("Preço: "))
    except ValueError:
        print("Preço inválido.")
        return

    conexao = conectar()
    if not conexao:
        return
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO produtos (nome_produto, descricao, preco) VALUES (%s, %s, %s)",
            (nome, descricao, preco)
        )
        conexao.commit()
        print("Produto inserido com sucesso!")
    except Error as e:
        print(f"Erro ao inserir produto: {e}")
    finally:
        cursor.close()
        conexao.close()

def listar_produtos():
    conexao = conectar()
    if not conexao:
        return
    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM produtos")
        produtos = cursor.fetchall()
        if not produtos:
            print("Nenhum produto cadastrado.")
        else:
            print(f"\n{'ID':<5} {'Nome':<25} {'Descrição':<30} {'Preço':>10}")
            print("-" * 72)
            for p in produtos:
                print(f"{p[0]:<5} {p[1]:<25} {p[2]:<30} R${p[3]:>9.2f}")
        print()
    except Error as e:
        print(f"Erro ao listar produtos: {e}")
    finally:
        cursor.close()
        conexao.close()

def atualizar_produto():
    try:
        id_produto = int(input("ID do produto a atualizar: "))
    except ValueError:
        print("ID inválido.")
        return

    nome = input("Novo nome do produto: ")
    descricao = input("Nova descrição: ")
    try:
        preco = float(input("Novo preço: "))
    except ValueError:
        print("Preço inválido.")
        return

    conexao = conectar()
    if not conexao:
        return
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "UPDATE produtos SET nome_produto=%s, descricao=%s, preco=%s WHERE id=%s",
            (nome, descricao, preco, id_produto)
        )
        conexao.commit()
        if cursor.rowcount == 0:
            print("Nenhum produto encontrado com esse ID.")
        else:
            print("Produto atualizado com sucesso!")
    except Error as e:
        print(f"Erro ao atualizar produto: {e}")
    finally:
        cursor.close()
        conexao.close()

def remover_produto():
    try:
        id_produto = int(input("ID do produto a remover: "))
    except ValueError:
        print("ID inválido.")
        return

    conexao = conectar()
    if not conexao:
        return
    try:
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM produtos WHERE id=%s", (id_produto,))
        conexao.commit()
        if cursor.rowcount == 0:
            print("Nenhum produto encontrado com esse ID.")
        else:
            print("Produto removido com sucesso!")
    except Error as e:
        print(f"Erro ao remover produto: {e}")
    finally:
        cursor.close()
        conexao.close()

def menu():
    opcoes = {
        "1": ("Inserir produto", inserir_produto),
        "2": ("Listar produtos", listar_produtos),
        "3": ("Atualizar produto", atualizar_produto),
        "4": ("Remover produto", remover_produto),
        "5": ("Sair", None),
    }
    while True:
        print("\n===== LOJA - GERENCIADOR DE PRODUTOS =====")
        for chave, (descricao, _) in opcoes.items():
            print(f"  {chave}. {descricao}")
        print("==========================================")
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "5":
            print("Encerrando o programa. Até mais!")
            break
        elif escolha in opcoes:
            _, funcao = opcoes[escolha]
            funcao()
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()
