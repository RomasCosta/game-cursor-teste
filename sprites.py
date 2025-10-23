"""
Sistema de sprites e renderização
"""
import pygame
import random
from .config import Colors

class SpriteRenderer:
    """Classe responsável por renderizar sprites pixel art"""
    
    @staticmethod
    def draw_character_sprite(screen, x, y, char_type, color):
        """Desenha sprite de personagem na seleção"""
        sprite_size = 32
        
        # Cabeça
        pygame.draw.rect(screen, (255, 220, 177), (x, y, sprite_size, sprite_size//2))
        pygame.draw.rect(screen, Colors.BLACK, (x, y, sprite_size, sprite_size//2), 1)
        
        # Corpo
        pygame.draw.rect(screen, color, (x + 8, y + sprite_size//2, sprite_size - 16, sprite_size//2))
        pygame.draw.rect(screen, Colors.BLACK, (x + 8, y + sprite_size//2, sprite_size - 16, sprite_size//2), 1)
        
        # Olhos
        pygame.draw.rect(screen, Colors.BLACK, (x + 6, y + 8, 4, 4))
        pygame.draw.rect(screen, Colors.BLACK, (x + 22, y + 8, 4, 4))
        
        # Arma/equipamento baseado no tipo
        SpriteRenderer._draw_weapon_sprite(screen, x, y, char_type, sprite_size)
    
    @staticmethod
    def _draw_weapon_sprite(screen, x, y, char_type, sprite_size):
        """Desenha arma do sprite baseada no tipo"""
        if char_type == 0:  # Guerreiro - espada
            pygame.draw.rect(screen, Colors.GRAY, (x + sprite_size, y + 8, 8, 16))
        elif char_type == 1:  # Mago - cajado
            pygame.draw.rect(screen, Colors.BROWN, (x + sprite_size, y + 4, 4, 20))
            pygame.draw.rect(screen, Colors.YELLOW, (x + sprite_size - 2, y, 8, 8))
        elif char_type == 2:  # Arqueiro - arco
            pygame.draw.rect(screen, Colors.BROWN, (x + sprite_size, y + 8, 12, 4))
        elif char_type == 3:  # Ladino - adaga
            pygame.draw.rect(screen, Colors.GRAY, (x + sprite_size, y + 12, 6, 8))

class BackgroundRenderer:
    """Classe responsável por renderizar o fundo do jogo"""
    
    @staticmethod
    def draw_cave_background(screen, width, height):
        """Desenha fundo de caverna"""
        # Desenhar caverna
        for y in range(0, height, 32):
            for x in range(0, width, 32):
                color = Colors.DARK_GRAY if (x + y) % 64 < 32 else Colors.GRAY
                pygame.draw.rect(screen, color, (x, y, 32, 32))
        
        # Adicionar detalhes da caverna
        for i in range(10):
            x = random.randint(0, width - 20)
            y = random.randint(0, height - 20)
            pygame.draw.circle(screen, Colors.BLACK, (x, y), 3)

class UIRenderer:
    """Classe responsável por renderizar a interface do usuário"""
    
    @staticmethod
    def draw_health_bar(screen, player, x, y):
        """Desenha barra de vida"""
        bar_width = 200
        bar_height = 20
        
        # Fundo da barra
        pygame.draw.rect(screen, Colors.DARK_GRAY, (x, y, bar_width, bar_height))
        pygame.draw.rect(screen, Colors.BLACK, (x, y, bar_width, bar_height), 2)
        
        # Vida atual
        health_width = int((player.health / player.max_health) * bar_width)
        pygame.draw.rect(screen, Colors.RED, (x, y, health_width, bar_height))
        
        # Texto da vida
        font = pygame.font.Font(None, 24)
        health_text = font.render(f"Vida: {player.health}/{player.max_health}", True, Colors.WHITE)
        screen.blit(health_text, (x, y + 25))
    
    @staticmethod
    def draw_mana_bar(screen, player, x, y):
        """Desenha barra de mana"""
        bar_width = 200
        bar_height = 20
        
        # Fundo da barra
        pygame.draw.rect(screen, Colors.DARK_GRAY, (x, y, bar_width, bar_height))
        pygame.draw.rect(screen, Colors.BLACK, (x, y, bar_width, bar_height), 2)
        
        # Mana atual
        mana_width = int((player.mana / player.max_mana) * bar_width)
        pygame.draw.rect(screen, Colors.BLUE, (x, y, mana_width, bar_height))
        
        # Texto da mana
        font = pygame.font.Font(None, 24)
        mana_text = font.render(f"Mana: {player.mana}/{player.max_mana}", True, Colors.WHITE)
        screen.blit(mana_text, (x, y + 25))
    
    @staticmethod
    def draw_player_info(screen, player, x, y):
        """Desenha informações do jogador"""
        font = pygame.font.Font(None, 24)
        
        # Nível
        level_text = font.render(f"Nível: {player.level}", True, Colors.WHITE)
        screen.blit(level_text, (x, y))
        
        # Experiência
        exp_text = font.render(f"EXP: {player.experience}/{player.exp_to_next}", True, Colors.WHITE)
        screen.blit(exp_text, (x, y + 25))
    
    @staticmethod
    def draw_instructions(screen, x, y):
        """Desenha instruções de controle"""
        font = pygame.font.Font(None, 24)
        instructions = [
            "ESPAÇO - Lançar Magia",
            "R - Descansar",
            "ESC - Voltar ao Menu"
        ]
        
        for i, instruction in enumerate(instructions):
            inst_text = font.render(instruction, True, Colors.WHITE)
            screen.blit(inst_text, (x, y + i * 25))
