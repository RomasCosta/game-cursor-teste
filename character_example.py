"""
Exemplo de como adicionar novos personagens ao jogo
"""
from .config import CHARACTER_CONFIGS, Colors

# Exemplo de como adicionar um novo personagem
# Basta adicionar uma nova entrada no dicionário CHARACTER_CONFIGS

def add_new_character():
    """
    Exemplo de como adicionar um novo personagem
    """
    # Adicionar novo personagem ao dicionário de configurações
    CHARACTER_CONFIGS["paladin"] = {
        "name": "Paladino",
        "description": "Justiça e proteção divina",
        "color": Colors.GOLD,
        "max_health": 110,
        "max_mana": 90,
        "attack": 13,
        "defense": 10,
        "speed": 12,
        "spells": ["Cura Divina", "Escudo Sagrado", "Golpe Justo"]
    }
    
    # Para usar o novo personagem, você precisará:
    # 1. Adicionar a opção no menu (screens.py)
    # 2. Adicionar o sprite no SpriteRenderer (sprites.py)
    # 3. Adicionar a arma no método _draw_weapon (player.py)

# Exemplo de personagem personalizado
CUSTOM_CHARACTER = {
    "name": "Necromante",
    "description": "Magia das trevas e invocação",
    "color": (75, 0, 130),  # Roxo escuro
    "max_health": 85,
    "max_mana": 140,
    "attack": 10,
    "defense": 5,
    "speed": 9,
    "spells": ["Invocar Esqueleto", "Drenar Vida", "Escuridão"]
}
