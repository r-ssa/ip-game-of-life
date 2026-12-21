#REGRAS

import turtle

import desenhar_grid  # type: ignore
import valores_grid  # type: ignore



# i é a linha (y), j é a posição na linha (x)


def contar_vivas(grid,i,j,num_colunas,num_linhas): #num_colunas=xCells, num_linhas=yCells
    vivas = 0

    # distancia relativa das células vizinhas: -1, 0, 1

    for di in [-1,0,1]:  #distancia nas linhas: -1, 0, 1 
        for dj in [-1,0,1]:  # distancia nas colunas: -1, 0, 1
            if di == 0 and dj == 0: #se for a própria célula, ignora
                continue  # ignora a célula atual

            #células vizinhas

            vizinha_i = i + di
            vizinha_j = j + dj

            if 0<=vizinha_i<num_linhas and 0<=vizinha_j<num_colunas: #se a vizinha_i for menor que 0 ou maior que o número de linhas( abaixo da grelha e acima da mesma, respetivamente) ou a vizinha_j for menor que 0 ou maior que o número de colunas, ignora
                continue  # ignora células fora da grelha
            
            vivas = vivas + grid[vizinha_i][vizinha_j] #soma o valor da célula vizinha (0 ou 1) ao contador de vivas

    return vivas


def proxima_geracao(grid):
    
    # grelha nova, toda a zeros
    nova = []
    
    for i in range(yCells):          #quantas linhas há
        nova.append([0] * xCells)    #cada linha tem xCells zeros

    # do 1 até ao penúltimo: salta a borda #só para células que estão no interior da grelha, não nas bordas
    for i in range(ycells):      
        for j in range(xCells):   

            vivas = contar_vivas(grid,i,j,xCells,yCells)

            if grid[i][j] == 1 and vivas == 2:
                nova[i][j] = 1  # sobrevive
            if vivas == 3:
                nova[i][j] = 1  # sobrevive ou nasce

    return nova


def passo():
    global grid

    # desenha a geração atual
    turtle.clear()
    desenhar_grid.desenhar_gridk(xCells, yCells, dCell)

    # desenha as células vivas
    for i in range(yCells):
        for j in range(xCells):
            if grid[i][j] == 1:
                desenhar_grid.draw_square(dCell, dCell * j, dCell * i) #dcell * j porque j é a posição na linha (x), dcell * i porque i é a linha (y) e tem de se repetir para todas as linhas
    
    # calcula a seguinte e repete daqui a 300 ms
    grid = proxima_geracao(grid)
    turtle.ontimer(passo, 300) #a proxima geração é calculada a cada 300 milissegundos
