#Principal novo

#BIBLIOTECAS

import time #para fazer a pausa entre geracoes
import turtle #para a janela e os desenhos

import desenhar_grid #o nosso ficheiro que desenha
import ficheiros  # type: ignore #o nosso que guarda e abre
import REGRAS #as regras do jogo
import valores_grid #cria a grelha

#Valores essenciais

opcao = -1 #-1 so para entrar no while
dados=[] #vazio = nenhuma simulacao carregada

#MENU

while opcao != 0: #repete o menu ate escolher 0
    print("1 - Abrir janela de simulacao") #opcao 1
    print('2 - Carregar a simulacao de um ficheiro') #opcao 2
    print("0 - Sair") #opcao 0
    texto=input("Escolha uma opcao: ") #le como texto para nao dar erro com letras

    if texto.isdigit(): #se for so numeros
        opcao=int(texto) #passa para numero
    else: #se escreveu outra coisa
        opcao=-1 #-1 da opcao invalida la em baixo

    if opcao == 1: #abrir a simulacao

        if len(dados)==0: #se nao ha nada carregado faz uma nova

            print('Nenhuma simulacao carregada') #avisa q nao ha nada
        
            xCells=0 #0 para entrar no while
            while xCells<1 or xCells>100: #repete ate ser entre 1 e 100
                texto=input("Indique a largura da grelha (n de celulas, 1 a 100): ") #pede a largura
                if texto.isdigit(): #so aceita numeros
                    xCells=int(texto) #passa para numero

            yCells=0 #igual mas para a altura
            while yCells<1 or yCells>100: #repete ate ser entre 1 e 100
                texto=input("Indique a altura da grelha (n de celulas, 1 a 100): ") #pede a altura
                if texto.isdigit(): #so aceita numeros
                    yCells=int(texto) #passa para numero

            dCell=0 #igual para o tamanho da celula
            while dCell<1 or xCells*dCell>970 or yCells*dCell>670: #para caber no ecra
                texto=input("Indique o tamanho da celula (em pixeis): ") #pede o tamanho
                if texto.isdigit(): #so aceita numeros
                    dCell=int(texto) #passa para numero

            if xCells > 0 and yCells > 0 and dCell > 0: #tem de ser tudo maior q 0
                
                geracoes=0 #0 para entrar no while
                while geracoes<1 or geracoes>1000: #repete ate ser entre 1 e 1000
                    texto=input("Indique o numero de geracoes a simular (1 a 1000): ") #o utilizador escolhe o numero de geracoes a simular
                    if texto.isdigit(): #so aceita numeros
                        geracoes=int(texto) #passa para numero

                altura = yCells * dCell #altura da janela
                largura = xCells * dCell #largura da janela

                #valores da grid
                
                probi=-1 #-1 pq 0 ja eh valido
                while probi<0 or probi>100: #repete ate ser entre 0 e 100
                    texto=input('Qual a probabilidade de uma celula ser viva (em percentagem)? ') #pede a percentagem
                    if texto.replace('.','',1).isdigit(): #o replace eh para aceitar decimais
                        probi=float(texto) #float pq pode ser decimal
                probf=probi/100 #passa de percentagem para 0 a 1

                grid = valores_grid.valor_grid(xCells,yCells,probf) #cria a grelha aleatoria

                dados=[xCells,yCells,dCell,probi,geracoes,grid] #dados que sao guardados se o utilizador quiser
                                
                print("Inicio da grelha") #so para se ver no terminal
                
                for lin in range(yCells-1,-1,-1): #print da grelha de baixo para cima, para coincidir com a posicao das celulas na janela #a linha 0 exite a ultima linha eh sempre yCells-1 
                    print(grid[lin]) #mostra a linha
                
                print("Fim da grelha") #acabou a grelha


                
                input("Pressione ENTER para confirmar") #espera pelo enter

                #ecra de simulacao
                
                turtle.Turtle._screen = None            #esquece a janela antiga
                turtle.TurtleScreen._RUNNING = True     #diz ao turtle que pode voltar a desenhar


                screen=turtle.Screen() #abre a janela
                turtle.setup(largura+30,altura+30) #tamanho da janela, +30 para a grelha nao ficar colada
                turtle.setworldcoordinates(0, 0, largura, altura) #origem no canto inferior esquerdo
                turtle.title("Conway's Game of Life") #nome da janela
                turtle.hideturtle() #esconde a seta
                turtle.speed(0) #velocidade maxima
                turtle.tracer(0,0) #so mostra o desenho quando fazemos screen.update()

                #desenhar a grelha
                
                antiga=grid #guarda a grelha anterior, no inicio eh igual

                for n in range(geracoes): #uma volta por geracao
                    turtle.clear() #apaga o desenho anterior
                    desenhar_grid.desenhar_gridk(xCells,yCells,dCell) #desenha as linhas

                    for i in range(yCells): #anda pelas linhas
                        for j in range(xCells): #anda pelas colunas
                            x=j*dCell #posicao x em pixeis
                            y=i*dCell #posicao y em pixeis
                            if grid[i][j]==1: #se ta viva
                                desenhar_grid.draw_square(dCell,x,y,'black') #pinta de preto
                            elif antiga[i][j]==1: #se morreu agora
                                desenhar_grid.draw_square(dCell,x,y,'gray85') #pinta de cinzento
                            
                    screen.update() #mostra o desenho
                    antiga=grid #a atual passa a ser a antiga
                    grid=REGRAS.proxima_geracao(grid,xCells,yCells) #calcula a proxima
                    time.sleep(0.2) #pausa para se conseguir ver

                turtle.done() #fica aberta ate fecharmos a janela

                #gravar simulacao

                op=-2 #valor qualquer para entrar no while

                while op!='sim' and op!='nao': #repete ate dizer sim ou nao
                    op=input('Deseja gravar esta simulacao? (sim ou nao) ').lower() #lower para aceitar SIM e Sim

                    if op=='sim': #se quer gravar
                        nome_ficheiro=str(input('Qual o nome que deseja dar ao ficheiro?')) #pede o nome
                        ficheiros.criar_ficheiro(dados,nome_ficheiro) #grava

                    elif op=='nao': #se nao quer
                        opcao=-1 #volta ao menu
                dados=[] #limpa para a proxima ser nova

            else: #se algum valor for 0
                print('Valores invalidos') #avisa

        else: #se ja ha uma simulacao carregada

            print('Simulacao encontrada!') #avisa q encontrou

            xCells=dados[0] #vai buscar os dados pela ordem q foram guardados
            yCells=dados[1] #altura
            dCell=dados[2] #tamanho da celula
            probi=dados[3] #probabilidade
            geracoes=dados[4] #n de geracoes
            grid = dados[5] #a grelha inicial
            
            altura = yCells * dCell #altura da janela
            largura = xCells * dCell #largura da janela   
            
            probf=probi/100 #passa de percentagem para 0 a 1
                            
            print("Inicio da grelha") #so para se ver no terminal
            
            for lin in range(yCells-1,-1,-1): #print da grelha de baixo para cima, para coincidir com a posicao das cellulas na janela #a linha 0 exite a ultima linha eh sempre yCells-1
                
                print(grid[lin]) #mostra a linha
            
            
            print("Fim da grelha") #acabou a grelha
            
            input("Pressione ENTER para confirmar") #espera pelo enter

            #ecra de simulacao
            
            turtle.Turtle._screen = None #esquece a janela antiga
            turtle.TurtleScreen._RUNNING = True #deixa o turtle desenhar outra vez

            screen=turtle.Screen() #abre a janela
            turtle.setup(largura+30,altura+30) #tamanho da janela, +30 para a grelha nao ficar colada
            turtle.setworldcoordinates(0, 0, largura, altura) #origem no canto inferior esquerdo
            turtle.title("Conway's Game of Life") #nome da janela
            turtle.hideturtle() #esconde a seta
            turtle.speed(0) #velocidade maxima
            turtle.tracer(0,0) #so mostra o desenho quando fazemos screen.update()

            #desenhar a grelha
            
            for n in range(geracoes): #uma volta por geracao
                turtle.clear() #apaga o desenho anterior
                desenhar_grid.desenhar_gridk(xCells,yCells,dCell) #desenha as linhas

                for i in range(yCells): #anda pelas linhas
                    for j in range(xCells): #anda pelas colunas
                        if grid[i][j]==1: #se ta viva
                            x=j*dCell #posicao x em pixeis
                            y=i*dCell #posicao y em pixeis
                            desenhar_grid.draw_square(dCell,x,y,'black') #pinta de preto

                screen.update() #mostra o desenho
                grid=REGRAS.proxima_geracao(grid,xCells,yCells) #calcula a proxima
                time.sleep(0.2) #pausa para se conseguir ver


            turtle.mainloop() #fica aberta ate fecharmos a janela

            dados=[] #limpa para a proxima ser nova

    elif opcao==2: #carregar de um ficheiro

        nome_ficheiro=str(input('Qual o nome do ficheiro que pretende abrir?')) #pede o nome

        dados=ficheiros.abrir_ficheiro(nome_ficheiro) #le o ficheiro, se nao existir fica vazio

    elif opcao!=0: #qualquer outra coisa
        print("Opcao invalida.") #avisa
        
    if opcao==0: #se escolheu sair
    
        print('Fim') #acabou
