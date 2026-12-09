"""Geração e validação de CPFs sintéticos para testes e estudo.

Os números gerados têm dígitos verificadores matematicamente consistentes,
mas não representam identidades reais verificadas. Use apenas em testes.
"""

import random
import re


def somente_digitos(cpf: str) -> str:
    """Remove pontuação e espaços, mantendo apenas os dígitos."""
    return re.sub(r"\D", "", cpf)


def calcular_digito(base: str, peso_inicial: int) -> int:
    """Calcula um dígito verificador usando pesos regressivos."""
    soma = sum(
        int(digito) * peso
        for digito, peso in zip(base, range(peso_inicial, 1, -1))
    )
    resto = (soma * 10) % 11
    return resto if resto <= 9 else 0


def validar_cpf(cpf: str) -> bool:
    """Verifica o formato e os dois dígitos verificadores de um CPF."""
    digitos = somente_digitos(cpf)

    if len(digitos) != 11 or digitos == digitos[0] * 11:
        return False

    nove_digitos = digitos[:9]
    primeiro = calcular_digito(nove_digitos, 10)
    dez_digitos = nove_digitos + str(primeiro)
    segundo = calcular_digito(dez_digitos, 11)

    return digitos == f"{nove_digitos}{primeiro}{segundo}"


def gerar_cpf(formatado: bool = False) -> str:
    """Gera um CPF sintético com dígitos verificadores consistentes."""
    nove_digitos = "".join(str(random.randint(0, 9)) for _ in range(9))
    primeiro = calcular_digito(nove_digitos, 10)
    dez_digitos = nove_digitos + str(primeiro)
    segundo = calcular_digito(dez_digitos, 11)
    cpf = f"{dez_digitos}{segundo}"

    if formatado:
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
    return cpf


def main() -> None:
    """Demonstra a geração de cinco CPFs sintéticos."""
    print("CPFs sintéticos para testes:")
    for _ in range(5):
        cpf = gerar_cpf(formatado=True)
        estado = "OK" if validar_cpf(cpf) else "ERRO"
        print(f"{cpf} — dígitos verificadores: {estado}")


if __name__ == "__main__":
    main()
