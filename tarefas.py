import sqlite3
from datetime import datetime

conn = sqlite3.connect("tarefas.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    descricao TEXT,
    prioridade TEXT,
    concluida INTEGER DEFAULT 0,
    data_criacao TEXT
)
""")
conn.commit()

def adicionar_tarefa():
    titulo = input("Título da tarefa: ")
    descricao = input("Descrição: ")
    prioridade = input("Prioridade (baixa, média, alta): ")
    data_criacao = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO tarefas (titulo, descricao, prioridade, data_criacao) VALUES (?, ?, ?, ?)",
        (titulo, descricao, prioridade, data_criacao)
    )
    conn.commit()
    print("Tarefa adicionada com sucesso!")

def listar_tarefas():
    print("\nFiltrar por (1) Todas, (2) Prioridade, (3) Status")
    opcao = input("Escolha: ")
    if opcao == "2":
        prioridade = input("Digite a prioridade (baixa, média, alta): ")
        cursor.execute("SELECT * FROM tarefas WHERE prioridade = ?", (prioridade,))
    elif opcao == "3":
        status = input("Digite o status (0 = pendente, 1 = concluída): ")
        cursor.execute("SELECT * FROM tarefas WHERE concluida = ?", (status,))
    else:
        cursor.execute("SELECT * FROM tarefas")
    tarefas = cursor.fetchall()
    print("\n---- LISTA DE TAREFAS ----")
    for t in tarefas:
        print(f"ID: {t[0]} | Título: {t[1]} | Prioridade: {t[3]} | Concluída: {t[4]} | Criada em: {t[5]}")
    print("---------------------------\n")

def concluir_tarefa():
    id_tarefa = input("Digite o ID da tarefa a marcar como concluída: ")
    cursor.execute("UPDATE tarefas SET concluida = 1 WHERE id = ?", (id_tarefa,))
    conn.commit()
    print("Tarefa marcada como concluída!")

def excluir_tarefa():
    id_tarefa = input("Digite o ID da tarefa a excluir: ")
    cursor.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
    conn.commit()
    print("Tarefa excluída com sucesso!")

def menu():
    while True:
        print("\n=== GERENCIADOR DE TAREFAS ===")
        print("1 - Adicionar nova tarefa")
        print("2 - Listar tarefas")
        print("3 - Marcar tarefa como concluída")
        print("4 - Excluir tarefa")
        print("0 - Sair")
        escolha = input("Escolha uma opção: ")
        if escolha == "1":
            adicionar_tarefa()
        elif escolha == "2":
            listar_tarefas()
        elif escolha == "3":
            concluir_tarefa()
        elif escolha == "4":
            excluir_tarefa()
        elif escolha == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()
    conn.close()
