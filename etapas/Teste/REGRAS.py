#REGRAS

import turtle

import desenhar_grid  # type: ignore
import valores_grid  # type: ignore

# i é a linha (y), j é a posição na linha (x)

def proxima_geracao(grid):
    # grelha nova, toda a zeros
    nova = []
    for i in range(yCells):          #quantas linhas há
        nova.append([0] * xCells)    #cada linha tem xCells zeros

    # do 1 até ao penúltimo: salta a borda #só para células que estão no interior da grelha, não nas bordas
    for i in range(1, yCells - 1):      
        for j in range(1, xCells - 1):   

            celula1 = grid[i][j+1]
            celula2 = grid[i][j-1]
            celula3 = grid[i+1][j]
            celula4 = grid[i-1][j]
            celula5 = grid[i+1][j+1]
            celula6 = grid[i-1][j-1]
            celula7 = grid[i+1][j-1]
            celula8 = grid[i-1][j+1]

            vivas = celula1 + celula2 + celula3 + celula4 + celula5 + celula6 + celula7 + celula8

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
