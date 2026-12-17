# Lógica de Programação

Meus estudos de algoritmos e lógica de programação, com exercícios em Python organizados por módulo do curso.

## 📂 Estrutura

| Pasta | Conteúdo |
| :--- | :--- |
| [`logica/python/`](./logica/python/) | Exercícios em Python, divididos por módulo (01 a 09). Veja o [índice completo](./logica/python/README.md). |
| [`logica/powershell/`](./logica/powershell/) | Script [`exec-tudo.ps1`](./logica/powershell/exec-tudo.ps1), que executa todos os exercícios de uma vez, e anotações de comandos. |

## 📚 Módulos

- [01 - Introdução a Algoritmos](./logica/python/01%20-%20Introdu%C3%A7%C3%A3o%20a%20Algoritmos/) - Fundamentos conceituais: o que é um algoritmo, sequenciamento e formas de representação.
- [02 - Primeiro Algoritmo](./logica/python/02%20-%20Primeiro%20Algoritmo/) - Primeiro contato com Python: saída de dados e variáveis.
- [03 - Comandos de Entrada e Operadores](./logica/python/03%20-%20Comandos%20de%20Entrada%20e%20Operadores/) - Entrada com `input()`, conversão de tipos, operadores aritméticos, relacionais e lógicos, e a biblioteca `math`.
- [04 - Estruturas Condicionais](./logica/python/04%20-%20Estruturas%20Condicionais/) - Desvios condicionais simples, compostos, aninhados e `match / case`.
- [05 - Estruturas de Repetição](./logica/python/05%20-%20Estruturas%20de%20Repeti%C3%A7%C3%A3o/) - Laços `while` e `for` com `range()`. Os exemplos com `for` ficam na subpasta `for_in/`.
- [06 - Procedimentos](./logica/python/06%20-%20Procedimentos/) - Sub-rotinas com `def` que executam instruções sem devolver valor.
- [07 - Funções](./logica/python/07%20-%20Fun%C3%A7%C3%B5es/) - Rotinas que devolvem um valor com `return`. *Módulo reservado para os próximos exercícios.*
- [08 - Vetores](./logica/python/08%20-%20Vetores/) - Variáveis compostas unidimensionais (listas). *Módulo reservado para os próximos exercícios.*
- [09 - Matrizes](./logica/python/09%20-%20Matrizes/) - Variáveis compostas bidimensionais (listas de listas). *Módulo reservado para os próximos exercícios.*

## ▶️ Como executar

É preciso ter o [Python 3](https://www.python.org/downloads/) instalado (os exercícios com `match / case` pedem Python 3.10 ou mais novo).

```bash
python "logica/python/02 - Primeiro Algoritmo/01_primeiro.py"
```

Alguns scripts usam recursos só do Windows (`msvcrt`, `winsound`), e o [`SIPD.py`](./logica/python/SIPD.py) precisa do OpenCV:

```bash
pip install opencv-python
```
