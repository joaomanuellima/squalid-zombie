import pygame
import random

# Inicialização do Pygame
pygame.init()

# Configurações da tela
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 400
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Dino Game Clone")

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Constantes do jogo
GRAVITY = 1
GROUND_Y = 350
JUMP_VELOCITY = -15
GAME_SPEED = 10
SCORE = 0

# Fonte
font = pygame.font.Font(None, 36)

# Classe do Dinossauro
class Dinosaur:
    def __init__(self):
        # O dinossauro será um simples retângulo preto para manter o estilo minimalista
        self.rect = pygame.Rect(50, GROUND_Y - 40, 20, 40)
        self.y_velocity = 0
        self.is_jumping = False

    def update(self):
        if self.is_jumping:
            self.y_velocity += GRAVITY
            self.rect.y += self.y_velocity
            
            # Checar se tocou o chão
            if self.rect.y >= GROUND_Y - 40:
                self.rect.y = GROUND_Y - 40
                self.is_jumping = False
                self.y_velocity = 0

    def jump(self):
        if not self.is_jumping:
            self.is_jumping = True
            self.y_velocity = JUMP_VELOCITY

    def draw(self, screen):
        pygame.draw.rect(screen, BLACK, self.rect)

# Classe do Cacto (Obstáculo)
class Cactus:
    def __init__(self):
        self.rect = pygame.Rect(SCREEN_WIDTH, GROUND_Y - 30, 10, 30)
        self.is_active = True

    def update(self):
        self.rect.x -= GAME_SPEED
        if self.rect.right < 0:
            self.is_active = False

    def draw(self, screen):
        pygame.draw.rect(screen, BLACK, self.rect)

# Função para gerar obstáculos
def generate_obstacle():
    # Por enquanto, apenas cactos
    return Cactus()

# Função principal do jogo
def game_loop():
    global GAME_SPEED, SCORE
    
    dino = Dinosaur()
    obstacles = []
    
    running = True
    clock = pygame.time.Clock()
    
    # Variável para controlar a geração de obstáculos
    obstacle_timer = 0
    obstacle_interval = 100 # Reduzir para aumentar a frequência

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    dino.jump()

        # Lógica do jogo
        dino.update()
        
        # Geração de obstáculos
        obstacle_timer += 1
        if obstacle_timer >= obstacle_interval:
            obstacles.append(generate_obstacle())
            obstacle_timer = 0
            # Aumentar a velocidade do jogo e a frequência de obstáculos com o tempo/pontuação
            GAME_SPEED = min(20, GAME_SPEED + 0.05)
            obstacle_interval = max(50, obstacle_interval - 0.5)

        # Atualização e remoção de obstáculos inativos
        obstacles = [obs for obs in obstacles if obs.is_active]
        for obstacle in obstacles:
            obstacle.update()
            
            # Checagem de colisão
            if dino.rect.colliderect(obstacle.rect):
                running = False # Fim de jogo

        # Aumentar a pontuação
        SCORE += 1
        
        # Desenho
        SCREEN.fill(WHITE)
        
        # Desenhar o chão
        pygame.draw.line(SCREEN, BLACK, (0, GROUND_Y), (SCREEN_WIDTH, GROUND_Y), 2)
        
        dino.draw(SCREEN)
        for obstacle in obstacles:
            obstacle.draw(SCREEN)
            
        # Desenhar a pontuação
        score_text = font.render(f"Score: {SCORE // 10}", True, BLACK)
        SCREEN.blit(score_text, (SCREEN_WIDTH - score_text.get_width() - 10, 10))

        # Atualizar a tela
        pygame.display.flip()
        
        # Limitar o FPS
        clock.tick(60)

    # Tela de Game Over
    game_over_text = font.render("GAME OVER", True, BLACK)
    score_final_text = font.render(f"Final Score: {SCORE // 10}", True, BLACK)
    
    SCREEN.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
    SCREEN.blit(score_final_text, (SCREEN_WIDTH // 2 - score_final_text.get_width() // 2, SCREEN_HEIGHT // 2))
    pygame.display.flip()
    
    # Esperar um pouco antes de fechar
    pygame.time.wait(3000)
    
    pygame.quit()

if __name__ == "__main__":
    game_loop()
