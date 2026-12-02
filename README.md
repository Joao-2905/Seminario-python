
# Seminário — Linguagem de Programação Python

Repositório com os códigos utilizados no seminário sobre **Python**, desenvolvido para a disciplina **Linguagens de Programação**, do curso de **Engenharia de Computação da PUC Minas**, sob orientação do professor **Marco Rodrigo Costa**.

O objetivo é apresentar, por meio de exemplos práticos, alguns recursos da linguagem e facilitar a compreensão dos conceitos discutidos em sala.

## Conteúdo do repositório

| Arquivo | Conteúdo |
|---|---|
| `tipos_primitivos.py` | Exemplos dos tipos `int`, `float`, `bool` e `str`. |
| `tipos_estruturados.py` | Uso de listas, dicionários, tuplas e conjuntos, incluindo união e interseção. |
| `comandos_repeticao.py` | Comparação entre o laço `for` tradicional e *list comprehension*. |
| `comandos_condicionais.py` | Estruturas `if`, `elif` e `else` para verificar condições. |
| `tipagem_dinamica.py` | Demonstra como uma variável pode referenciar valores de tipos diferentes. |
| `tratamento_excecao.py` | Tratamento de erros com `try`, `except`, `else`, `finally` e `raise`. |
| `metodos_especiais.py` | Exemplo de classe com os métodos `__init__`, `__str__` e `__add__`. |
| `metodos_magicos.py` | Outro exemplo dos métodos especiais, utilizando contas com titulares e saldos. |
| `sincrono.py` | Simulação de tarefas executadas uma após a outra com `time.sleep()`. |
| `assincrono.py` | Simulação das mesmas tarefas de modo concorrente com `asyncio`. |
| `cadastro.py` | Cadastro de estudante, leitura de três notas, cálculo da média e situação final. |

## Como executar os exemplos

É necessário ter o **Python 3** instalado no computador.

### 1. Clonar o repositório

Abra o terminal do VS Code e execute:

```bash
git clone https://github.com/Joao-2905/Seminario-python.git
```

### 2. Acessar a pasta do projeto

```bash
cd Seminario-python
```

### 3. Executar os códigos

Para executar um dos exemplos, utilize:

```bash
python tipos_primitivos.py
```

Para executar outro arquivo, basta substituir o nome:

```bash
python comandos_repeticao.py
```

No Windows, também pode ser utilizado o comando `py`, caso o comando `python` não esteja disponível.

Os arquivos são exemplos independentes e podem ser executados separadamente.

Alguns programas solicitam informações digitadas pelo usuário no terminal.

**Não é necessário instalar bibliotecas externas** para executar os exemplos atuais.

## Exemplo: programação síncrona e assíncrona

Os arquivos `sincrono.py` e `assincrono.py` demonstram duas formas de organizar tarefas.

### Programação síncrona

Na execução síncrona, as tarefas são realizadas em sequência. Uma tarefa precisa terminar antes que a próxima seja iniciada.

```bash
python sincrono.py
```

### Programação assíncrona

Na execução assíncrona, as tarefas podem avançar concorrentemente durante períodos de espera.

O exemplo utiliza `asyncio`, `async` e `await` para demonstrar esse funcionamento.

```bash
python assincrono.py
```

**Observação:** os downloads apresentados nesses exemplos são simulados por pausas de execução. Nenhum arquivo é realmente baixado.

Essa comparação permite observar a diferença entre os tempos de execução das duas abordagens.

## Integrantes

- Fábio Walder Vitorino
- João Paulo Gomes dos Santos

**Instituição:** Pontifícia Universidade Católica de Minas Gerais (PUC Minas)  
**Curso:** Engenharia de Computação  
**Disciplina:** Linguagens de Programação

**Professor:** Marco Rodrigo Costa
---

Material desenvolvido para fins acadêmicos, como apoio à apresentação e ao estudo dos exemplos de Python.
