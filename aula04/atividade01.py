compra = int(input('Indira o valor da compra'))
if compra > 250:
    desconto = compra * 0.16
    valor_novo = compra - desconto 
    print(f'O total a pagar {valor_novo}')

else :
    print(f'Sem desconto. Valor a pagar {compra}')



 