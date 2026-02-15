import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# --- CONFIGURAÇÕES DO MODELO ---
N = 50              # Tamanho da Grade (50x50 células)
DENSIDADE = 0.4   # 35% da rua ocupada (Tente mudar para 0.7 para ver o engarrafamento)
PASSOS = 200        # Total de frames da simulação
PROB_ERRO = 0.1     # Chance do folião tropeçar/parar (10%)

class ModeloCarnaval:
    def __init__(self, n, densidade):
        self.n = n
        # 0 = Vazio, 1 = Folião
        self.grade = np.random.choice([0, 1], size=(n, n), p=[1-densidade, densidade])
        self.velocidade_media = []

    def obter_vizinhos(self, x, y):
        # Movimento principal: Para a Direita (seguindo o trio)
        frente_x, frente_y = x, (y + 1) % self.n
        
        # Movimentos secundários: Diagonais (desvio de obstáculos)
        diag_sup_x, diag_sup_y = (x - 1) % self.n, (y + 1) % self.n
        diag_inf_x, diag_inf_y = (x + 1) % self.n, (y + 1) % self.n
        
        return (frente_x, frente_y), (diag_sup_x, diag_sup_y), (diag_inf_x, diag_inf_y)

    def passo(self):
        movimentos_realizados = 0
        total_agentes = np.sum(self.grade)
        
        # Lista de coordenadas de todos os foliões
        agentes = np.argwhere(self.grade == 1)
        # Embaralha a ordem de atualização para evitar viés (Random Sequential Update)
        np.random.shuffle(agentes)

        for x, y in agentes:
            # Chance aleatória de não se mover (inércia, cansaço, foto)
            if np.random.random() < PROB_ERRO:
                continue

            (fx, fy), (d1x, d1y), (d2x, d2y) = self.obter_vizinhos(x, y)

            # 1. Tenta ir para FRENTE
            if self.grade[fx, fy] == 0:
                self.grade[x, y] = 0   # Sai da posição atual
                self.grade[fx, fy] = 1 # Vai para a nova
                movimentos_realizados += 1
            
            # 2. Se bloqueado, tenta DIAGONAL CIMA
            elif self.grade[d1x, d1y] == 0:
                self.grade[x, y] = 0
                self.grade[d1x, d1y] = 1
                movimentos_realizados += 1
            
            # 3. Se bloqueado, tenta DIAGONAL BAIXO
            elif self.grade[d2x, d2y] == 0:
                self.grade[x, y] = 0
                self.grade[d2x, d2y] = 1
                movimentos_realizados += 1
            
            # Se tudo bloqueado, fica parado.

        # Calcula a velocidade média do sistema neste passo
        v_media = movimentos_realizados / total_agentes if total_agentes > 0 else 0
        self.velocidade_media.append(v_media)
        return self.grade

# --- INICIALIZAÇÃO E PLOTAGEM ---
modelo = ModeloCarnaval(N, DENSIDADE)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle(f'Simulação de Dinâmica de Multidão - Carnaval (Densidade: {DENSIDADE})', fontsize=14)

# Plot 1: A Multidão (Mapa de Calor)
# Usamos 'Greys' ou 'Purples' para melhor contraste visual
imagem = ax1.imshow(modelo.grade, cmap='Purples', interpolation='nearest', vmin=0, vmax=1)
ax1.set_title("Fluxo do Bloco (-> Direita)")
ax1.axis('off')

# Plot 2: Gráfico de Eficiência
linha, = ax2.plot([], [], color='red', linewidth=2)
ax2.set_xlim(0, PASSOS)
ax2.set_ylim(0, 1.1) # Velocidade vai de 0 a 1 (1 = todos se moveram)
ax2.set_xlabel("Tempo (Iterações)")
ax2.set_ylabel("Velocidade Média da Multidão")
ax2.set_title("Eficiência do Fluxo")
ax2.grid(True, linestyle='--', alpha=0.6)

def atualizar(frame):
    grade_nova = modelo.passo()
    
    # Atualiza matriz visual
    imagem.set_data(grade_nova)
    
    # Atualiza gráfico de linha
    x_data = range(len(modelo.velocidade_media))
    y_data = modelo.velocidade_media
    linha.set_data(x_data, y_data)
    
    return imagem, linha

animacao = animation.FuncAnimation(fig, atualizar, frames=PASSOS, interval=50, blit=False)

plt.tight_layout()
plt.show()