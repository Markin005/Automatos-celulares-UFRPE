# Modelagem da Dinâmica de Multidões no Carnaval via Autômatos Celulares

> Uma simulação computacional baseada em agentes para analisar o fluxo de foliões e a formação de congestionamentos em blocos de rua.

## 📌 Sobre o Projeto

Este projeto utiliza **Autômatos Celulares Bidimensionais** (uma variação da lógica do *Conway's Game of Life*) para modelar o comportamento de multidões em ambientes de alta densidade, especificamente no contexto do **Carnaval Brasileiro**.

O objetivo é simular como regras simples de movimento individual (seguir o trio elétrico, desviar de pessoas, evitar colisões) resultam em fenômenos macroscópicos complexos, como a formação de faixas de fluxo (*lane formation*) e o colapso da mobilidade em altas densidades.

### Principais Funcionalidades
* **Simulação Estocástica:** Movimento de agentes com regras probabilísticas.
* **Mundo Toroidal:** As bordas são conectadas para simular um fluxo contínuo.
* **Visualização em Tempo Real:** Mapa de calor da multidão gerado com `Matplotlib`.
* **Análise de Dados:** Gráfico dinâmico da Eficiência do Fluxo (Velocidade Média) lado a lado com a simulação.

## 📊 Resultados Obtidos

O modelo demonstrou com sucesso a transição de fase entre o fluxo livre e o congestionamento, validando o **Diagrama Fundamental do Tráfego de Pedestres**:

| Densidade Baixa ($\rho=0.4$) | Densidade Alta ($\rho=0.7$) |
| :---: | :---: |
| Fluxo estável (~0.85). Foliões se movem livremente com poucos bloqueios. | Fluxo crítico (~0.65). Formação de *clusters* e ondas de parada (*stop-and-go*). |

## 🛠️ Tecnologias Utilizadas

* **[Python 3](https://www.python.org/)**: Linguagem principal.
* **[NumPy](https://numpy.org/)**: Manipulação eficiente de matrizes e cálculos vetoriais.
* **[Matplotlib](https://matplotlib.org/)**: Visualização de dados e animação da simulação.

## 🚀 Como Executar

### Pré-requisitos
Certifique-se de ter o Python e as bibliotecas necessárias instaladas: pip install numpy matplotlib

⚙️ Configuração

Você pode alterar os parâmetros diretamente no início do arquivo simulacao_multidao_carnaval.py para testar diferentes cenários:
N = 50              # Tamanho da Grade (NxN)
DENSIDADE = 0.35    # 0.1 (Vazio) a 0.9 (Superlotado)
PASSOS = 200        # Duração da simulação
PROB_ERRO = 0.1     # Chance de inércia/tropeço do folião

