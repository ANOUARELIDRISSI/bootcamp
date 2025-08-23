# Super Masso Game

A 2D platformer game inspired by Super Mario, built with Python and Pygame.

## Features

- **Player Character**: Control Super Masso with smooth movement and jumping
- **Enemies**: Jump on enemies to defeat them and earn points
- **Platforms**: Navigate through various types of platforms (grass, stone, normal)
- **Procedural Background**: Dynamic background with parallax scrolling mountains, clouds, and stars
- **Lives System**: Start with 3 lives, lose one when touching enemies or falling
- **Score System**: Earn points by defeating enemies
- **Level Progression**: Complete the level by reaching the goal

## Controls

- **Arrow Keys** or **WASD**: Move left/right
- **Space** or **Up Arrow** or **W**: Jump
- **P**: Pause/Unpause game
- **R**: Restart game (when game over)

## Installation

1. Make sure you have Python 3.x installed
2. Install Pygame: `pip install pygame`
3. Run the game: `python main.py`

## Project Structure

```
super_masso_game/
├── main.py           # Main game loop
├── config.py         # Game configuration and constants
├── player.py         # Player class and logic
├── enemy.py          # Enemy class and AI
├── platform.py       # Platform class for level geometry
├── background.py     # Procedural background generation
├── game.py           # Main game class and state management
├── levels/
│   └── level1.py     # Level 1 layout and enemy placement
└── README.md         # This file
```

## Gameplay

- Control Super Masso through a challenging platformer level
- Jump on enemies to defeat them and earn 100 points each
- Avoid touching enemies from the side or you'll lose a life
- Reach the yellow goal area to complete the level
- Don't fall off the bottom of the screen or you'll lose a life!

## Game Features

- **Smooth Physics**: Realistic gravity and collision detection
- **Enemy AI**: Enemies patrol platforms and turn around at edges
- **Camera System**: Smooth camera following with level boundaries
- **Visual Effects**: Animated sprites and parallax background scrolling
- **Multiple Platform Types**: Different visual styles for variety

## Future Enhancements

- Multiple levels
- Power-ups and collectible items
- Sound effects and background music
- More enemy types
- Moving platforms
- Checkpoint system

Enjoy playing Super Masso!
