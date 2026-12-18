# 06 - Procedimentos

Sub-rotinas e rotinas em Python que realizam ações sem retornar um valor explícito (`void`).

## 📌 Conteúdos Teóricos
- **O que é um Procedimento:** Bloco de código com nome definido que agrupa instruções para serem reaproveitadas sempre que chamadas, sem a necessidade de retornar um valor com `return`.
- **Definição em Python:**
  ```python
  def saudacao(nome):
      print(f"Olá, {nome}! Bem-vindo ao sistema.")
  
  # Chamada do procedimento:
  saudacao("Paulo")
  ```
- **Passagem de Parâmetros:** Passagem de dados para o procedimento através de parâmetros/argumentos.
- **Diferença entre Procedimento e Função:** Enquanto o procedimento apenas executa um conjunto de instruções (geralmente gerando efeitos colaterais, como impressões na tela ou modificações de estado), uma função calcula e retorna um valor via `return`.

## 📁 Scripts Nesta Categoria
| Arquivo | Descrição |
| :--- | :--- |
| [`01_maior_peso.py`](./01_maior_peso.py) | Detector do mais pesado entre 5 pessoas, com procedimentos para limpar e desenhar a tela. |
