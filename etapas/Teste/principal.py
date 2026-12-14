import random,turtle
import desenhar_grid

opcao = -1





#MENU

while opcao != 0:
    print("1 - Abrir janela de simulação")
    print("0 - Sair")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        xCells = 10
        yCells = 10
        dCell = 40
        #while xCells <= 0 or yCells <= 0 or dCell <= 0:
            #xCells = int(input("Indique a largura da grelha (nº de células): "))
            #yCells = int(input("Indique a altura da grelha (nº de células): "))
            #dCell = int(input("Indique o tamanho da célula (em píxeis): "))

        altura = yCells * dCell #Altura da janela
        largura = xCells * dCell #Largura da janela

#valores da grid
        grid=[]
        for j in range(yCells):
            
            lin = []
            
            for i in range(xCells):
                
                valor = random.randint(1,100)
                
                lin.append(valor)
                
            grid.append(lin)
                       
            
            
        #print(grid)
        
        print("inicio da grelha")
        
        for lin in grid:
            
            print(lin)
            
        print(len(grid))
        
        print(grid[0][0])
        
        print("fim da grelha")
        
        input("Pressione ENTER para confirmar")
        
        screen=turtle.Screen()
        turtle.setup(altura+30,largura+30)#largura + 30, altura + 30
        turtle.setworldcoordinates(0, 0, largura, altura) #Origem no canto superior esquerdo
        turtle.title("Conway's Game of Life")
        turtle.hideturtle()
        turtle.speed(0)
        turtle.tracer(0,0)        
        
        desenhar_grid.desenhar_grid(xCells,yCells,dCell)
        
        for i in range(len(grid)):
            for j in range(len(grid)):
                x=0+(dCell*i)
                y=0+(dCell*j)
                if grid[i][j]>50:
                    desenhar_grid.draw_square(dCell,x,y)
                    
        screen.update()
        turtle.mainloop()        
    
    elif opcao != 0:
        
        print("Opção inválida.")
        
if opcao==0:
    
    print('Fim')