import turtle


def draw_square(dCell,x,y):
    
    turtle.penup()
    turtle.goto(x,y)
    turtle.pendown()
    
    turtle.speed(0)
    turtle.fillcolor('black')
    turtle.begin_fill()
    for i in range(4):
        turtle.forward(dCell)
        turtle.left(90)    ##ESTAVA RIGHT AQUI mudei pa left pq vamos pa cima nao pa baixo
    turtle.end_fill()

    return

def desenhar_gridk(xCells,yCells,dCell):
        
        altura = yCells * dCell #Altura da janela
        largura = xCells * dCell #Largura da janela           
            
        turtle.pencolor('black')
        turtle.pensize(2)
                    
        if xCells==yCells:
        
            for x in range(xCells + 1):
                turtle.up()
                turtle.goto(x*dCell, 0) #posição inicial da linha vertical #Vai para a direita do referencial na posição x*dCell e na posição y=0
                turtle.down()
                turtle.goto(x*dCell, altura) #desenha a linha vertical até a altura da janela #vai para cima na posição x e na posição y=altura da janela

            for y in range(yCells + 1):
                turtle.up()
                turtle.goto(0, y*dCell) #posição inicial da linha horizontal #Vai para cima do referencial na posição y*dCell e na posição x=0
                turtle.down()
                turtle.goto(largura, y*dCell) #desenha a linha horizontal até a largura da janela #vai para a direita na posição y e na posição x=largura da janela

        else:
            
            for x in range(xCells + 1):
                turtle.up()
                turtle.goto(x*dCell, 0)
                turtle.down()
                turtle.goto(x*dCell, altura)

            for y in range(yCells + 1):
                turtle.up()
                turtle.goto(0, y*dCell)
                turtle.down()
                turtle.goto(largura, y*dCell)        
        
        return
