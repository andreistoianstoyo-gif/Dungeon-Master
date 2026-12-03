import pygame
from settings import WIDTH

def draw_weapon_tooltip(screen,loot,equipped_weapon,font,camera_x,camera_y):
    w = loot.weapon
    if w is None:
        return

    damage_difference = w.damage - equipped_weapon.damage
    damage_sign = "+" if damage_difference > 0 else ""
    damage_colour = (90,230,120) if damage_difference > 0 else ((235,85,85) if damage_difference < 0 else (180,180,180))

    cooldown_difference = round(w.cooldown - equipped_weapon.cooldown, 2)
    cooldown_sign = "+" if cooldown_difference > 0 else ""

    cooldown_colour = (90,230,120) if cooldown_difference < 0 else ((235,85,85) if cooldown_difference > 0 else (180,180,180))

    lines = [
        (f"{w.rarity} {w.name}", w.colour),
        (f"DMG: {w.damage}({damage_sign}{damage_difference})",damage_colour),
        (f"Cooldown: {w.cooldown}s ({cooldown_sign}{cooldown_difference})", cooldown_colour),
        (f"[E] Swap Weapon", (255,255,110)),
    ]

    rendered = [font.render(text,True,colour) for text,colour in lines]
    padding = 10
    line_gap = 4
    box_width = max(surf.get_width() for surf in rendered) + padding * 2
    box_height = sum(surf.get_height() for surf in rendered) + line_gap * (len(rendered) - 1) + padding * 2

    screen_x = loot.rect.centerx - camera_x - box_width //2
    screen_y = loot.rect.top - camera_y - box_height - 14

    screen_x = max(8,min(WIDTH - box_width - 8, screen_x))
    screen_y = max(8, screen_y)

    panel = pygame.Surface((box_width,box_height), pygame.SRCALPHA)
    panel.fill((18,18,24,215))
    pygame.draw.rect(panel,w.colour,(0,0,box_width,box_height),2, border_radius=6)

    current_y = padding
    for surf in rendered:
        panel.blit(surf,(padding,current_y))
        current_y += surf.get_height() + line_gap

    screen.blit(panel,(screen_x,screen_y))