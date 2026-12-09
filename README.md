# Estudos de CPF — Python e interface web

Repositório de exercícios práticos sobre algoritmos, geração de números de CPF para teste, validação dos dígitos verificadores e estruturação de páginas HTML/CSS.

> **Uso responsável:** os CPFs gerados são dados sintéticos para estudo e testes. Um número com dígitos verificadores corretos não comprova a existência, titularidade ou situação cadastral de uma pessoa. Não use esses dados para se passar por alguém nem em cadastros reais.

## Conteúdo

| Arquivo | Objetivo |
|---|---|
| `aula2.py` | Gera CPFs sintéticos e valida os dígitos verificadores |
| `test_cpf.py` | Testes automatizados para a lógica Python |
| `aula2.html` | Interface web para gerar e validar CPF no navegador |
| `aula2.css` | Exercício separado de estilização CSS |

## Algoritmo dos dígitos verificadores

1. Os nove primeiros dígitos formam a base do cálculo.
2. Para o primeiro dígito, cada posição é multiplicada por pesos de 10 a 2.
3. A soma é multiplicada por 10 e dividida por 11; se o resto for maior que 9, usa-se 0.
4. O primeiro dígito é anexado à base.
5. O segundo dígito é calculado com pesos de 11 a 2.
6. Os dois dígitos calculados são comparados aos dois últimos dígitos informados.

## Executar em Python

Requer Python 3.10 ou superior. O projeto não usa dependências externas.

```bash
python3 aula2.py
```

## Executar os testes

```bash
python3 -m unittest discover -v
```

Os testes cobrem um CPF de referência, dígitos incorretos, sequências repetidas, tamanho inválido e CPFs produzidos pelo gerador.

## Abrir a interface web

Abra `aula2.html` diretamente no navegador. A página não precisa de servidor nem de bibliotecas externas.

A interface:
- gera números com dígitos verificadores consistentes;
- aceita CPF com ou sem pontuação;
- verifica os dígitos verificadores, não apenas a quantidade de caracteres;
- sinaliza quando o número informado não passa na verificação matemática.

## Estrutura

```text
.
├── aula2.py
├── aula2.html
├── aula2.css
├── test_cpf.py
└── README.md
```

## Conceitos praticados

- laços e funções em Python;
- manipulação de strings e números;
- validação de entradas;
- expressões regulares;
- funções JavaScript e manipulação do DOM;
- testes automatizados com `unittest`.

## Autor

**Walter Lavorat** — [@JoniLavorat](https://github.com/JoniLavorat)
