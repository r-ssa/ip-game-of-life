#Principal novo

#BIBLIOTECAS

import time
import turtle

import desenhar_grid
import ficheiros  # type: ignore
import REGRAS
import valores_grid

#Valores essenciais

opcao = -1
dados=[]

#MENU

while opcao != 0:
    print("1 - Abrir janela de simulação")
    print('2 - Carregar a simulação de um ficheiro')
    print("0 - Sair")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:

        if len(dados)==0:

            print('Nenhuma simulação carregada')
        
            #xCells = int(input("Indique a largura da grelha (nº de células): "))
            #yCells = int(input("Indique a altura da grelha (nº de células): "))
            #dCell = int(input("Indique o tamanho da célula (em píxeis): "))
            xCells=10
            yCells=10
            dCell=40

            if xCells > 0 or yCells > 0 or dCell > 0:
                
                #geracoes=int(input("Indique o número de gerações a simular: ")) #O utilizador escolhe o numero de gerações a simular
                geracoes=5
                altura = yCells * dCell #Altura da janela
                largura = xCells * dCell #Largura da janela

                #valores da grid
                
                #probi=float(input('Qual a probabilidade de uma célula ser viva (em percentagem)?'))
                probi=50
                probf=probi/100

                grid = valores_grid.valor_grid(xCells,yCells,probf)

                dados=[xCells,yCells,dCell,probi,geracoes,grid] #dados que são guardados se o utilizador quiser
                                
                print("Início da grelha")
                
                for lin in range(yCells-1,-1,-1): #print da grelha de baixo para cima, para coincidir com a posição das células na janela #a linha 0 exite a ultima linha é sempre yCells-1 
                    print(grid[lin])
                
                print("Fim da grelha")


                
                input("Pressione ENTER para confirmar")

                #Ecrã de simulação
                
                turtle.Turtle._screen = None            #esquece a janela antiga
                turtle.TurtleScreen._RUNNING = True     #diz ao turtle que pode voltar a desenhar


                screen=turtle.Screen()
                turtle.setup(largura+30,altura+30)#largura + 30, altura + 30
                turtle.screensize(largura,altura)
                turtle.setworldcoordinates(0, 0, largura, altura) #Origem no canto superior esquerdo
                turtle.title("Conway's Game of Life")
                turtle.hideturtle()
                turtle.speed(0)
                turtle.tracer(0,0)        

                #Desenhar a grelha
                
                antiga=grid

                for n in range(geracoes):
                    turtle.clear()
                    desenhar_grid.desenhar_gridk(xCells,yCells,dCell)

                    for i in range(yCells):
                        for j in range(xCells):
                            x=j*dCell
                            y=i*dCell
                            if grid[i][j]==1:
                                desenhar_grid.draw_square(dCell,x,y,'black')
                            elif antiga[i][j]==1:
                                desenhar_grid.draw_square(dCell,x,y,'gray85')
                            
                    screen.update()
                    antiga=grid    
                    grid=REGRAS.proxima_geracao(grid,xCells,yCells)
                    time.sleep(0.2)

                turtle.done()        

                #Gravar simulação

                op=-2

                while op!='sim' and op!='nao':
                    op=input('Deseja gravar esta simulação? (sim ou nao) ').lower()

                    if op=='sim':
                        nome_ficheiro=str(input('Qual o nome que deseja dar ao ficheiro?'))
                        ficheiros.criar_ficheiro(dados,nome_ficheiro)

                    elif op=='nao':
                        opcao=-1
                dados=[]                    

            else:
                print('Valores inválidos')

        else:

            print('Simulação encontrada!')

            xCells=dados[0]
            yCells=dados[1]
            dCell=dados[2]
            probi=dados[3]
            geracoes=dados[4]
            grid = dados[5]
            
            altura = yCells * dCell #Altura da janela
            largura = xCells * dCell #Largura da janela   
            
            probf=probi/100
                            
            print("Início da grelha")
            
            for lin in range(yCells-1,-1,-1): #print da grelha de baixo para cima, para coincidir com a posição das células na janela #a linha 0 exite a ultima linha é sempre yCells-1
                
                print(grid[lin])
            
            
            print("Fim da grelha")
            
            input("Pressione ENTER para confirmar")

            #Ecra de simulação
            
            turtle.Turtle._screen = None
            turtle.TurtleScreen._RUNNING = True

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

            dados=[]

    elif opcao==2:

        nome_ficheiro=str(input('Qual o nome do ficheiro que pretende abrir?'))

        dados=ficheiros.abrir_ficheiro(nome_ficheiro)

    elif opcao!=0:
        print("Opção inválida.")
        
    if opcao==0:
    
        print('Fim')
