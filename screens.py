"""
Sistema de gerenciamento de telas do jogo
"""
import pygame
from .config import Colors, CHARACTER_CONFIGS
from .sprites import SpriteRenderer, BackgroundRenderer, UIRenderer

class Screen:
    """Classe base para todas as telas"""
    
    def __init__(self, game):
        self.game = game
    
    def handle_events(self, event):
        """Processa eventos da tela"""
        pass
    
    def update(self):
        """Atualiza a lógica da tela"""
        pass
    
    def draw(self, screen):
        """Desenha a tela"""
        pass

class MenuScreen(Screen):
    """Tela de menu principal"""
    
    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                self.game.selected_character = "warrior"
                self.game.start_game()
            elif event.key == pygame.K_2:
                self.game.selected_character = "mage"
                self.game.start_game()
            elif event.key == pygame.K_3:
                self.game.selected_character = "archer"
                self.game.start_game()
            elif event.key == pygame.K_4:
                self.game.selected_character = "rogue"
                self.game.start_game()
    
    def draw(self, screen):
        # Título
        font_large = pygame.font.Font(None, 72)
        title = font_large.render("RPG MAGIA", True, Colors.YELLOW)
        title_rect = title.get_rect(center=(512, 100))  # SCREEN_WIDTH//2, SCREEN_HEIGHT//2
        screen.blit(title, title_rect)
        
        # Subtítulo
        font_medium = pygame.font.Font(None, 36)
        subtitle = font_medium.render("Caverna do Dragão", True, Colors.ORANGE)
        subtitle_rect = subtitle.get_rect(center=(512, 150))
        screen.blit(subtitle, subtitle_rect)
        
        # Instruções
        font_small = pygame.font.Font(None, 24)
        instructions = font_small.render("Escolha seu personagem:", True, Colors.WHITE)
        instructions_rect = instructions.get_rect(center=(512, 220))
        screen.blit(instructions, instructions_rect)
        
        # Personagens
        self._draw_characters(screen, font_medium, font_small)
    
    def _draw_characters(self, screen, font_medium, font_small):
        """Desenha lista de personagens"""
        y_offset = 280
        character_types = ["warrior", "mage", "archer", "rogue"]
        
        for i, char_type in enumerate(character_types):
            config = CHARACTER_CONFIGS[char_type]
            
            # Nome do personagem
            char_text = font_medium.render(f"{i+1} - {config['name']}", True, config['color'])
            char_rect = char_text.get_rect(center=(512, y_offset + i * 80))
            screen.blit(char_text, char_rect)
            
            # Descrição
            desc_text = font_small.render(config['description'], True, Colors.WHITE)
            desc_rect = desc_text.get_rect(center=(512, y_offset + i * 80 + 30))
            screen.blit(desc_text, desc_rect)
            
            # Desenhar sprite do personagem
            SpriteRenderer.draw_character_sprite(screen, 412, y_offset + i * 80 - 10, i, config['color'])

class GameScreen(Screen):
    """Tela principal do jogo"""
    
    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.game.current_screen = "menu"
            elif event.key == pygame.K_SPACE:
                self.game.player.cast_spell()
            elif event.key == pygame.K_r:
                self.game.player.rest()
    
    def update(self):
        if self.game.player:
            self.game.player.update()
    
    def draw(self, screen):
        # Fundo
        BackgroundRenderer.draw_cave_background(screen, 1024, 768)
        
        # Interface do jogador
        if self.game.player:
            UIRenderer.draw_health_bar(screen, self.game.player, 20, 20)
            UIRenderer.draw_mana_bar(screen, self.game.player, 20, 70)
            UIRenderer.draw_player_info(screen, self.game.player, 20, 120)
            UIRenderer.draw_instructions(screen, 824, 20)
            
            # Desenhar jogador
            self.game.player.draw(screen)

class ScreenManager:
    """Gerenciador de telas"""
    
    def __init__(self, game):
        self.game = game
        self.screens = {
            "menu": MenuScreen(game),
            "game": GameScreen(game)
        }
    
    def get_current_screen(self):
        """Retorna a tela atual"""
        return self.screens.get(self.game.current_screen)
    
    def handle_events(self, event):
        """Processa eventos da tela atual"""
        current_screen = self.get_current_screen()
        if current_screen:
            current_screen.handle_events(event)
    
    def update(self):
        """Atualiza a tela atual"""
        current_screen = self.get_current_screen()
        if current_screen:
            current_screen.update()
    
    def draw(self, screen):
        """Desenha a tela atual"""
        current_screen = self.get_current_screen()
        if current_screen:
            current_screen.draw(screen)
