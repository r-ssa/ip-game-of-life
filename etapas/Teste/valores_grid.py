import random

def valores_grid(xCells,yCells):
            grid=[]
            for i in range(xCells):
                        n=xCells
            
                        lin= random.sample(range(1,100),n)            
                        print(lin)
            for j in range(yCells):
                        grid.append(lin)
                        print(grid)    