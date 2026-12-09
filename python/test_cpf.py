import unittest

from aula2 import gerar_cpf, validar_cpf


class TestCPF(unittest.TestCase):
    def test_cpf_conhecido_com_pontuacao(self):
        self.assertTrue(validar_cpf("529.982.247-25"))

    def test_rejeita_digitos_verificadores_incorretos(self):
        self.assertFalse(validar_cpf("529.982.247-24"))

    def test_rejeita_sequencia_repetida(self):
        self.assertFalse(validar_cpf("111.111.111-11"))

    def test_rejeita_tamanho_incorreto(self):
        self.assertFalse(validar_cpf("1234567890"))

    def test_cpf_gerado_passa_na_validacao(self):
        for _ in range(25):
            self.assertTrue(validar_cpf(gerar_cpf()))


if __name__ == "__main__":
    unittest.main()
