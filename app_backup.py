import pygame
import sys
import math
import random

# Inicializar Pygame
pygame.init()

# Configurações da tela
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
FPS = 60

# Cores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("RPG Magia - Caverna do Dragão")
        self.clock = pygame.time.Clock()
        self.running = True
        self.current_screen = "menu"
        self.selected_character = None
        self.player = None
        
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if self.current_screen == "menu":
                    self.handle_menu_input(event.key)
                elif self.current_screen == "game":
                    self.handle_game_input(event.key)
    
    def handle_menu_input(self, key):
        if key == pygame.K_1:
            self.selected_character = "warrior"
            self.start_game()
        elif key == pygame.K_2:
            self.selected_character = "mage"
            self.start_game()
        elif key == pygame.K_3:
            self.selected_character = "archer"
            self.start_game()
        elif key == pygame.K_4:
            self.selected_character = "rogue"
            self.start_game()
    
    def handle_game_input(self, key):
        if key == pygame.K_ESCAPE:
            self.current_screen = "menu"
        elif key == pygame.K_SPACE:
            self.player.cast_spell()
        elif key == pygame.K_r:
            self.player.rest()
    
    def start_game(self):
        self.player = Player(self.selected_character)
        self.current_screen = "game"
    
    def update(self):
        if self.current_screen == "game" and self.player:
            self.player.update()
    
    def draw(self):
        self.screen.fill(BLACK)
        
        if self.current_screen == "menu":
            self.draw_menu()
        elif self.current_screen == "game":
            self.draw_game()
        
        pygame.display.flip()
    
    def draw_menu(self):
        # Título
        font_large = pygame.font.Font(None, 72)
        title = font_large.render("RPG MAGIA", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 100))
        self.screen.blit(title, title_rect)
        
        # Subtítulo
        font_medium = pygame.font.Font(None, 36)
        subtitle = font_medium.render("Caverna do Dragão", True, ORANGE)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH//2, 150))
        self.screen.blit(subtitle, subtitle_rect)
        
        # Instruções
        font_small = pygame.font.Font(None, 24)
        instructions = font_small.render("Escolha seu personagem:", True, WHITE)
        instructions_rect = instructions.get_rect(center=(SCREEN_WIDTH//2, 220))
        self.screen.blit(instructions, instructions_rect)
        
        # Personagens
        y_offset = 280
        characters = [
            ("1 - Guerreiro", "Força e resistência", RED),
            ("2 - Mago", "Magia e sabedoria", BLUE),
            ("3 - Arqueiro", "Precisão e agilidade", GREEN),
            ("4 - Ladino", "Velocidade e furtividade", PURPLE)
        ]
        
        for i, (name, desc, color) in enumerate(characters):
            # Nome do personagem
            char_text = font_medium.render(name, True, color)
            char_rect = char_text.get_rect(center=(SCREEN_WIDTH//2, y_offset + i * 80))
            self.screen.blit(char_text, char_rect)
            
            # Descrição
            desc_text = font_small.render(desc, True, WHITE)
            desc_rect = desc_text.get_rect(center=(SCREEN_WIDTH//2, y_offset + i * 80 + 30))
            self.screen.blit(desc_text, desc_rect)
            
            # Desenhar sprite do personagem (pixel art simples)
            self.draw_character_sprite(SCREEN_WIDTH//2 - 100, y_offset + i * 80 - 10, i, color)
    
    def draw_character_sprite(self, x, y, char_type, color):
        # Desenhar personagem em pixel art
        sprite_size = 32
        
        # Cabeça
        pygame.draw.rect(self.screen, (255, 220, 177), (x, y, sprite_size, sprite_size//2))
        pygame.draw.rect(self.screen, BLACK, (x, y, sprite_size, sprite_size//2), 1)
        
        # Corpo
        pygame.draw.rect(self.screen, color, (x + 8, y + sprite_size//2, sprite_size - 16, sprite_size//2))
        pygame.draw.rect(self.screen, BLACK, (x + 8, y + sprite_size//2, sprite_size - 16, sprite_size//2), 1)
        
        # Olhos
        pygame.draw.rect(self.screen, BLACK, (x + 6, y + 8, 4, 4))
        pygame.draw.rect(self.screen, BLACK, (x + 22, y + 8, 4, 4))
        
        # Arma/equipamento baseado no tipo
        if char_type == 0:  # Guerreiro - espada
            pygame.draw.rect(self.screen, GRAY, (x + sprite_size, y + 8, 8, 16))
        elif char_type == 1:  # Mago - cajado
            pygame.draw.rect(self.screen, BROWN, (x + sprite_size, y + 4, 4, 20))
            pygame.draw.rect(self.screen, YELLOW, (x + sprite_size - 2, y, 8, 8))
        elif char_type == 2:  # Arqueiro - arco
            pygame.draw.rect(self.screen, BROWN, (x + sprite_size, y + 8, 12, 4))
        elif char_type == 3:  # Ladino - adaga
            pygame.draw.rect(self.screen, GRAY, (x + sprite_size, y + 12, 6, 8))
    
    def draw_game(self):
        # Fundo do jogo
        self.draw_background()
        
        # Interface do jogador
        self.draw_player_interface()
        
        # Desenhar jogador
        if self.player:
            self.player.draw(self.screen)
    
    def draw_background(self):
        # Desenhar caverna
        for y in range(0, SCREEN_HEIGHT, 32):
            for x in range(0, SCREEN_WIDTH, 32):
                color = DARK_GRAY if (x + y) % 64 < 32 else GRAY
                pygame.draw.rect(self.screen, color, (x, y, 32, 32))
        
        # Adicionar detalhes da caverna
        for i in range(10):
            x = random.randint(0, SCREEN_WIDTH - 20)
            y = random.randint(0, SCREEN_HEIGHT - 20)
            pygame.draw.circle(self.screen, BLACK, (x, y), 3)
    
    def draw_player_interface(self):
        if not self.player:
            return
        
        # Barra de vida
        bar_width = 200
        bar_height = 20
        bar_x = 20
        bar_y = 20
        
        # Fundo da barra
        pygame.draw.rect(self.screen, DARK_GRAY, (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(self.screen, BLACK, (bar_x, bar_y, bar_width, bar_height), 2)
        
        # Vida atual
        health_width = int((self.player.health / self.player.max_health) * bar_width)
        pygame.draw.rect(self.screen, RED, (bar_x, bar_y, health_width, bar_height))
        
        # Texto da vida
        font = pygame.font.Font(None, 24)
        health_text = font.render(f"Vida: {self.player.health}/{self.player.max_health}", True, WHITE)
        self.screen.blit(health_text, (bar_x, bar_y + 25))
        
        # Barra de mana
        mana_y = bar_y + 50
        pygame.draw.rect(self.screen, DARK_GRAY, (bar_x, mana_y, bar_width, bar_height))
        pygame.draw.rect(self.screen, BLACK, (bar_x, mana_y, bar_width, bar_height), 2)
        
        mana_width = int((self.player.mana / self.player.max_mana) * bar_width)
        pygame.draw.rect(self.screen, BLUE, (bar_x, mana_y, mana_width, bar_height))
        
        # Texto da mana
        mana_text = font.render(f"Mana: {self.player.mana}/{self.player.max_mana}", True, WHITE)
        self.screen.blit(mana_text, (bar_x, mana_y + 25))
        
        # Nível e experiência
        level_text = font.render(f"Nível: {self.player.level}", True, WHITE)
        self.screen.blit(level_text, (bar_x, mana_y + 50))
        
        exp_text = font.render(f"EXP: {self.player.experience}/{self.player.exp_to_next}", True, WHITE)
        self.screen.blit(exp_text, (bar_x, mana_y + 75))
        
        # Instruções
        instructions = [
            "ESPAÇO - Lançar Magia",
            "R - Descansar",
            "ESC - Voltar ao Menu"
        ]
        
        for i, instruction in enumerate(instructions):
            inst_text = font.render(instruction, True, WHITE)
            self.screen.blit(inst_text, (SCREEN_WIDTH - 200, 20 + i * 25))

class Player:
    def __init__(self, character_type):
        self.character_type = character_type
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT // 2
        self.size = 40
        self.level = 1
        self.experience = 0
        self.exp_to_next = 100
        
        # Atributos baseados no tipo de personagem
        if character_type == "warrior":
            self.max_health = 120
            self.max_mana = 60
            self.attack = 15
            self.defense = 12
            self.speed = 8
            self.color = RED
            self.spells = ["Golpe Poderoso", "Fúria", "Proteção"]
        elif character_type == "mage":
            self.max_health = 80
            self.max_mana = 120
            self.attack = 8
            self.defense = 6
            self.speed = 10
            self.color = BLUE
            self.spells = ["Bola de Fogo", "Cura", "Escudo Mágico"]
        elif character_type == "archer":
            self.max_health = 100
            self.max_mana = 80
            self.attack = 12
            self.defense = 8
            self.speed = 15
            self.color = GREEN
            self.spells = ["Flecha Mágica", "Chuva de Flechas", "Precisão"]
        elif character_type == "rogue":
            self.max_health = 90
            self.max_mana = 70
            self.attack = 14
            self.defense = 7
            self.speed = 18
            self.color = PURPLE
            self.spells = ["Ataque Furtivo", "Veneno", "Invisibilidade"]
        
        self.health = self.max_health
        self.mana = self.max_mana
        self.current_spell = 0
        
        # Animações
        self.animation_timer = 0
        self.casting_spell = False
        self.spell_timer = 0
    
    def update(self):
        # Atualizar animações
        self.animation_timer += 1
        
        if self.casting_spell:
            self.spell_timer += 1
            if self.spell_timer > 30:  # 0.5 segundos
                self.casting_spell = False
                self.spell_timer = 0
        
        # Regeneração de mana
        if self.mana < self.max_mana:
            self.mana += 0.1
            if self.mana > self.max_mana:
                self.mana = self.max_mana
    
    def cast_spell(self):
        if self.mana >= 20 and not self.casting_spell:
            self.casting_spell = True
            self.mana -= 20
            self.experience += 10
            
            # Verificar se subiu de nível
            if self.experience >= self.exp_to_next:
                self.level_up()
    
    def rest(self):
        if self.health < self.max_health:
            self.health += 20
            if self.health > self.max_health:
                self.health = self.max_health
    
    def level_up(self):
        self.level += 1
        self.experience -= self.exp_to_next
        self.exp_to_next = int(self.exp_to_next * 1.5)
        
        # Aumentar atributos
        self.max_health += 20
        self.max_mana += 15
        self.attack += 2
        self.defense += 1
        
        # Restaurar vida e mana
        self.health = self.max_health
        self.mana = self.max_mana
    
    def draw(self, screen):
        # Desenhar jogador
        center_x = self.x
        center_y = self.y
        
        # Efeito de magia
        if self.casting_spell:
            # Partículas mágicas
            for i in range(10):
                angle = (self.spell_timer * 10 + i * 36) % 360
                radius = 30 + math.sin(self.spell_timer * 0.3) * 10
                particle_x = center_x + math.cos(math.radians(angle)) * radius
                particle_y = center_y + math.sin(math.radians(angle)) * radius
                pygame.draw.circle(screen, YELLOW, (int(particle_x), int(particle_y)), 3)
        
        # Corpo do personagem
        pygame.draw.rect(screen, self.color, 
                        (center_x - self.size//2, center_y - self.size//2, 
                         self.size, self.size))
        pygame.draw.rect(screen, BLACK, 
                        (center_x - self.size//2, center_y - self.size//2, 
                         self.size, self.size), 2)
        
        # Cabeça
        head_size = self.size // 3
        pygame.draw.rect(screen, (255, 220, 177), 
                        (center_x - head_size//2, center_y - self.size//2 - head_size//2, 
                         head_size, head_size))
        pygame.draw.rect(screen, BLACK, 
                        (center_x - head_size//2, center_y - self.size//2 - head_size//2, 
                         head_size, head_size), 1)
        
        # Olhos
        eye_size = 3
        pygame.draw.rect(screen, BLACK, 
                        (center_x - head_size//4, center_y - self.size//2 - head_size//4, 
                         eye_size, eye_size))
        pygame.draw.rect(screen, BLACK, 
                        (center_x + head_size//4 - eye_size, center_y - self.size//2 - head_size//4, 
                         eye_size, eye_size))
        
        # Arma baseada no tipo
        if self.character_type == "warrior":
            # Espada
            pygame.draw.rect(screen, GRAY, 
                           (center_x + self.size//2, center_y - 5, 15, 3))
        elif self.character_type == "mage":
            # Cajado
            pygame.draw.rect(screen, BROWN, 
                           (center_x + self.size//2, center_y - 10, 3, 20))
            pygame.draw.circle(screen, YELLOW, 
                             (center_x + self.size//2 + 5, center_y - 15), 5)
        elif self.character_type == "archer":
            # Arco
            pygame.draw.arc(screen, BROWN, 
                          (center_x + self.size//2, center_y - 8, 12, 16), 
                          0, math.pi, 2)
        elif self.character_type == "rogue":
            # Adaga
            pygame.draw.rect(screen, GRAY, 
                           (center_x + self.size//2, center_y - 2, 8, 2))

if __name__ == "__main__":
    game = Game()
    game.run()
