limites =300

while limites >0:
    

    valor = float(input("qual o valor da compra"))
    limites=limites- valor
    print("valor atualizado: ")
    print (limites)
    
    
qualidade_cliente=input("tipo do cliente")
if qualidade_cliente=="exelente":
    limites=200
if qualidade_cliente=="bom":
   limites=150
   