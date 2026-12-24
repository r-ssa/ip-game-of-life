#ficheiros

#Bibliotecas
import pickle


def criar_ficheiro(dados,nome_ficheiro):

    f=open(nome_ficheiro,'wb')  # noqa: SIM115

    pickle.dump(dados,f)

    f.close()


def abrir_ficheiro(nome_ficheiro):

    f=open(nome_ficheiro,'rb')  # noqa: SIM115

    dados=pickle.load(f)

    f.close()

    return dados
