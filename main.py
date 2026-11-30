

from collections import deque
import pygame
import asyncio




async def main():


    # Initialize Pygame
    pygame.init()
    # setup code...
    while True:
        # game loop...
        pygame.display.flip()
        await asyncio.sleep(0)  # <--- CRITICAL: yields to browser



    # Screen settings
    WIDTH, HEIGHT = 900, 750
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Escape Zombie")


    # Colors
    WHITE = (255, 255, 255)
    BLACK = (20, 20, 20)
    GRAY = (220, 220, 220)
    BLUE = (50, 120, 220)
    RED = (220, 50, 50)
    GREEN = (50, 180, 80)
    ORANGE = (230, 120, 20)
    WALL_COLOR = (40, 40, 60)
    LIGHT_BLUE = (150, 180, 240)
    LIGHT_RED = (240, 150, 150)
    PURPLE = (140, 70, 180)


    # Grid settings
    ROWS, COLS = 25, 35
    CELL_SIZE = 24


    GRID_OFFSET_X = (WIDTH - COLS * CELL_SIZE) // 2
    GRID_OFFSET_Y = 100


    # Fonts
    font = pygame.font.SysFont(None, 24)
    font_large = pygame.font.SysFont(None, 36)


    # Start and goal
    start = (1, 1)
    goal = (ROWS - 2, COLS - 2)


    # Create maze
    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]


    # Outer walls
    for r in range(ROWS):
        for c in range(COLS):
            if r == 0 or r == ROWS - 1 or c == 0 or c == COLS - 1:
                grid[r][c] = 1


    # Interior obstacles
    obstacles = [
        (5, 1), (5, 2), (5, 3), (5, 4), (5, 5),
        (2, 8), (3, 8), (4, 8), (5, 8),
        (6, 8), (7, 8),
        (10, 5), (10, 6), (10, 7), (10, 8), (10, 9),
        (15, 3), (15, 4), (15, 5), (15, 6),
        (12, 12), (13, 12), (14, 12), (15, 12), (16, 12),
        (8, 15), (9, 15), (10, 15), (11, 15), (12, 15)
    ]


    for r, c in obstacles:
        if 0 < r < ROWS - 1 and 0 < c < COLS - 1:
            grid[r][c] = 1


    # Get neighboring open cells
    def get_neighbors(node):
        r, c = node
        neighbors = []


        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]


        for dr, dc in directions:
            nr, nc = r + dr, c + dc


            if 0 <= nr < ROWS and 0 <= nc < COLS:
                if grid[nr][nc] == 0:
                    neighbors.append((nr, nc))


        return neighbors


    # Reset both searches
    def reset_searches():


        nonlocal bfs_queue, bfs_visited, bfs_parent
        nonlocal bfs_path, bfs_done, bfs_count


        nonlocal dfs_stack, dfs_visited, dfs_parent
        nonlocal dfs_path, dfs_done, dfs_count


        # BFS uses a FIFO queue
        bfs_queue = deque([start])
        bfs_visited = {start}
        bfs_parent = {start: None}
        bfs_path = []
        bfs_done = False
        bfs_count = 0


        # DFS uses a LIFO stack
        dfs_stack = [start]
        dfs_visited = {start}
        dfs_parent = {start: None}
        dfs_path = []
        dfs_done = False
        dfs_count = 0


    # Search variables
    bfs_queue = deque()
    bfs_visited = set()
    bfs_parent = {}
    bfs_path = []
    bfs_done = False
    bfs_count = 0


    dfs_stack = []
    dfs_visited = set()
    dfs_parent = {}
    dfs_path = []
    dfs_done = False
    dfs_count = 0


    reset_searches()


    # Game variables
    running = True
    clock = pygame.time.Clock()


    # Main game loop
    while running:


        screen.fill(WHITE)


        # Event handling
        for event in pygame.event.get():


            if event.type == pygame.QUIT:
                running = False


            elif event.type == pygame.KEYDOWN:


                if event.key == pygame.K_r:
                    reset_searches()


        # --------------------------------
        # BFS SEARCH
        # --------------------------------


        if not bfs_done:


            if bfs_queue:


                current = bfs_queue.popleft()
                bfs_count += 1


                if current == goal:


                    # Reconstruct shortest path
                    curr = goal


                    while curr is not None:
                        bfs_path.append(curr)
                        curr = bfs_parent[curr]


                    bfs_path.reverse()
                    bfs_done = True


                else:


                    for nxt in get_neighbors(current):


                        if nxt not in bfs_visited:


                            bfs_visited.add(nxt)
                            bfs_parent[nxt] = current
                            bfs_queue.append(nxt)


            else:
                bfs_done = True


        # --------------------------------
        # DFS SEARCH
        # --------------------------------


        if not dfs_done:


            if dfs_stack:


                current = dfs_stack.pop()
                dfs_count += 1


                if current == goal:


                    # Reconstruct DFS path
                    curr = goal


                    while curr is not None:
                        dfs_path.append(curr)
                        curr = dfs_parent[curr]


                    dfs_path.reverse()
                    dfs_done = True


                else:


                    for nxt in get_neighbors(current):


                        if nxt not in dfs_visited:


                            dfs_visited.add(nxt)
                            dfs_parent[nxt] = current
                            dfs_stack.append(nxt)


            else:
                dfs_done = True


        # --------------------------------
        # DRAW MAZE
        # --------------------------------


        for r in range(ROWS):
            for c in range(COLS):


                rect = pygame.Rect(
                    GRID_OFFSET_X + c * CELL_SIZE,
                    GRID_OFFSET_Y + r * CELL_SIZE,
                    CELL_SIZE - 1,
                    CELL_SIZE - 1
                )


                if grid[r][c] == 1:
                    pygame.draw.rect(screen, WALL_COLOR, rect)
                else:
                    pygame.draw.rect(screen, GRAY, rect)


        # --------------------------------
        # DRAW BFS VISITED CELLS
        # --------------------------------


        for r, c in bfs_visited:


            if (r, c) != start and (r, c) != goal:


                rect = pygame.Rect(
                    GRID_OFFSET_X + c * CELL_SIZE + 4,
                    GRID_OFFSET_Y + r * CELL_SIZE + 4,
                    CELL_SIZE - 9,
                    CELL_SIZE - 9
                )


                pygame.draw.rect(screen, LIGHT_BLUE, rect)


        # --------------------------------
        # DRAW DFS VISITED CELLS
        # --------------------------------


        for r, c in dfs_visited:


            if (
                (r, c) != start
                and (r, c) != goal
                and (r, c) not in bfs_visited
            ):


                rect = pygame.Rect(
                    GRID_OFFSET_X + c * CELL_SIZE + 8,
                    GRID_OFFSET_Y + r * CELL_SIZE + 8,
                    CELL_SIZE - 17,
                    CELL_SIZE - 17
                )


                pygame.draw.rect(screen, LIGHT_RED, rect)


        # --------------------------------
        # DRAW BFS PATH
        # --------------------------------


        for r, c in bfs_path:


            rect = pygame.Rect(
                GRID_OFFSET_X + c * CELL_SIZE + 5,
                GRID_OFFSET_Y + r * CELL_SIZE + 5,
                CELL_SIZE - 10,
                CELL_SIZE - 10
            )


            pygame.draw.rect(screen, BLUE, rect)


        # --------------------------------
        # DRAW DFS PATH
        # --------------------------------


        for r, c in dfs_path:


            rect = pygame.Rect(
                GRID_OFFSET_X + c * CELL_SIZE + 9,
                GRID_OFFSET_Y + r * CELL_SIZE + 9,
                CELL_SIZE - 18,
                CELL_SIZE - 18
            )


            pygame.draw.rect(screen, RED, rect)


        # --------------------------------
        # DRAW START AND GOAL
        # --------------------------------


        start_rect = pygame.Rect(
            GRID_OFFSET_X + start[1] * CELL_SIZE,
            GRID_OFFSET_Y + start[0] * CELL_SIZE,
            CELL_SIZE - 1,
            CELL_SIZE - 1
        )


        pygame.draw.rect(screen, ORANGE, start_rect)


        goal_rect = pygame.Rect(
            GRID_OFFSET_X + goal[1] * CELL_SIZE,
            GRID_OFFSET_Y + goal[0] * CELL_SIZE,
            CELL_SIZE - 1,
            CELL_SIZE - 1
        )


        pygame.draw.rect(screen, GREEN, goal_rect)


        # --------------------------------
        # HUD
        # --------------------------------


        screen.blit(
            font_large.render(
                "HALLOWEEN MAZE: BFS vs DFS",
                True,
                BLACK
            ),
            (20, 15)
        )


        screen.blit(
            font.render(
                "Press R to restart the searches",
                True,
                BLACK
            ),
            (20, 55)
        )


        # Search counters
        screen.blit(
            font.render(
                f"BFS Explored: {bfs_count}",
                True,
                BLUE
            ),
            (480, 20)
        )


        screen.blit(
            font.render(
                f"DFS Explored: {dfs_count}",
                True,
                RED
            ),
            (680, 20)
        )


        # Legend
        screen.blit(
            font.render("BFS Visited", True, BLUE),
            (20, 700)
        )


        screen.blit(
            font.render("DFS Visited", True, RED),
            (160, 700)
        )


        screen.blit(
            font.render("Start", True, ORANGE),
            (310, 700)
        )


        screen.blit(
            font.render("Candy / Goal", True, GREEN),
            (410, 700)
        )


        # Completion message
        if bfs_done and dfs_done:


            if bfs_path and dfs_path:
                message = "Both algorithms found the candy!"
                color = GREEN


            else:
                message = "Search completed: No path found."
                color = RED


            screen.blit(
                font_large.render(message, True, color),
                (20, 75)
            )


        # Update display
        pygame.display.flip()


        clock.tick(10)


        # Allow browser to update
        await asyncio.sleep(0)


    pygame.quit()




asyncio.run(main())


