import sys

import pygame

from src.player_logic.turns import decide_starting_player, move_player, roll_die
from src.visual.renderer import APP_TITLE, FPS, WINDOW_SIZE, build_demo_scene, draw_board, draw_hud, draw_players


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode(WINDOW_SIZE)
    pygame.display.set_caption(APP_TITLE)
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(None, 20)
    font_big = pygame.font.SysFont(None, 28)

    scene = build_demo_scene()
    scene.current_idx = decide_starting_player(len(scene.players))
    perimeter_length = len(scene.perimeter_positions)
    phase = "roll"
    scene.message = f"Vez de {scene.players[scene.current_idx].name}"
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    if phase == "roll":
                        player = scene.players[scene.current_idx]
                        scene.last_roll = roll_die()
                        player.pos = move_player(player.pos, scene.last_roll, perimeter_length)
                        scene.message = f"{player.name} rolou {scene.last_roll} e foi para casa {player.pos}"
                        phase = "next"
                    elif phase == "next":
                        scene.current_idx = (scene.current_idx + 1) % len(scene.players)
                        phase = "roll"
                        scene.message = f"Vez de {scene.players[scene.current_idx].name}"

        draw_board(screen, scene.board, font)
        draw_players(screen, scene.players, scene.perimeter_positions)
        draw_hud(screen, scene.players, scene.current_idx, scene.last_roll, scene.message, font_big, font)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()