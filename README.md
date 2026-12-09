# Estudos de CPF — Python, HTML, CSS e JavaScript

Repositório de exercícios práticos sobre algoritmos, geração de números de CPF para teste, validação dos dígitos verificadores e estruturação de páginas web.

> **Uso responsável:** os CPFs gerados são dados sintéticos para estudo e testes. Um número com dígitos verificadores corretos não comprova a existência, titularidade ou situação cadastral de uma pessoa. Não use esses dados para se passar por alguém nem em cadastros reais.

## Estrutura por tecnologia

```text
.
├── python/
│   ├── aula2.py
│   └── test_cpf.py
├── html/
│   └── aula2.html
├── css/
│   ├── style.css
│   └── aula2.css
├── javascript/
│   └── app.js
├── .github/
│   └── workflows/
│       └── tests.yml
└── README.md
```

## Conteúdo

| Pasta | Arquivos | Objetivo |
|---|---|---|
| `python/` | `aula2.py`, `test_cpf.py` | Geração, validação e testes automatizados |
| `html/` | `aula2.html` | Estrutura da interface web |
| `css/` | `style.css`, `aula2.css` | Estilos da interface e exercício de CSS |
| `javascript/` | `app.js` | Geração e validação no navegador |
| `.github/workflows/` | `tests.yml` | Execução automática dos testes Python |

## Executar em Python

Requer Python 3.10 ou superior. Não há dependências externas.

A partir da raiz:

```bash
python3 python/aula2.py
```

## Executar os testes

A partir da raiz:

```bash
python3 -m unittest discover -s python -v
```

O GitHub Actions executa os testes automaticamente a cada push ou pull request na branch `main`.

## Abrir a interface web

Abra `html/aula2.html` no navegador. O HTML carrega os estilos de `css/style.css` e o comportamento de `javascript/app.js`. O arquivo `css/aula2.css` é mantido como exercício independente de estilização.

## Algoritmo dos dígitos verificadores

1. Os nove primeiros dígitos formam a base do cálculo.
2. Para o primeiro dígito, cada posição é multiplicada por pesos de 10 a 2.
3. A soma é multiplicada por 10 e dividida por 11; se o resto for maior que 9, usa-se 0.
4. O primeiro dígito é anexado à base.
5. O segundo dígito é calculado com pesos de 11 a 2.
6. Os dois dígitos calculados são comparados aos dois últimos dígitos informados.

## Autor

**Walter Lavorat** — [@JoniLavorat](https://github.com/JoniLavorat)
