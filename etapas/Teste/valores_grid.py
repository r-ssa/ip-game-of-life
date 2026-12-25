#BIBLIOTECAS

import random #para os numeros aleatorios


def valor_grid(xCells, yCells,prob): #prob vai de 0 a 1
    grid = [] #grelha comeca vazia
    
    for i in range(yCells): #cria a linha yCells vezes

        lin = []  #linha da grelha
        
        for j in range(xCells): #cria a coluna xCells vezes
            if random.random()<prob: #calha um numero de 0 a 1, se for menor q prob fica viva
                lin.append(True) #viva
            else: #se nao
                lin.append(False) #morta
                
        grid.append(lin) #mete a linha na grelha

    return grid #devolve a grelha feita
