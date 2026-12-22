#Principal novo

#BIBLIOTECAS

import time
import turtle

import desenhar_grid
import REGRAS
import valores_grid

#MENU

opcao = -1

while opcao != 0:
    print("1 - Abrir janela de simulação")
    print("0 - Sair")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        xCells = 0
        yCells = 0
        dCell = 0
        while xCells <= 0 or yCells <= 0 or dCell <= 0:
            xCells = int(input("Indique a largura da grelha (nº de células): "))
            yCells = int(input("Indique a altura da grelha (nº de células): "))
            dCell = int(input("Indique o tamanho da célula (em píxeis): "))

        geracoes=int(input("Indique o número de gerações a simular: ")) #O utilizador escolhe o numero de gerações a simular

        altura = yCells * dCell #Altura da janela
        largura = xCells * dCell #Largura da janela

        #valores da grid
        
        grid = valores_grid.valor_grid(xCells,yCells)
                          
        print("Início da grelha")
        
        for lin in range(yCells-1,-1,-1): #print da grelha de baixo para cima, para coincidir com a posição das células na janela #a linha 0 exite a ultima linha é sempre yCells-1
            
            print(grid[lin])
        
        print("Fim da grelha")
        
        input("Pressione ENTER para confirmar")

        #Ecra de simulação
        
        screen=turtle.Screen()
        turtle.setup(largura+30,altura+30)#largura + 30, altura + 30
        turtle.setworldcoordinates(0, 0, largura, altura) #Origem no canto superior esquerdo
        turtle.title("Conway's Game of Life")
        turtle.hideturtle()
        turtle.speed(0)
        turtle.tracer(0,0)        

        #Desenhar a grelha
        
        for n in range(geracoes):
            turtle.clear()
            desenhar_grid.desenhar_gridk(xCells,yCells,dCell)

            for i in range(yCells):
                for j in range(xCells):
                    if grid[i][j]==1:
                        x=j*dCell
                        y=i*dCell
                        desenhar_grid.draw_square(dCell,x,y)

            screen.update()    
            grid=REGRAS.proxima_geracao(grid,xCells,yCells)
            time.sleep(0.2)


        turtle.mainloop()        
    
    elif opcao != 0:
        
        print("Opção inválida.")
        
if opcao==0:
    
    print('Fim')
