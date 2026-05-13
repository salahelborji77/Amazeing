from mazegen.MazeGenerator import MazeGenerator
from parser import ParseConfig
from typing import Tuple, Optional, cast
import os
import sys
import random

colors = [
    "\033[31m",
    "\033[32m",
    "\033[33m",
    "\033[34m",
    "\033[35m",
    "\033[36m",
    "\033[37m",
]

reset_color = "\033[0m"


def create_maze_obj(
        counter: int,
        file_name: str,
        pattern_choice: bool = True
        ) -> MazeGenerator:
    """
            Creates and generates a maze object from a configuration file.

        This function parses a configuration file, initializes a MazeGenerator,
        generates the maze grid, and returns the resulting object.

        Args:
            counter (int): Counter used to determine whether to reuse the seed
                or generate a new random one.
            file_name (str): Path to the configuration file.

        Returns:
            MazeGenerator: A fully initialized and generated maze object.

        Raises:
            SystemExit: If configuration parsing fails.
            ValueError: If the generated grid is empty.
    """
    parsed_config = ParseConfig(file_name)
    config = parsed_config.parse_config()
    if config is None:
        print("Config parsing failed")
        sys.exit()

    heigth = cast(int, config["HEIGHT"])
    width = cast(int, config["WIDTH"])
    entry = cast(Tuple[int, int], config["ENTRY"])
    exit_point = cast(Tuple[int, int], config["EXIT"])
    output_file = cast(str, config["OUTPUT_FILE"])
    perfect = cast(bool, config["PERFECT"])
    if counter == 0:
        seed = cast(Optional[int], config.get("SEED"))
    else:
        seed = random.randint(1, 1000)

    create_maze = MazeGenerator(
        heigth=heigth,
        width=width,
        entry=entry,
        perfect=perfect,
        exit_point=exit_point,
        output_file=output_file,
        seed=seed,
        pattern_choice=pattern_choice
    )
    create_maze.generate_grid()
    if not create_maze.grid:
        raise ValueError("Grid is empty.")

    return create_maze


def print_header(create_maze: MazeGenerator) -> None:
    """
        Prints formatted header information about the maze.

        Displays the maze type (perfect or imperfect) and its dimensions.

        Args:
            create_maze (MazeGenerator): The maze object to describe.
    """
    maze_type = "Perfect Maze" if create_maze.perfect else "Unperfect Maze"
    print("=" * 40)
    print(f"🧩  {maze_type}")
    print(f"📏  Size: {create_maze.heigth} x {create_maze.width}")
    print("=" * 40 + "\n")


def render(
            color: str,
            create_maze: MazeGenerator,
            show_path: bool,
            pattern_color: str,
            counter: int,
            file_name: str
        ) -> None:
    """
        Renders the maze in the terminal with interactive options.

        Displays the maze grid using ANSI colors, optionally overlays the
        solution path, and provides user interaction for regenerating or
        modifying the display.

        Args:
            color (str): ANSI color code for maze walls.
            create_maze (MazeGenerator): The maze object to render.
            show_path (bool): Whether to display the solution path.
            pattern_color (str): ANSI color code for pattern cells.
            counter (int): Regeneration counter for seed control.
            file_name (str): Path to the configuration file.

        Raises:
            SystemExit: If the user chooses to exit or an error occurs.
            ValueError: If the selected menu option is invalid.
    """
    solve_path = create_maze.path
    grid = create_maze.grid
    rows = len(grid)
    cols = len(grid[0])

    print_header(create_maze)

    h = rows * 2 + 1
    w = cols * 2 + 1

    wall = f"{color}█{reset_color}"
    space = " "

    print_grid = [[wall for _ in range(w)] for _ in range(h)]

    for i in range(rows):
        for j in range(cols):
            x = i * 2 + 1
            y = j * 2 + 1

            print_grid[x][y] = space
            cell = grid[i][j]

            if cell == -1:
                print_grid[x][y] = f"{pattern_color}#{reset_color}"
                continue
            if i > 0 and not (cell & 1):
                print_grid[x - 1][y] = space
            if j < cols - 1 and not (cell & 2):
                print_grid[x][y + 1] = space
            if i < rows - 1 and not (cell & 4):
                print_grid[x + 1][y] = space
            if j > 0 and not (cell & 8):
                print_grid[x][y - 1] = space

    for (i, j) in solve_path:
        x = i * 2 + 1
        y = j * 2 + 1
        if (i, j) == create_maze.exit:
            print_grid[x][y] = f"{colors[1]}⚑{reset_color}"
            continue
        if (i, j) == create_maze.entry:
            print_grid[x][y] = f"{colors[0]}⚑{reset_color}"
            continue
        if show_path:
            print_grid[x][y] = f"{colors[1]}*{reset_color}"

    for line in print_grid:
        print("".join(line))

    print("1. Exit")
    print("2. Regenerate")
    print("3. Change Color")
    print("4. Show Path")
    print("5. Change Pattern Color")
    print("6. Change Pattern")

    try:
        option = int(input("Enter option: "))
        if option == 1:
            os.system("clear")
            sys.exit()
        if option == 2:
            create_maze = create_maze_obj(counter + 1, file_name)
            os.system("clear")
            render(
                color, create_maze,
                show_path, pattern_color,
                counter + 1, file_name
            )
        if option == 3:
            os.system("clear")
            save_list = colors.copy()
            save_list.remove(color)
            choise_color = random.choice(save_list)
            render(
                choise_color, create_maze,
                show_path, pattern_color, counter,
                file_name
            )
        if option == 4:
            os.system("clear")
            render(
                color,
                create_maze,
                not show_path,
                pattern_color,
                counter,
                file_name
            )
        if option == 5:
            os.system("clear")
            save_list = colors.copy()
            save_list.remove(pattern_color)
            choise_color = random.choice(save_list)
            render(
                color, create_maze,
                show_path, choise_color,
                counter, file_name
            )
        if option == 6:
            os.system("clear")
            create_maze = create_maze_obj(
                counter,
                file_name,
                not create_maze.pattern_choice
                )
            render(
                color,
                create_maze,
                show_path,
                pattern_color,
                counter,
                file_name
            )
        else:
            raise ValueError("value must be in range 1-6.")
    except ValueError as err:
        print(f"ERROR: {err}")
        sys.exit()
