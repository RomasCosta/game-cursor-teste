# Documentação da API - RPG Magia

## Estrutura de Classes

### Game (main.py)
Classe principal que gerencia o loop do jogo.

**Métodos:**
- `__init__()`: Inicializa o jogo
- `run()`: Loop principal do jogo
- `handle_events()`: Processa eventos
- `update()`: Atualiza lógica do jogo
- `draw()`: Renderiza o jogo
- `start_game()`: Inicia o jogo com personagem selecionado

### Player (src/player.py)
Representa o jogador e suas características.

**Atributos:**
- `character_type`: Tipo do personagem
- `level`: Nível atual
- `health`: Vida atual
- `mana`: Mana atual
- `experience`: Experiência atual

**Métodos:**
- `update()`: Atualiza estado do jogador
- `cast_spell()`: Lança uma magia
- `rest()`: Descansa para recuperar vida
- `level_up()`: Aumenta nível do personagem
- `draw(screen)`: Desenha o jogador

### ScreenManager (src/screens.py)
Gerencia as diferentes telas do jogo.

**Telas disponíveis:**
- `MenuScreen`: Tela de seleção de personagem
- `GameScreen`: Tela principal do jogo

### SpriteRenderer (src/sprites.py)
Responsável por renderizar sprites pixel art.

**Métodos estáticos:**
- `draw_character_sprite()`: Desenha sprite de personagem
- `draw_weapon_sprite()`: Desenha arma do personagem

### BackgroundRenderer (src/sprites.py)
Renderiza o fundo do jogo.

**Métodos estáticos:**
- `draw_cave_background()`: Desenha fundo de caverna

### UIRenderer (src/sprites.py)
Renderiza a interface do usuário.

**Métodos estáticos:**
- `draw_health_bar()`: Desenha barra de vida
- `draw_mana_bar()`: Desenha barra de mana
- `draw_player_info()`: Desenha informações do jogador
- `draw_instructions()`: Desenha instruções de controle

## Configurações (src/config.py)

### Cores
Classe `Colors` com todas as cores utilizadas no jogo.

### Personagens
Dicionário `CHARACTER_CONFIGS` com configurações de cada personagem:
- `name`: Nome do personagem
- `description`: Descrição
- `color`: Cor principal
- `max_health`: Vida máxima
- `max_mana`: Mana máxima
- `attack`: Ataque base
- `defense`: Defesa base
- `speed`: Velocidade
- `spells`: Lista de magias

### Magia
Dicionário `MAGIC_CONFIG` com configurações de magia:
- `mana_cost`: Custo de mana
- `experience_gain`: Experiência ganha
- `spell_duration`: Duração do efeito
- `mana_regeneration`: Regeneração de mana

### Níveis
Dicionário `LEVEL_CONFIG` com configurações de progressão:
- `base_exp`: Experiência base para subir de nível
- `exp_multiplier`: Multiplicador de experiência
- `health_gain`: Aumento de vida por nível
- `mana_gain`: Aumento de mana por nível
- `attack_gain`: Aumento de ataque por nível
- `defense_gain`: Aumento de defesa por nível

## Como Adicionar Novos Personagens

1. **Adicionar configuração** em `src/config.py`:
```python
CHARACTER_CONFIGS["novo_personagem"] = {
    "name": "Nome do Personagem",
    "description": "Descrição",
    "color": Colors.COR,
    "max_health": 100,
    "max_mana": 80,
    "attack": 12,
    "defense": 8,
    "speed": 10,
    "spells": ["Magia 1", "Magia 2", "Magia 3"]
}
```

2. **Adicionar opção no menu** em `src/screens.py`:
```python
elif event.key == pygame.K_5:
    self.game.selected_character = "novo_personagem"
    self.game.start_game()
```

3. **Adicionar sprite** em `src/sprites.py`:
```python
elif char_type == 4:  # Novo personagem
    # Desenhar arma específica
    pygame.draw.rect(screen, COR, (x + sprite_size, y + 8, 10, 12))
```

4. **Adicionar arma** em `src/player.py`:
```python
elif self.character_type == "novo_personagem":
    # Desenhar arma específica
    pygame.draw.rect(screen, COR, (center_x + self.size//2, center_y - 5, 10, 3))
```

## Como Adicionar Novas Telas

1. **Criar nova classe de tela** em `src/screens.py`:
```python
class NovaTela(Screen):
    def handle_events(self, event):
        # Processar eventos
        pass
    
    def update(self):
        # Atualizar lógica
        pass
    
    def draw(self, screen):
        # Desenhar tela
        pass
```

2. **Registrar no ScreenManager**:
```python
self.screens = {
    "menu": MenuScreen(game),
    "game": GameScreen(game),
    "nova_tela": NovaTela(game)
}
```

3. **Mudar para nova tela**:
```python
self.game.current_screen = "nova_tela"
```

## Eventos de Teclado

### Menu Principal
- `1-4`: Selecionar personagem
- `ESC`: Sair do jogo

### Jogo
- `ESPAÇO`: Lançar magia
- `R`: Descansar
- `ESC`: Voltar ao menu

## Sistema de Coordenadas

- **Origem**: Canto superior esquerdo (0, 0)
- **X**: Aumenta da esquerda para direita
- **Y**: Aumenta de cima para baixo
- **Tamanho da tela**: 1024x768 pixels
