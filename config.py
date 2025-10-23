"""
Configurações do jogo RPG Magia
"""
import pygame

# Configurações da tela
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
FPS = 60

# Cores
class Colors:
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
    LIGHT_BLUE = (173, 216, 230)
    GOLD = (255, 215, 0)

# Configurações dos personagens
CHARACTER_CONFIGS = {
    "warrior": {
        "name": "Guerreiro",
        "description": "Força e resistência",
        "color": Colors.RED,
        "max_health": 120,
        "max_mana": 60,
        "attack": 15,
        "defense": 12,
        "speed": 8,
        "spells": ["Golpe Poderoso", "Fúria", "Proteção"]
    },
    "mage": {
        "name": "Mago",
        "description": "Magia e sabedoria",
        "color": Colors.BLUE,
        "max_health": 80,
        "max_mana": 120,
        "attack": 8,
        "defense": 6,
        "speed": 10,
        "spells": ["Bola de Fogo", "Cura", "Escudo Mágico"]
    },
    "archer": {
        "name": "Arqueiro",
        "description": "Precisão e agilidade",
        "color": Colors.GREEN,
        "max_health": 100,
        "max_mana": 80,
        "attack": 12,
        "defense": 8,
        "speed": 15,
        "spells": ["Flecha Mágica", "Chuva de Flechas", "Precisão"]
    },
    "rogue": {
        "name": "Ladino",
        "description": "Velocidade e furtividade",
        "color": Colors.PURPLE,
        "max_health": 90,
        "max_mana": 70,
        "attack": 14,
        "defense": 7,
        "speed": 18,
        "spells": ["Ataque Furtivo", "Veneno", "Invisibilidade"]
    }
}

# Configurações de magia
MAGIC_CONFIG = {
    "mana_cost": 20,
    "experience_gain": 10,
    "spell_duration": 30,  # frames
    "mana_regeneration": 0.1
}

# Configurações de nível
LEVEL_CONFIG = {
    "base_exp": 100,
    "exp_multiplier": 1.5,
    "health_gain": 20,
    "mana_gain": 15,
    "attack_gain": 2,
    "defense_gain": 1
}
