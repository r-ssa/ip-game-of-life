#BIBLIOTECAS

import random


def valor_grid(xCells, yCells,prob):
    grid = []
    
    for i in range(yCells): #cria a linha xcells vezes

        lin = []  #linha da grelha
        
        for j in range(xCells): #cria a coluna xCells vezes
            if random.random()<prob:
                lin.append(1)
            else:
                lin.append(0)
                
        grid.append(lin)

    return grid    
