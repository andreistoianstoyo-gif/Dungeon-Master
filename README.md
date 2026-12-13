# Dungeon Master

# Description
A 2D Dungeon Game where you are a knight and you have to defeat the monsters

# NOTE
- i used ai to learn pygame and for help with few parts of the game but the rest of it it's written by me

## Features
- i used a 16x16 Dungeon Tileset from 0x72 to generate the map and the walls (https://0x72.itch.io/16x16-dungeon-tileset)
- i created a combat system with cooldown which varies from weapon to weapon
- lobby screen and multiple levels
- added 11 weapons with 5 rarities(Common, Rare, Epic, Legendary and Mythic) from which 9 are melee weapons(Katana, Dagger, Hammer, Club, Axe, Mace, Machete, Double Axe) with different stats and 2 ranged weapons(Hunter Bow with arrows and Staff Mage with skulls)
- 4 types of potions(the red flash which gives you +2hp AKA 1 heart), (the yellow flask which gives you + 35 speed for 8 seconds), (the blue flask which gives you attack speed during the dungeon),(the green flash which adds another heart to the total of hearts) and coins, ofc
- monsters have A* pathfinding and there are 2 types of monsters, the red one which has 220 health and the green-ish one which has 340 health, they don't overlap and they go around the walls(they won't be stuck unless i spawned them into walls)
- pause menu with blurred background where you have Resume, Reset Level and Return to Lobby
- follow-up camera
- changed the layout of the levels to be more dungeon-like

## Controls

- WASD to move character
- Left Click to Attack
- Shift to toggle SHIFT-LOCK
- E to change the weapon or open the chest
- R to Restart the game
- ESC to enter pause menu
- Enter to enter the dungeon

# Incoming updates
- Sounds(sounds effect and background music)
- Bosses
- More levels of course 

## Installation & Setup

1. Clone the repository:
   (inside your terminal paste this)
   - ```git clone https://github.com/andreistoianstoyo-gif/Dungeon-Master.git```
   - ```cd Dungeon-Master```

2. Install dependencies
   - ```pip install -r requirements.txt```

3. Run the game
   - ```python main.py```

# GAMEPLAY PREVIEW



https://github.com/user-attachments/assets/52fb0b69-38f4-47f6-bd8c-3b85c73a735a








