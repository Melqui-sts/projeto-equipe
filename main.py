tarefas = []

def adicionar_tarefa(titulo):
    tarefas.append({"titulo": titulo, "concluida": False})
    print(f"Tarefa '{titulo}' adicionada!")

def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    for i, t in enumerate(tarefas, start=1):
        status = "OK" if t["concluida"] else "Pendente"
        print(f"{i}. [{status}] {t['titulo']}")

if __name__ == "__main__":
    adicionar_tarefa("Configurar repositório da equipe")
    adicionar_tarefa("Revisar Pull Requests")
    listar_tarefas()