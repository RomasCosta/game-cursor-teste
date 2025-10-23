"""
Jogo RPG Magia - Caverna do Dragão
Arquivo principal do jogo
"""
import pygame
import sys
from src import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, Colors
from src.player import Player
from src.screens import ScreenManager

class Game:
    """Classe principal do jogo"""
    
    def __init__(self):
        # Inicializar Pygame
        pygame.init()
        
        # Configurar tela
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("RPG Magia - Caverna do Dragão")
        
        # Configurar relógio
        self.clock = pygame.time.Clock()
        
        # Estado do jogo
        self.running = True
        self.current_screen = "menu"
        self.selected_character = None
        self.player = None
        
        # Gerenciador de telas
        self.screen_manager = ScreenManager(self)
    
    def run(self):
        """Loop principal do jogo"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()
    
    def handle_events(self):
        """Processa eventos do jogo"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            else:
                self.screen_manager.handle_events(event)
    
    def update(self):
        """Atualiza a lógica do jogo"""
        self.screen_manager.update()
    
    def draw(self):
        """Desenha o jogo"""
        self.screen.fill(Colors.BLACK)
        self.screen_manager.draw(self.screen)
        pygame.display.flip()
    
    def start_game(self):
        """Inicia o jogo com o personagem selecionado"""
        self.player = Player(self.selected_character)
        self.current_screen = "game"

def main():
    """Função principal"""
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
