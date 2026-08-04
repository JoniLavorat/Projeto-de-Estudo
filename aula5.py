x,y, *resto = 1,2,3,4


# def soma(x, y):
#     return x + y 

def soma(*args):
#    print(args)
   total = 0
   for numero in args:
       
       total += numero
   return total

soma_1_2_3 = soma(1,2,3)
# print(soma_1_2_3)

soma_3_4_5 = soma(3,4,5)
# print(soma_3_4_5)
numeros = 1,2,3,4,5,6,7,8,9
outra_soma = soma(*numeros)
print(outra_soma)

print(sum((numeros)))
# print(*numeros)