"""
Classe do jogador e sistema de personagens
"""
import math
import pygame
from .config import CHARACTER_CONFIGS, MAGIC_CONFIG, LEVEL_CONFIG, Colors

class Player:
    def __init__(self, character_type):
        self.character_type = character_type
        self.config = CHARACTER_CONFIGS[character_type]
        
        # Posição
        self.x = 512  # SCREEN_WIDTH // 2
        self.y = 384  # SCREEN_HEIGHT // 2
        self.size = 40
        
        # Atributos
        self.level = 1
        self.experience = 0
        self.exp_to_next = LEVEL_CONFIG["base_exp"]
        
        # Stats baseados na configuração
        self.max_health = self.config["max_health"]
        self.max_mana = self.config["max_mana"]
        self.attack = self.config["attack"]
        self.defense = self.config["defense"]
        self.speed = self.config["speed"]
        self.color = self.config["color"]
        self.spells = self.config["spells"]
        
        # Stats atuais
        self.health = self.max_health
        self.mana = self.max_mana
        self.current_spell = 0
        
        # Animações
        self.animation_timer = 0
        self.casting_spell = False
        self.spell_timer = 0
    
    def update(self):
        """Atualiza o estado do jogador"""
        self.animation_timer += 1
        
        if self.casting_spell:
            self.spell_timer += 1
            if self.spell_timer > MAGIC_CONFIG["spell_duration"]:
                self.casting_spell = False
                self.spell_timer = 0
        
        # Regeneração de mana
        if self.mana < self.max_mana:
            self.mana += MAGIC_CONFIG["mana_regeneration"]
            if self.mana > self.max_mana:
                self.mana = self.max_mana
    
    def cast_spell(self):
        """Lança uma magia"""
        if self.mana >= MAGIC_CONFIG["mana_cost"] and not self.casting_spell:
            self.casting_spell = True
            self.mana -= MAGIC_CONFIG["mana_cost"]
            self.experience += MAGIC_CONFIG["experience_gain"]
            
            # Verificar se subiu de nível
            if self.experience >= self.exp_to_next:
                self.level_up()
    
    def rest(self):
        """Descansa para recuperar vida"""
        if self.health < self.max_health:
            self.health += 20
            if self.health > self.max_health:
                self.health = self.max_health
    
    def level_up(self):
        """Aumenta o nível do personagem"""
        self.level += 1
        self.experience -= self.exp_to_next
        self.exp_to_next = int(self.exp_to_next * LEVEL_CONFIG["exp_multiplier"])
        
        # Aumentar atributos
        self.max_health += LEVEL_CONFIG["health_gain"]
        self.max_mana += LEVEL_CONFIG["mana_gain"]
        self.attack += LEVEL_CONFIG["attack_gain"]
        self.defense += LEVEL_CONFIG["defense_gain"]
        
        # Restaurar vida e mana
        self.health = self.max_health
        self.mana = self.max_mana
    
    def draw(self, screen):
        """Desenha o jogador na tela"""
        center_x = self.x
        center_y = self.y
        
        # Efeito de magia
        if self.casting_spell:
            self._draw_magic_effect(center_x, center_y)
        
        # Corpo do personagem
        pygame.draw.rect(screen, self.color, 
                        (center_x - self.size//2, center_y - self.size//2, 
                         self.size, self.size))
        pygame.draw.rect(screen, Colors.BLACK, 
                        (center_x - self.size//2, center_y - self.size//2, 
                         self.size, self.size), 2)
        
        # Cabeça
        self._draw_head(center_x, center_y)
        
        # Arma baseada no tipo
        self._draw_weapon(center_x, center_y)
    
    def _draw_magic_effect(self, center_x, center_y):
        """Desenha efeito de magia"""
        for i in range(10):
            angle = (self.spell_timer * 10 + i * 36) % 360
            radius = 30 + math.sin(self.spell_timer * 0.3) * 10
            particle_x = center_x + math.cos(math.radians(angle)) * radius
            particle_y = center_y + math.sin(math.radians(angle)) * radius
            pygame.draw.circle(self.screen, Colors.YELLOW, (int(particle_x), int(particle_y)), 3)
    
    def _draw_head(self, center_x, center_y):
        """Desenha a cabeça do personagem"""
        head_size = self.size // 3
        pygame.draw.rect(self.screen, (255, 220, 177), 
                        (center_x - head_size//2, center_y - self.size//2 - head_size//2, 
                         head_size, head_size))
        pygame.draw.rect(self.screen, Colors.BLACK, 
                        (center_x - head_size//2, center_y - self.size//2 - head_size//2, 
                         head_size, head_size), 1)
        
        # Olhos
        eye_size = 3
        pygame.draw.rect(self.screen, Colors.BLACK, 
                        (center_x - head_size//4, center_y - self.size//2 - head_size//4, 
                         eye_size, eye_size))
        pygame.draw.rect(self.screen, Colors.BLACK, 
                        (center_x + head_size//4 - eye_size, center_y - self.size//2 - head_size//4, 
                         eye_size, eye_size))
    
    def _draw_weapon(self, center_x, center_y):
        """Desenha a arma baseada no tipo de personagem"""
        if self.character_type == "warrior":
            # Espada
            pygame.draw.rect(self.screen, Colors.GRAY, 
                           (center_x + self.size//2, center_y - 5, 15, 3))
        elif self.character_type == "mage":
            # Cajado
            pygame.draw.rect(self.screen, Colors.BROWN, 
                           (center_x + self.size//2, center_y - 10, 3, 20))
            pygame.draw.circle(self.screen, Colors.YELLOW, 
                             (center_x + self.size//2 + 5, center_y - 15), 5)
        elif self.character_type == "archer":
            # Arco
            pygame.draw.arc(self.screen, Colors.BROWN, 
                          (center_x + self.size//2, center_y - 8, 12, 16), 
                          0, math.pi, 2)
        elif self.character_type == "rogue":
            # Adaga
            pygame.draw.rect(self.screen, Colors.GRAY, 
                           (center_x + self.size//2, center_y - 2, 8, 2))
