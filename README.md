# Gerador e Validador de CPF em Python

Este projeto implementa um algoritmo para **validação** e **geração de CPFs válidos** utilizando a regra oficial dos dígitos verificadores.  
O código foi desenvolvido em Python e contém explicações detalhadas de cada etapa do cálculo.

---

## 📌 Funcionalidades

- **[Validação de CPF](ca://s?q=Como_validar_um_CPF_em_Python)**  
  Verifica se um CPF informado é válido, calculando os dois dígitos verificadores e comparando com o CPF original.

- **[Cálculo passo a passo](ca://s?q=Explicacao_do_calculo_dos_digitos_verificadores)**  
  Demonstra como os dígitos verificadores são obtidos através de multiplicações por pesos regressivos e aplicação da fórmula matemática.

- **[Versão simplificada](ca://s?q=Forma_simplificada_de_calcular_CPF)**  
  Uma forma otimizada de calcular os dígitos verificadores usando `sum()` e `enumerate`.

- **[Gerador de CPFs válidos](ca://s?q=Gerador_de_CPFS_em_Python)**  
  Cria CPFs aleatórios válidos, úteis para testes em sistemas que exigem validação de CPF.

---

## ⚙️ Como funciona o cálculo do CPF

1. Pega os **9 primeiros dígitos** do CPF.  
2. Multiplica cada dígito por um **peso regressivo** (10 a 2) e soma os resultados.  
3. Calcula o **primeiro dígito verificador** com a fórmula:  
   

\[(soma \cdot 10) \% 11\]

  
   Se o resultado for maior que 9, o dígito é 0.  
4. Adiciona o primeiro dígito aos 9 iniciais, formando **10 dígitos**.  
5. Repete o processo para calcular o **segundo dígito verificador**, agora com pesos de 11 a 2.  
6. Compara os dois dígitos calculados com os dois últimos dígitos do CPF original.  

---

## 🚀 Exemplo de uso

### Validação de CPF
```python
cpf_enviado = '63992507068'

digitos = [int(x) for x in cpf_enviado[:9]]

for i in [10, 11]:
    soma = sum(d * (i - idx) for idx, d in enumerate(digitos))
    resto = (soma * 10) % 11
    digitos.append(resto if resto <= 9 else 0)

cpf_gerado = "".join(map(str, digitos))
print("O CPF é válido" if cpf_enviado == cpf_gerado else "O CPF é inválido")


import random

for _ in range(5):
    nove_digitos = ''.join(str(random.randint(0, 9)) for _ in range(9))

    # Primeiro dígito verificador
    soma = sum(int(d) * (10 - idx) for idx, d in enumerate(nove_digitos))
    digito_1 = (soma * 10) % 11
    digito_1 = digito_1 if digito_1 <= 9 else 0

    # Segundo dígito verificador
    dez_digitos = nove_digitos + str(digito_1)
    soma = sum(int(d) * (11 - idx) for idx, d in enumerate(dez_digitos))
    digito_2 = (soma * 10) % 11
    digito_2 = digito_2 if digito_2 <= 9 else 0

    cpf_gerado = f"{nove_digitos}{digito_1}{digito_2}"
    print(cpf_gerado)
