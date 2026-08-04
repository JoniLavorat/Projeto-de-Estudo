# # Convertemos o input para int (número inteiro)
# numero_usuario = int(input("Digite um número: "))

# # Função corrigida para somar (usando o operador +)
# def soma(a, b, c, d, e):
#     return a + b + c + d + e

# print("Resultado da soma:", soma(1, 2, 3, 4, 5))

# # Função que verifica se o número é par ou ímpar
# def verificar_par(numero):
#     if numero % 2 == 0:
#         print(f"O número {numero} é par.")
#     else:
#         print(f"O número {numero} é ímpar.")

# # Chamada usando o número que o usuário digitou
# verificar_par(numero_usuario)
#------------Exercicio corrigido-------------------

def multiplicar(numero):
    multiplo_de_dois = numero % 2 == 0

    if multiplo_de_dois:
        return f'{numero} é par'
    else:
        return f'{numero} é ímpar'


multiplicacao = multiplicar([1, 2, 3, 4, 5])
print("Resultado da multiplicação:", multiplicacao)

def par_impar(numero):
   return numero % 2 == 0

print(par_impar(4))  # True
print(par_impar(5))  # False
print(par_impar(10)) # True
print(par_impar(11)) # False

   