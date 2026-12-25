import turtle #para desenhar


def draw_square(dCell,x,y,cor): #desenha um quadrado, x e y sao o canto de baixo a esquerda
    
    turtle.penup() #levanta a caneta para nao riscar
    turtle.goto(x,y) #vai para o canto do quadrado
    turtle.pendown() #baixa a caneta
    
    turtle.speed(0) #velocidade maxima
    turtle.fillcolor(cor) #cor de dentro
    turtle.begin_fill() #comeca a pintar
    for i in range(4): #4 lados
        turtle.forward(dCell) #faz um lado
        turtle.left(90)    ##ESTAVA RIGHT AQUI mudei pa left pq vamos pa cima nao pa baixo
    turtle.end_fill() #acaba de pintar


def desenhar_gridk(xCells,yCells,dCell): #desenha as linhas da grelha

    altura = yCells * dCell #altura da grelha
    largura = xCells * dCell #largura da grelha

    turtle.pencolor('black') #linhas pretas
    turtle.pensize(2) #grossura da linha

    for x in range(xCells + 1): #linhas verticais, eh +1 para fechar a grelha
        turtle.up() #levanta a caneta
        turtle.goto(x*dCell, 0) #vai para baixo
        turtle.down() #baixa a caneta
        turtle.goto(x*dCell, altura) #risca ate la acima

    for y in range(yCells + 1): #linhas horizontais
        turtle.up() #levanta a caneta
        turtle.goto(0, y*dCell) #vai para a esquerda
        turtle.down() #baixa a caneta
        turtle.goto(largura, y*dCell) #risca ate a direita
