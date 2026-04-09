# # Estrutura If
# idade = int (input('Insira a idade'))

# if idade >= 18:
#     print('Você é Adulto')
# else :
#     print('Você não é Adulto')
# #---------------------------------------

# pontos = int(input('Informe os pontos :'))
# if pontos >= 100:
#     print('Exelente!')
# elif pontos >= 50:
#     print('Bom Desempenho')
# elif pontos >= 25:
#     print('Satisfatório')
# else :
#     print('Pratique mais...')

# Operadores AND e OR
usuario = input('Nome:')
senha = input('Senha:')

if usuario == "admin" and senha == "1234":
        print('Login realizado com sucesso')

else :
        print('Usuário ou senha incorreto')

 # Exemplo IFS
        
nota = 10
if nota >= 9:
    print('A')
elif nota >= 7:
    print('B')
elif nota >= 5:
    print('C')
elif nota >= 3:
    print('D')
else:
    print('E')



# IFS aninhados 
nota = float(input('Insira a nota:'))
frequencia = float(input('Insira a frequência:'))

if nota >= 7:
     # Aprovado por nota, mas precisa checar a frequência
     if frequencia >= 75:
          print('Aluno aprovado por Nota e Frequência:')
     else:
       print('Reprovado por frequência baixa:')
else:
     print('Reprovado por nota baixa:')
    



