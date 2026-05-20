# Exercícios Práticos de TDD

## Descrição do projeto
Exercícios práticos de TDD usando Python e pytest.

## Instalação de dependências
```bash
pip install -r requirements.txt
```

## Executar testes com cobertura (terminal do VSCode)
```bash
pytest --cov=src tests/ --cov-report=term-missing
```

## Visualizar cobertura no VSCode
Recomendacao: instale a extensão "Coverage Gutters". Para gerar o arquivo lido pela extensão, rode:
```bash
pytest --cov=src --cov-report=xml
```

## Evidências de cobertura

Saída do pytest-cov:
```text
======================================================================= tests coverage =======================================================================
______________________________________________________ coverage: platform win32, python 3.14.3-final-0 _______________________________________________________

Name              Stmts   Miss  Cover   Missing
-----------------------------------------------
src\__init__.py       0      0   100%
src\employee.py      21      0   100%
src\person.py        34      0   100%
src\triangle.py      12      0   100%
-----------------------------------------------
TOTAL                67      0   100%
===================================================================== 38 passed in 0.34s =====================================================================
```