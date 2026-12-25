#REGRAS

# i eh a linha (y), j eh a posicao na linha (x)

def contar_vivas(grid,i,j,num_colunas,num_linhas): #num_colunas=xCells, num_linhas=yCells
    vivas = 0 #comeca a contar do 0

    # distancia relativa das celulas vizinhas: -1, 0, 1

    for di in [-1,0,1]:  #distancia nas linhas: -1, 0, 1 
        for dj in [-1,0,1]:  # distancia nas colunas: -1, 0, 1
            if di == 0 and dj == 0: #se for a propria celula, ignora
                continue  # ignora a celula atual

            #celulas vizinhas

            vizinha_i = i + di #linha da vizinha
            vizinha_j = j + dj #coluna da vizinha

            if 0<=vizinha_i<num_linhas and 0<=vizinha_j<num_colunas: #se a vizinha_i for menor que 0 ou maior que o numero de linhas( abaixo da grelha e acima da mesma, respetivamente) ou a vizinha_j for menor que 0 ou maior que o numero de colunas, ignora
            
                vivas = vivas + grid[vizinha_i][vizinha_j] #soma o valor da celula vizinha (0 ou 1) ao contador de vivas

    return vivas #devolve quantas vizinhas vivas tem


def proxima_geracao(grid,xCells,yCells): #xCells=numero de colunas, yCells=numero de linhas
    
    # grelha nova, toda a False
    nova = [] #comeca vazia
    
    for i in range(yCells):          #quantas linhas ha
        nova.append([False] * xCells)    #cada linha tem xCells False

    # passa por todas as celulas, as bordas tambem
    for i in range(yCells): #anda pelas linhas
        for j in range(xCells): #anda pelas colunas

            vivas = contar_vivas(grid,i,j,xCells,yCells) #conta as vizinhas vivas desta celula

            if grid[i][j] == 1 and vivas == 2: #se ta viva e tem 2 vizinhas
                nova[i][j] = True  # sobrevive
            if vivas == 3: #com 3 vizinhas fica sempre viva
                nova[i][j] = True  # sobrevive ou nasce

    return nova #devolve a geracao nova
