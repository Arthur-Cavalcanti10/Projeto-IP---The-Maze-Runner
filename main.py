import sys

import pygame

from src.visual.renderer import APP_TITLE, FPS, WINDOW_SIZE, build_demo_scene, draw_board, draw_hud, draw_players


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode(WINDOW_SIZE)
    pygame.display.set_caption(APP_TITLE)
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(None, 20)
    font_big = pygame.font.SysFont(None, 28)

    scene = build_demo_scene()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        draw_board(screen, scene.board, font)
        draw_players(screen, scene.players, scene.perimeter_positions)
        draw_hud(screen, scene.players, scene.current_idx, scene.last_roll, scene.message, font_big, font)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()