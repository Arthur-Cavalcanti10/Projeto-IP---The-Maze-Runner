import pygame

APP_TITLE = "The Maze Runner"
FPS = 30

CELL_SIZE = 60
MARGIN = 5
COLS = 10
ROWS = 7
HUD_HEIGHT = 140

BOARD_WIDTH = COLS * (CELL_SIZE + MARGIN) + MARGIN
BOARD_HEIGHT = ROWS * (CELL_SIZE + MARGIN) + MARGIN
WINDOW_SIZE = (BOARD_WIDTH, BOARD_HEIGHT + HUD_HEIGHT)

BACKGROUND = (30, 30, 30)
BOARD_INNER = (30, 30, 30)
PANEL = (40, 40, 40)
PANEL_EDGE = (50, 50, 50)
TEXT = (238, 240, 245)
MUTED = (168, 175, 190)

CELL_COLORS = {
    "start": (30, 30, 30),
    "end": (30, 30, 30),
    "white": (245, 245, 245),
    "red": (220, 50, 50),
    "green": (50, 200, 50),
    "yellow": (240, 220, 70),
    "blue": (80, 140, 240),
    "black": (30, 30, 30),
}


class ScenePlayer:
    def __init__(self, name, color, pos, life=10):
        self.name = name
        self.color = color
        self.pos = pos
        self.life = life


class DemoScene:
    def __init__(self, board, perimeter_positions, players, current_idx, last_roll, message):
        self.board = board
        self.perimeter_positions = perimeter_positions
        self.players = players
        self.current_idx = current_idx
        self.last_roll = last_roll
        self.message = message


def build_perimeter_positions():
    positions = []

    for column in range(COLS):
        positions.append(column)

    for row in range(1, ROWS - 1):
        positions.append(row * COLS + (COLS - 1))

    for column in range(COLS - 1, -1, -1):
        positions.append((ROWS - 1) * COLS + column)

    for row in range(ROWS - 2, 0, -1):
        if row in (1, 2):
            continue
        positions.append(row * COLS)

    return positions


def build_demo_board():
    total_cells = ROWS * COLS
    board = [None] * total_cells

    perimeter_types = [
        "start", "white", "red", "green", "white", "blue", "white", "yellow", "white", "red",
        "green", "black", "blue", "white", "white", "red", "green", "white", "yellow", "white",
        "red", "green", "white", "blue", "red", "yellow", "green", "end",
    ]

    perimeter_positions = build_perimeter_positions()
    if len(perimeter_types) != len(perimeter_positions):
        if len(perimeter_types) < len(perimeter_positions):
            while len(perimeter_types) < len(perimeter_positions):
                perimeter_types += perimeter_types
        perimeter_types = perimeter_types[: len(perimeter_positions)]

    for index, board_index in enumerate(perimeter_positions):
        board[board_index] = perimeter_types[index]

    return board


def build_demo_scene():
    board = build_demo_board()
    perimeter_positions = build_perimeter_positions()

    players = [
        ScenePlayer("Jogador 1", (255, 200, 40), 0),
        ScenePlayer("Jogador 2", (180, 80, 255), 6),
    ]

    return DemoScene(
        board=board,
        perimeter_positions=perimeter_positions,
        players=players,
        current_idx=0,
        last_roll=4,
        message="Base visual pronta. Integrar logica do jogo nos modulos separados.",
    )


def draw_board(screen: pygame.Surface, board: list[str | None], font: pygame.font.Font) -> None:
    screen.fill(BACKGROUND)

    board_rect = pygame.Rect(0, 0, WINDOW_SIZE[0], ROWS * (CELL_SIZE + MARGIN) + MARGIN)
    pygame.draw.rect(screen, BOARD_INNER, board_rect)

    for index, cell_type in enumerate(board):
        row = index // COLS
        column = index % COLS
        x = MARGIN + column * (CELL_SIZE + MARGIN)
        y = MARGIN + row * (CELL_SIZE + MARGIN)
        cell_rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

        if cell_type is None:
            pygame.draw.rect(screen, (20, 20, 20), cell_rect)
            continue

        color = CELL_COLORS.get(cell_type, (200, 200, 200))
        pygame.draw.rect(screen, color, cell_rect)
        pygame.draw.rect(screen, PANEL_EDGE, cell_rect, 2)

        txt = font.render(str(index), True, (0, 0, 0))
        screen.blit(txt, (x + 4, y + 2))


def draw_players(
    screen: pygame.Surface,
    players: list,
    perimeter_positions: list[int],
) -> None:
    for index, player in enumerate(players):
        safe_position = max(0, min(player.pos, len(perimeter_positions) - 1))
        board_index = perimeter_positions[safe_position]
        row = board_index // COLS
        column = board_index % COLS
        x = MARGIN + column * (CELL_SIZE + MARGIN)
        y = MARGIN + row * (CELL_SIZE + MARGIN)

        offset_x = 10 if index == 0 else 30
        offset_y = 30
        center = (x + offset_x, y + offset_y)

        pygame.draw.circle(screen, player.color, center, 10)


def draw_hud(
    screen: pygame.Surface,
    players: list,
    current_idx: int,
    last_roll: int,
    message: str,
    font_big: pygame.font.Font,
    font: pygame.font.Font,
) -> None:
    hud_y = ROWS * (CELL_SIZE + MARGIN) + MARGIN
    pygame.draw.rect(screen, PANEL, (0, hud_y, WINDOW_SIZE[0], HUD_HEIGHT))

    y = hud_y + 10
    for i, player in enumerate(players):
        txt = f"{player.name}: Vida={player.life} Pos={player.pos}"
        surf = font.render(txt, True, player.color)
        screen.blit(surf, (10, y + i * 26))

    info = f"Vez: {players[current_idx].name} | Ultimo dado: {last_roll}"
    screen.blit(font.render(info, True, (230, 230, 230)), (10, y + 60))
    screen.blit(font.render(message, True, (200, 200, 200)), (10, y + 90))