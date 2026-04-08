valor = int (input( 'Insira valor da compra'))
pagamento = input ( 'Insira forma de pagamento')

if valor  > 250 and pagamento == ' à vista ' :
    desconto = valor * 0.16
    novo_valor = valor - desconto
    print(f'O valor total a pagar {novo_valor}')

else :
    print(f'Sem desconto. Valor a pagar {valor} ')
    



    




