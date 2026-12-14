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
        turtle.right(90)
    turtle.end_fill()

def desenhar_grid(xCells,yCells,dCell):
        
        altura = yCells * dCell #Altura da janela
        largura = xCells * dCell #Largura da janela           
            
        turtle.pencolor('black')
        turtle.pensize(2)
                    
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

