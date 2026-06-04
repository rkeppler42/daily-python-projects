# Add New Column to Excel File

> **🇧🇷 Português** | [🇺🇸 English](#-english)

Programa em Python que adiciona uma coluna **Total** a uma planilha Excel, calculada como `Price × Quantity`, e gera um novo arquivo de saída.

Exercício do desafio [Daily Python Projects](https://dailypythonprojects.substack.com/p/project-add-new-column-to-excel-file) (por Ardit Sulce).

## O que o programa faz

1. Carrega o arquivo `input.xlsx` em um DataFrame do pandas.
2. Adiciona a coluna `Total` com o produto de `Price` por `Quantity`.
3. Salva o resultado em `output.xlsx`, mantendo os dados originais.

## Como executar

```bash
pip install pandas openpyxl
python main.py
```

O arquivo `output.xlsx` será gerado na pasta do projeto.

## Estrutura

```
.
├── main.py        # script principal
├── input.xlsx     # planilha de entrada
└── output.xlsx    # planilha gerada (Price, Quantity, Total)
```

## Tecnologias

`Python` · `pandas` · `openpyxl`

---

## 🇺🇸 English

Python program that adds a **Total** column to an Excel spreadsheet, calculated as `Price × Quantity`, and writes the result to a new output file.

Exercise from the [Daily Python Projects](https://dailypythonprojects.substack.com/p/project-add-new-column-to-excel-file) challenge (by Ardit Sulce).

## What it does

1. Loads `input.xlsx` into a pandas DataFrame.
2. Adds a `Total` column as the product of `Price` and `Quantity`.
3. Saves the result to `output.xlsx`, preserving the original data.

## How to run

```bash
pip install pandas openpyxl
python main.py
```

The `output.xlsx` file is generated in the project folder.

## Project structure

```
.
├── main.py        # main script
├── input.xlsx     # source spreadsheet
└── output.xlsx    # generated spreadsheet (Price, Quantity, Total)
```

## Tech stack

`Python` · `pandas` · `openpyxl`
