#REGRAS
import desenhar_grid # type: ignore
import valores_grid # type: ignore
import turtle

#Para testar
xCells=10
yCells=10
dCell=20

grid=valores_grid.valor_grid(xCells,yCells)
 
desenhar_grid.desenhar_gridk(xCells,yCells,dCell)

for i in range(len(grid)):
    for j in range(len(grid)):
        x=0+(dCell*i)
        y=0+(dCell*j)
        if grid[i][j]==1:
            desenhar_grid.draw_square(dCell,x,y)

celula= grid[i][j]

celula1= grid[i][j+1]
celula2= grid[i][j-1]
celula3= grid[i+1][j]
celula4= grid[i-1][j]
celula5= grid[i+1][j+1]
celula6= grid[i-1][j-1]
celula7= grid[i+1][j-1]
celula8= grid[i-1][j+1]

lista_celulas= [celula1,celula2,celula3,celula4,celula5,celula6,celula7,celula8]


if celula==1:
    for i in range(lista_celulas):
        if len(lista_celulas[i])==1 and len(lista_celulas[i])<2:
            celula=0    

desenhar_grid.desenhar_gridk(xCells,yCells,dCell)




turtle.Screen.update()
turtle.mainloop()