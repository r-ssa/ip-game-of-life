#ficheiros

#bibliotecas
import os #para ver se o ficheiro existe
import pickle #para guardar e ler os dados


def criar_ficheiro(dados,nome_ficheiro): #guarda a simulacao

    f=open(nome_ficheiro,'wb')  # noqa: SIM115 #abre para escrever, wb = write binary

    pickle.dump(dados,f) #mete os dados no ficheiro

    f.close() #fecha o ficheiro


def abrir_ficheiro(nome_ficheiro): #le uma simulacao guardada

    if not os.path.exists(nome_ficheiro): #se o ficheiro nao existir
        print('O ficheiro nao existe') #avisa
        return [] #lista vazia, ou seja nao carregou nada

    f=open(nome_ficheiro,'rb')  # noqa: SIM115 #abre para ler, rb = read binary

    dados=pickle.load(f) #tira os dados do ficheiro

    f.close() #fecha o ficheiro

    return dados #devolve os dados
