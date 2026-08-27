
class Tarefa: 
    def __init__(self, nome, descricao):
        self.nome = nome
        self.descricao = descricao



class Gerenciador:
    def __init__(self):
        self.lista_de_tarefas = []


    def criar_tarefa(self, nome, descricao):
    # associa o nome da tarefa a sua descrição no dicionario
     nova_Tarefa = Tarefa(nome, descricao)
     self.lista_de_tarefas.append(nova_Tarefa)
        

    def excluir_tarefa(self, nome):
      for tarefa in self.lista_de_tarefas:
       if tarefa.nome == nome:
          self.lista_de_tarefas.remove(tarefa)
          print("Tarefa excluida com sucesso!")
          break 
      else:
         print("tarefa não encontrada")


    def listar_tarefas(self):
       for tarefa in self.lista_de_tarefas:
          print(f"Nome: {tarefa.nome} - Descrição: {tarefa.descricao}")
          

# Criando a tarefa 1 
meu_gerenciador = Gerenciador()  
meu_gerenciador.criar_tarefa("correr", "correr 5 km de manha")
meu_gerenciador.criar_tarefa("estudar", "estudar 1h de ingles")
meu_gerenciador.criar_tarefa("passear", "passear no park")


# Excluindo a tarefa 2
meu_gerenciador.excluir_tarefa("estudar")



#criando o menu


while True:
  print("\n--- <MENU_DE_GERENCIAMENTO>---")
  print("1. criar tarefa")
  print("2. excluir tarefa")
  print("3. listar tarefas")
  print("4. Sair")

  opcao = int(input("Digite o número da opção desejada: "))
  if opcao == 1:
     nome_tarefa = input("Digite o nome da tarefa: ")
     desc_tarefa = input("Digite a descrição da tarefa: ")
     print("tarefa criada com sucesso")

     meu_gerenciador.criar_tarefa(nome_tarefa, desc_tarefa)
     # pede o nome, pede a descrição e chama meu gerenciador 
     pass
  elif opcao == 2:
     nome_tarefa = input("Digite o nome da tarefa: ")
     meu_gerenciador.excluir_tarefa(nome_tarefa)
     # pede o nome da tarefa pra excluir 
     pass
  elif opcao == 3:
     meu_gerenciador.listar_tarefas()
     
     # chama o método de listar
     pass
  elif opcao == 4:
    print("Saindo do sistema...")
    break # o break agora faz sentido aqui, pois encerra o programa voluntariamente
