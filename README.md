# RPG Magia - Caverna do Dragão

Um jogo RPG de magia inspirado na série "Caverna do Dragão" com visual pixel art estilo jogos antigos.

## Estrutura do Projeto

```
game-cursor-teste/
├── main.py                 # Arquivo principal do jogo
├── requirements.txt        # Dependências do projeto
├── README.md              # Documentação
├── app_backup.py          # Backup do código original
├── src/                   # Código fonte organizado
│   ├── __init__.py        # Inicialização do módulo
│   ├── config.py          # Configurações do jogo
│   ├── player.py          # Classe do jogador
│   ├── sprites.py         # Sistema de sprites
│   └── screens.py         # Gerenciamento de telas
├── assets/                # Recursos do jogo
└── sprites/               # Sprites pixel art
```

## Características

- **4 Classes de Personagens**: Guerreiro, Mago, Arqueiro e Ladino
- **Sistema de Magia**: Cada classe possui magias únicas
- **Sistema de Progressão**: Níveis, experiência e atributos
- **Visual Pixel Art**: Estilo retrô inspirado em jogos clássicos
- **Interface Intuitiva**: Controles simples e interface clara
- **Código Organizado**: Estrutura modular e fácil manutenção

## Personagens

### 🗡️ Guerreiro
- **Força e Resistência**
- Magias: Golpe Poderoso, Fúria, Proteção
- Alta vida e defesa

### 🧙‍♂️ Mago
- **Magia e Sabedoria**
- Magias: Bola de Fogo, Cura, Escudo Mágico
- Alta mana e magias poderosas

### 🏹 Arqueiro
- **Precisão e Agilidade**
- Magias: Flecha Mágica, Chuva de Flechas, Precisão
- Velocidade e ataques à distância

### 🗡️ Ladino
- **Velocidade e Furtividade**
- Magias: Ataque Furtivo, Veneno, Invisibilidade
- Alta velocidade e ataques críticos

## Como Jogar

### Instalação
```bash
pip install -r requirements.txt
```

### Executar o Jogo
```bash
python main.py
```

### Controles

**Menu Principal:**
- `1` - Selecionar Guerreiro
- `2` - Selecionar Mago
- `3` - Selecionar Arqueiro
- `4` - Selecionar Ladino

**No Jogo:**
- `ESPAÇO` - Lançar Magia
- `R` - Descansar (recupera vida)
- `ESC` - Voltar ao Menu

## Sistema de Jogo

- **Vida**: Representada pela barra vermelha
- **Mana**: Representada pela barra azul
- **Experiência**: Ganha XP ao usar magias
- **Níveis**: Aumentam atributos e desbloqueiam novas habilidades
- **Regeneração**: Mana se regenera automaticamente

## Inspiração

O jogo é inspirado na série animada "Caverna do Dragão" e nos RPGs clássicos dos anos 80-90, com:
- Visual pixel art
- Personagens únicos com habilidades distintas
- Sistema de magia baseado em classes
- Progressão de personagem
- Interface retrô

Divirta-se explorando a caverna mágica! 🎮✨
