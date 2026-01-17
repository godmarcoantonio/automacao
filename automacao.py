#bibliotecas = pacotes de código
#pyautogui biblioteca comando para instalar no pronpt
#pip install pyautogui

import pyautogui    #automatiza bem app e navegador, outro seria o selenia que roda em segundo plano
#depois dar uma olhada no pyautogui hashtag aula sobre
import time

#pyautogui.click -> clica
#pyautogui.write -> escreve um texto
#pyautogui.press -> apertar uma tecla
#pyautogui.hotkey -> aperta um atalho(hotkey)

#tutorial completo dele na internet primeiro link

#passo a passo do seu programa ou algoritmo
#passo 1 entrar no sistema da empresa

pyautogui.PAUSE = 0.5   #0.5 seg a cada comando

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
#fazer uma pausa maior devido a internet
#em automacoes para parecerem humanos colocar tempos de espera razoaveis
time.sleep(3)

#passo 2 fazer login
pyautogui.click(x=783, y=567)
pyautogui.write("pythonimpressionador@gmail.com")

pyautogui.press("tab")
pyautogui.write("12345")

pyautogui.press("tab")  #passar para o proximo campo
pyautogui.press("enter")

time.sleep(3)


#pyautogui consegue passar bem por antibots colocando o tempo
#no caso de capctha ou qrcode esperar um tempo de uns 30seg a 1 min para a pessoa fazer
#quando usando mais de um monitor, automatizar em 1 so monitor
#pixels alteram de um monitor 1080 para um 4k ou 8k por exemplo
#reply app de python para celular
#pandas biblioteca para trabalhar com base de dados
#openpyxl para trabalhar com formatos de tabelas excel
#pip install pandas openpyxl



#pyautogui.hotkey("command","space") isso no mac exemplo


#passo 3 abrir a base de dados

import pandas


tabela = pandas.read_csv("produtos.csv") #ler o csv importando para o python, csv é so 1 aba
#tabela = pandas.read_excel(sheet_name="custos") #exemplo se fosse planilha do excel especifica
print(tabela)

#python conta a partir do 0 e não conta cabeçalho
for linha in tabela.index:
    #passo 4 cadastrar 1 produto

    pyautogui.click(x=615, y=386)   #clicar no campo do codigo
    codigo = str(tabela.loc[linha, "codigo"])    #para localizar uma informação na tabela, entre colchetes   
    pyautogui.write(codigo)
    pyautogui.press("tab")
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)   #marca
    pyautogui.press("tab")
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)  #tipo
    pyautogui.press("tab")
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)  #categoria
    pyautogui.press("tab")
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)  #preco
    pyautogui.press("tab")
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)    #custo
    pyautogui.press("tab")
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)    #obs
    pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.scroll(5000) #scroll pra cima positivo pra cima e negativo para baixo
    #pyautogui.press("home") opção para subir a tela para o inicio



#passo 5 repetir o passo 4 ate acabar a lista

#str(3) para converter um numero para texto
#NaN = not a number ou vazio
#pyautogui nao faz automacao em segundo plano
#para parar a automacao basta colocar o mouse no 0,0 canto superior esquerdo