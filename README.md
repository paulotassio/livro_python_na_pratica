# Python na prática — códigos do livro

Programas, exemplos e respostas dos exercícios do livro **Python na prática: do zero às aplicações com banco de dados**, de P. T. L. Melo.

Todos os programas foram executados e conferidos com o Python 3 antes da publicação.

## Como baixar

- **Sem instalar nada:** clique no botão verde **Code** e depois em **Download ZIP**. Descompacte o arquivo no seu computador.
- **Com o Git:** `git clone` seguido do endereço deste repositório.

## Do que você precisa

- **Python 3.10 ou mais recente** (python.org/downloads). Alguns exemplos usam o comando `match`, que não existe em versões mais antigas.
- **Tkinter**, para os capítulos 18 a 20. Ele já vem com o Python no Windows e no macOS. No Linux, instale o pacote `python3-tk`.
- Nenhuma biblioteca extra: todos os códigos usam apenas a biblioteca padrão do Python.

## Como executar

1. Abra o arquivo no IDLE (ou no seu editor) e pressione **F5**.
2. Ou, no terminal, entre na pasta do arquivo e digite `python nome_do_arquivo.py` (no macOS e no Linux, `python3`).

Execute cada programa **de dentro da pasta onde ele está**, porque alguns usam outros arquivos da mesma pasta (módulos ou dados).

## Como os arquivos estão organizados

Cada capítulo tem uma pasta com:

- `exemplos/` — os programas apresentados ao longo do capítulo. O nome indica a seção do livro: `exemplo_04_06_1.py` é o primeiro exemplo da Seção 4.6.
- `exemplos/interativo_*.txt` — sessões no modo interativo do Python (as linhas que começam com `>>>`). Digite-as no terminal do Python, sem o `>>>`.
- `gabarito/` — as respostas dos exercícios práticos: `questao_1.py`, `questao_2.py`… Quando a resposta tem mais de um arquivo, eles ficam numa pasta própria (`questao_3/`).
- `README.md` — a lista dos arquivos do capítulo e onde cada um aparece no livro.

Os programas que usam um nome de arquivo citado no livro (como `banco_produtos.py` ou `sistema_biblioteca.py`) mantêm esse nome.

A primeira linha de cada arquivo traz um comentário que informa:

- os **valores digitados** no exemplo do livro, para você testar e comparar o resultado;
- se o exemplo **gera um erro de propósito**, para mostrar a mensagem de erro;
- se é um **trecho para estudo**, que não funciona sozinho;
- se é preciso **executar outro exemplo antes** (nos capítulos 15 e 16, alguns exemplos usam arquivos e tabelas criados pelos anteriores).

## Capítulos

**Parte I — Fundamentos**

- [1. Linguagens e paradigmas de programação](cap01-linguagens-e-paradigmas-de-programacao/)
- [2. Primeiros passos com Python](cap02-primeiros-passos-com-python/)
- [3. Variáveis, tipos de dados e expressões](cap03-variaveis-tipos-de-dados-e-expressoes/)
- [4. Entrada, saída e estruturas sequenciais](cap04-entrada-saida-e-estruturas-sequenciais/)
- [5. Estruturas de decisão](cap05-estruturas-de-decisao/)
- [6. Estruturas de repetição](cap06-estruturas-de-repeticao/)

**Parte II — Estruturas de dados**

- [7. Listas e tuplas](cap07-listas-e-tuplas/)
- [8. Conjuntos e dicionários](cap08-conjuntos-e-dicionarios/)
- [9. Manipulação de strings](cap09-manipulacao-de-strings/)

**Parte III — Funções, bibliotecas e exceções**

- [10. Funções](cap10-funcoes/)
- [11. Módulos e principais bibliotecas](cap11-modulos-e-principais-bibliotecas/)
- [12. Exceções e eventos](cap12-excecoes-e-eventos/)

**Parte IV — Orientação a objetos**

- [13. Classes e objetos](cap13-classes-e-objetos/)
- [14. Herança e polimorfismo](cap14-heranca-e-polimorfismo/)

**Parte V — Dados persistentes**

- [15. Arquivos](cap15-arquivos/)
- [16. Python com banco de dados](cap16-python-com-banco-de-dados/)

**Parte VI — Desenvolvimento rápido de aplicações (RAD)**

- [17. RAD: desenvolvimento rápido de aplicações](cap17-rad-desenvolvimento-rapido-de-aplicacoes/)
- [18. Interface gráfica com Tkinter](cap18-interface-grafica-com-tkinter/)
- [19. Cadastro completo com interface gráfica e banco de dados](cap19-cadastro-completo-com-interface-grafica-e-banco-de-dados/)
- [20. Projeto final com RAD](cap20-projeto-final-com-rad/)

## Licença

Os códigos podem ser copiados, modificados e usados livremente, inclusive em projetos comerciais, nos termos da licença MIT (arquivo `LICENSE`). O texto do livro não faz parte desta licença.
