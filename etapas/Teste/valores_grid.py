import random

def valor_grid(xCells, yCells):
    grid = []
    
    for i in range(yCells): #cria a linha xcells vezes

        lin = []  #linha da grelha
        
        for j in range(xCells):
            
            lin.append(random.randint(0, 1))
        
        grid.append(lin)

    return grid    
