# ---------------------PRIMEIRA PARTE DO CÁLCULO DE CPF---------------------
# cpf_enviado = '639925070'
# nove_digito = cpf_enviado[:9]
# contador_regressivo_1 = 10

# resultado_digito_1 = 0
# for digito_1 in nove_digito:
#     resultado_digito_1 +=int(digito_1) *contador_regressivo_1
#     contador_regressivo_1 -= 1
# digito_1 = (resultado_digito_1 * 10) % 11
# digito_1 = digito_1 if digito_1 <= 9 else 0
# print(digito_1)

# -------------------------------------SEGUNDA PARTE-------------------------------------

# 1. Definição dos dados iniciais
# cpf_enviado = '63992507068'
# nove_digito = cpf_enviado[:9]       # Pega apenas os 9 primeiros dígitos ('639925070')
# contador_regressivo_1 = 10          # O primeiro multiplicador começa em 10

# # 2. Cálculo do Primeiro Dígito Verificador
# resultado_digito_1 = 0
# for digito in nove_digito:
#     # Multiplica o dígito atual pelo peso e soma ao total
#     resultado_digito_1 += int(digito) * contador_regressivo_1
#     contador_regressivo_1 -= 1      # Diminui o peso (9, 8, 7...) para o próximo dígito

# # Aplica a regra matemática do primeiro dígito
# digito_1 = (resultado_digito_1 * 10) % 11
# digito_1 = digito_1 if digito_1 <= 9 else 0  # Se o resto for maior que 9, vira 0

# # 3. Preparação para o Segundo Dígito Verificador
# # Junta os 9 dígitos iniciais com o primeiro dígito que acabamos de descobrir
# dez_digitos = nove_digito + str(digito_1)
# contador_regressivo_2 = 11          # O segundo multiplicador começa em 11

# # 4. Cálculo do Segundo Dígito Verificador
# resultado_digito_2 = 0
# for digito_2 in dez_digitos:
#     # Multiplica cada um dos 10 dígitos pelo peso atual e soma
#     resultado_digito_2 += int(digito_2) * contador_regressivo_2
#     contador_regressivo_2 -= 1      # Diminui o peso (10, 9, 8...) para o próximo dígito

# # Aplica a regra matemática do segundo dígito
# digito_2 = (resultado_digito_2 * 10) % 11
# digito_2 = digito_2 if digito_2 <= 9 else 0  # Se o resto for maior que 9, vira 0

# # 5. Validação Final
# # Monta o CPF final calculado pelo seu algoritmo
# cpf_gerado_pelo_calculo = f'{nove_digito}{digito_1}{digito_2}'

# # Compara se o CPF que você enviou é igual ao que o cálculo gerou
# if cpf_enviado == cpf_gerado_pelo_calculo:
#     print('O CPF é válido')
# else:
#     print('O CPF é inválido')

# ---------------------------FORMA MAIS SIMPLES DE FAZER O CÁLCULO DO CPF---------------------------

# cpf_enviado = '63992507068'

# # 1. Isola os 9 primeiros dígitos como uma lista de inteiros
# digitos = [int(x) for x in cpf_enviado[:9]]

# # 2. Calcula os dois dígitos verificadores em um único loop rápido
# for i in [10, 11]:
#     # Multiplica cada dígito pelo seu peso regressivo e soma tudo
#     soma = sum(d * (i - idx) for idx, d in enumerate(digitos))
    
#     # Aplica a regra do resto da divisão e adiciona o dígito encontrado à lista
#     resto = (soma * 10) % 11
#     digitos.append(resto if resto <= 9 else 0)

# # 3. Monta o CPF final e valida
# cpf_gerado = "".join(map(str, digitos))
# print("O CPF é válido" if cpf_enviado == cpf_gerado else "O CPF é inválido")

# ----------------- COMO É FEITO O CÁLCULO DO CPF -----------------
# 1. Pega os 9 primeiros dígitos do CPF.
# 2. Multiplica cada dígito por um peso regressivo (10, 9, 8, ..., 2) e soma os resultados.
# 3. Calcula o primeiro dígito verificador usando a fórmula: (soma * 10) % 11. Se o resultado for maior que 9, o dígito é 0.   
# 4. Adiciona o primeiro dígito verificador aos 9 dígitos iniciais, formando 10 dígitos.
# 5. Repete o processo para calcular o segundo dígito verificador, agora usando pesos regressivos de 11 a 2.
# 6. Compara os dois dígitos verificadores calculados com os dois últimos dígitos do CPF original para validar se o CPF é válido ou não.
# 10 - 9 - 8 - 7 - 6 - 5 - 4 - 3 - 2
#  6 - 3 - 9 - 9 - 2 - 5 - 0 - 7 - 0
# RESULTADO: 60 + 27 + 72 + 63 + 12 + 25 + 0 + 21 + 0 = 280, 280 * 10 = 2800, 2800 % 11 = 6 (primeiro dígito verificador)
# 11 -10 - 9 - 8 - 7 - 6 - 5 - 4 - 3 - 2
#  6 - 3 - 9 - 9 - 2 - 5 - 0 - 7 - 0 - 6
# RESULTADO: 66 + 30 + 81 + 72 + 14 + 30 + 0 + 28 + 0 + 12 = 333, 333 * 10 = 3330, 3330 % 11 = 8 (segundo dígito verificador)
# cpf_final = '63992507068'

#-----------------------------GERADOR DE CPF'S-----------------------------


import random # Importa a biblioteca random para gerar números aleatórios
import sys # Importa a biblioteca sys para manipular o sistema




for i  in range(5): #Define quantos CPFs serão gerados
    nove_digitos = '' # Define a variável que vai armazenar os 9 primeiros dígitos do CPF
    for i in range(9):
        nove_digitos += str(random.randint(0, 9)) # Gera um número aleatório entre 0 e 9 e adiciona à variável nove_digitos

    contador_regressivo_1 = 10 # Define o contador regressivo que vai multiplicar os dígitos do CPF

    resultado_digito_1 = 0 # Define a variável que vai armazenar o resultado da multiplicação dos dígitos do CPF pelo contador regressivo

    for digito_1 in nove_digitos: # Loop que percorre cada dígito do CPF e multiplica pelo contador regressivo, somando o resultado à variável resultado_digito_1

        resultado_digito_1 += int(digito_1) * contador_regressivo_1 # Multiplica o dígito atual pelo contador regressivo e adiciona à variável resultado_digito_1

        contador_regressivo_1 -= 1  # Diminui o contador regressivo em 1 a cada iteração do loop
    digito_1 = (resultado_digito_1 * 10) % 11 # Calcula o primeiro dígito verificador do CPF usando a fórmula (resultado_digito_1 * 10) % 11
    digito_1 = digito_1 if digito_1 <= 9 else 0 # Se o resultado do cálculo do primeiro dígito verificador for maior que 9, o dígito é 0

    dez_digitos = nove_digitos + str(digito_1) # Adiciona o primeiro dígito verificador ao final dos 9 primeiros dígitos do CPF, formando os 10 primeiros dígitos do CPF
    contador_regressivo_2 = 11 # Define o contador regressivo que vai multiplicar os dígitos do CPF para calcular o segundo dígito verificador
    resultado_digito_2 = 0 # Define a variável que vai armazenar o resultado da multiplicação dos dígitos do CPF pelo contador regressivo para calcular o segundo dígito verificador
    for digito_2 in dez_digitos: # Loop que percorre cada dígito do CPF e multiplica pelo contador regressivo, somando o resultado à variável resultado_digito_2
        resultado_digito_2 += int(digito_2) * contador_regressivo_2 # Multiplica o dígito atual pelo contador regressivo e adiciona à variável resultado_digito_2
        contador_regressivo_2 -= 1 # Diminui o contador regressivo em 1 a cada iteração do loop
    digito_2 = (resultado_digito_2 * 10) % 11 # Calcula o segundo dígito verificador do CPF usando a fórmula (resultado_digito_2 * 10) % 11
    digito_2 = digito_2 if digito_2 <= 9 else 0 # Se o resultado do cálculo do segundo dígito verificador for maior que 9, o dígito é 0
    cpf_gerado_pelo_calculo = f'{nove_digitos}{digito_1}{digito_2}'# Monta o CPF final calculado pelo algoritmo, concatenando os 9 primeiros dígitos com os dois dígitos verificadores
    print(cpf_gerado_pelo_calculo)# Imprime o CPF gerado pelo algoritmo