lista = []
id_tarefa = 1


def menu():
    while True:

        print(f'\n1 Adicionar tarefa')
        print(f'2 Listar Tarefas')
        print(f'3 Marcar tarefa como concluída')
        print(f'4 Remover tarefa')
        print(f'5 Editar tarefa')
        print(f'0 sair')

        try:

            opcao = int(input('Digite uma opção: '))
            return opcao
        except ValueError:
            print('Digite apenas números válidos.')
        
def fortarefa(lista):
     for tarefa in lista:
        print(f'id: {tarefa["id"]} | Tarefa: {tarefa["titulo"]} | Status: {tarefa["status"]} ')
    

def adicionar_tarefa(lista):
    global id_tarefa
 

    tarefa = {}
    titulo = input('Digite o nome da sua tarefa: ')
    
    
    tarefa['status'] = 'pendente'
    tarefa['titulo'] = titulo
    tarefa['id'] = id_tarefa

    id_tarefa += 1

    lista.append(tarefa)
    
def listar_tarefas(lista):
    if lista:
        fortarefa(lista)
    else:
        print('\nTarefa não encontrada. ')

def marcar_como_concluida(lista):

    if lista:
       fortarefa(lista)

       while True:    
            try:
                id_da_tarefa = int(input('Digite o id da tarefa que deseja marcar como concluída: '))
            except ValueError:
                print('Digite apenas números válidos')
                continue
       
            for tarefa in lista:
                if tarefa['id'] == id_da_tarefa:
                    tarefa['status'] = 'Concluída'
                    print('\nTarefa marcada como concluída! ')
                    return
            print('\nTarefa não encontrada. ')
        
    else:
        print('\nNão há tarefas para marcar como concluída. ')

def remover_tarefa(lista):
    if lista:
        fortarefa(lista)

        while True:
            try:
                id_da_tarefa = int(input('Digite o id da tarefa que deseja remover: '))
            except ValueError:
                print('Digite apenas números válidos.')
                continue
    
            for tarefa in lista:
                if id_da_tarefa == tarefa['id']:
                   lista.remove(tarefa)
                   print('\nTarefa removida com sucesso! ')
                   return
            print('\nTarefa não encontrada. ')

    else:
        print('\nNão há tarefas para remover. ')       

def editar_tarefa(lista):
    if lista:
        fortarefa(lista)
        
        while True:
            try:
                id_da_tarefa = int(input('Digite o id da tarefa que deseja editar: '))
            except ValueError:
                print('Digite apenas números válidos.')
                continue

            for tarefa in lista:
                if id_da_tarefa == tarefa['id']:
                    tarefa['titulo'] = input('Qual o novo título da tarefa? ')
                    print('Tarefa editada com sucesso! ')
                    return
            print('\nTarefa não encontrada')
    else:
        print('\nNão há tarefas para editar.  ')    
        
    

    

   
    




if __name__ == "__main__":
    while True:
        opcao = menu()

        if opcao == 1:
            adicionar_tarefa(lista)
    
        elif opcao == 2:    
            listar_tarefas(lista)
    
        elif opcao == 3:   
            marcar_como_concluida(lista)

        elif opcao == 4:
            remover_tarefa(lista)
        
        elif opcao == 5:    
            editar_tarefa(lista)
    
        elif opcao == 0:
            print('Encerrando programa... ')
         
            if lista:
                print('Sua tabela de tarefas ficou assim: ')
                listar_tarefas(lista)
            break
        else:
            print('Opção inválida')
