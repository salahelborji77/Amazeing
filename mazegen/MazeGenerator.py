"""Module to handle maze generation logic."""

from .constants import DIR, OPPOSITE
import random
import sys
from collections import deque
from typing import Tuple, List, Set, Any, Optional


class MazeGenerator:
    """
        Generates a maze using a randomized depth-first search algorithm.

        Args:
            heigth (int): Height of the maze grid.
            width (int): Width of the maze grid.
            perfect (bool): If True, generates a perfect maze (no loops).
            exit_point (Tuple[int, int]): Coordinates of the maze exit.
            entry (Tuple[int, int]): Coordinates of the maze entry.
            output_file (str): Path to the output file.
            seed (Optional[Any]): Random seed for reproducibility.

        Attributes:
            grid (List[List[int]]): Internal maze representation.
            is_visited (Set[Tuple[int, int]]): Tracks visited cells.
            path (List[Tuple[int, int]]): Solution path.
            dir_path (List[str]): Directions of the solution path.
    """
    def __init__(
                self,
                heigth: int,
                width: int,
                perfect: bool,
                exit_point: Tuple[int, int],
                entry: Tuple[int, int],
                output_file: str,
                seed: Optional[Any] = None,
                pattern_choice: bool = True
            ) -> None:
        """
                Initializes the maze generator and validates input parameters.

                Args:
                    heigth (int): Height of the maze grid.
                    Must be between 9 and 50.
                    width (int): Width of the maze grid.
                    Must be between 9 and 50.
                    perfect (bool): If True,
                    generates a perfect maze (no loops).
                    exit_point (Tuple[int, int]): Coordinates of the maze exit.
                    entry (Tuple[int, int]): Coordinates of the maze entry.
                    output_file (str): Path to the file,
                    where the maze will be saved.
                    seed (Optional[Any]): Seed for random number generation.

                Raises:
                    ValueError: If height or width is invalid.
                    ValueError: If entry and exit points are the same.
                    ValueError: If entry or exit is outside the grid.
                    ValueError: If `perfect` is not a boolean.
        """
        if (
            heigth <= 8 or not f"{heigth}".isdigit()
            or heigth > 50
        ):
            raise ValueError(f"HEIGTH IS NOT VALID {heigth}")
        if (
            width <= 8 or not f"{width}".isdigit()
            or width > 50
        ):
            raise ValueError(f"WIDTH IS NOT VALID {width}")
        self.width = width
        self.heigth = heigth
        if entry == exit_point:
            raise ValueError("ENTRY IS EQUAL EXIT.")
        if not self.is_inside_grid(entry):
            raise ValueError("INVALID ENTRY POINT.")
        if not self.is_inside_grid(exit_point):
            raise ValueError("INVALID EXIT POINT.")
        if entry == exit_point:
            raise ValueError("EXIT MUST BE DIFFERENT TO ENTRY")
        self.entry = entry
        self.exit = exit_point
        self.is_visited: Set[Tuple[int, int]] = set()
        self.grid = [[15 for _ in range(width)] for _ in range(heigth)]
        self.path: List[Tuple[int, int]] = []
        self.dir_path: List[str] = []
        self.output_file = output_file
        self.pattern_choice = pattern_choice
        if not isinstance(perfect, bool):
            raise ValueError("Perfect must be Boolean Value.")
        self.perfect = perfect
        if seed:
            random.seed(str(seed))

    def is_3x3_open(self, i: int, j: int) -> bool:
        """
            Checks whether a 3x3 subgrid is fully open.

            Args:
                i (int): Starting row index.
                j (int): Starting column index.

            Returns:
                bool: True if the 3x3 area has no walls, False otherwise.
        """
        for dx in range(3):
            for dy in range(3):
                x = i + dx
                y = j + dy

                for ddx, ddy, dir_v in list(DIR.values()):
                    nx, ny = x + ddx, y + ddy

                    if i <= nx < i + 3 and j <= ny < j + 3:
                        if self.grid[x][y] & dir_v:
                            return False
        return True

    def bfs_algo(self) -> Tuple[List[Tuple[int, int]], List[Any]]:
        """
            Finds a path from entry to exit using BFS.

            Returns:
                Tuple[List[Tuple[int, int]], List[Any]]:
                    A tuple containing:
                    - List of coordinates forming the path.
                    - List of directions for the path.

            Note:
                Returns empty lists if no path is found.
        """
        #   first in first out
        start = self.entry
        end = self.exit

        queue = deque([self.entry])
        visited = {self.entry}
        parent = {}

        while queue:
            x, y = queue.popleft()
            if (x, y) == end:
                break
            for key in DIR:
                dx, dy, dir_v = DIR[key]
                nx, ny = x + dx, y + dy
                if not self.is_inside_grid((nx, ny)):
                    continue

                if self.grid[nx][ny] == -1:
                    continue

                if self.grid[x][y] & dir_v:
                    continue

                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    parent[(nx, ny)] = (x, y, key[0])
                    queue.append((nx, ny))

        path = []
        curr = end
        path_dir = []
        while curr != start:
            path.append(curr)
            saver = parent.get(curr)
            if saver is None:
                return ([], [])
            x, y, semb = saver
            curr = (x, y)
            path_dir.append(semb)

        path.append(self.entry)
        path_dir.reverse()
        path.reverse()
        return (path, path_dir)

    def creates_large_open_area(self, x: int, y: int) -> bool:
        """
            Determines if carving a cell creates a large open area.

            Args:
                x (int): Row index.
                y (int): Column index.

            Returns:
                bool: True if a 3x3 open space would be formed.
        """
        for i in range(x - 2, x + 1):
            for j in range(y - 2, y + 1):

                if i < 0 or j < 0:
                    continue
                if i + 2 >= self.heigth or j + 2 >= self.width:
                    continue

                if self.is_3x3_open(i, j):
                    return True

        return False

    def is_inside_grid(self, coord: Tuple[int, int]) -> bool:
        """
            Checks if a coordinate is inside the maze grid.

            Args:
                coord (Tuple[int, int]): Coordinate to validate.

            Returns:
                bool: True if inside the grid, False otherwise.
        """
        nx, ny = coord
        if not f"{nx}".isdigit() or not f"{ny}".isdigit():
            return False
        if nx < 0 or ny < 0:
            return False
        return (nx < self.heigth and ny < self.width)

    def get_neighbour(
                self,
                postion: Tuple[int, int]
            ) -> List[Tuple[int, int, int, str]]:
        """
            Finds valid unvisited neighboring cells.

            Args:
                postion (Tuple[int, int]): Current cell position.

            Returns:
                List[Tuple[int, int, int, str]]:
                    List of neighbors with direction metadata.
        """
        posts = []
        x, y = postion
        for key in DIR:
            dx, dy, dir_v = DIR[key]
            nx, ny = x + dx, y + dy
            if nx < 0 or ny < 0:
                continue
            if not self.is_inside_grid((nx, ny)):
                continue
            if (nx, ny) in self.is_visited:
                continue

            posts.append((nx, ny, dir_v, key))
        return posts

    def create_path(self) -> None:
        """
            Breaks walls randomly to create loops in the maze.

            Note:
                Only used when the maze is not perfect.
        """
        for x in range(self.heigth):
            for y in range(self.width):
                for key in DIR:
                    dx, dy, dir_v = DIR[key]
                    nx, ny = x + dx, y + dy

                    if not self.is_inside_grid((nx, ny)):
                        continue

                    if self.grid[x][y] == -1:
                        continue

                    if self.grid[nx][ny] == -1:
                        continue

                    if random.random() > 0.1:
                        continue

                    if self.grid[x][y] & dir_v:
                        self.grid[x][y] &= ~dir_v
                        self.grid[nx][ny] &= ~DIR[OPPOSITE[key]][2]

                        if self.creates_large_open_area(nx, ny):
                            self.grid[x][y] |= dir_v
                            self.grid[nx][ny] |= DIR[OPPOSITE[key]][2]

    def generate_grid(self) -> None:
        """
            Generates the maze using depth-first search with backtracking.

            Note:
                - Carves paths using a stack-based approach.
                - Optionally introduces loops.
                - Solves the maze after generation.
        """
        stack = [(0, 0)]
        self.is_visited.add((0, 0))
        if self.heigth > 8 and self.width > 8:
            self.pattern()
            for i in range(self.heigth):
                for j in range(self.width):
                    if self.grid[i][j] == -1:
                        self.is_visited.add((i, j))

        while stack:
            x, y = stack[-1]
            pos_post = self.get_neighbour((x, y))
            if not pos_post:
                stack.pop()
                continue
            nx, ny, dir_v, key = random.choice(pos_post)
            self.grid[x][y] &= ~dir_v
            self.grid[nx][ny] &= ~DIR[OPPOSITE[key]][2]
            self.is_visited.add((nx, ny))
            stack.append((nx, ny))
        if not self.perfect:
            self.create_path()

        self.path, self.dir_path = self.bfs_algo()
        self.save_info()

    def pattern(self) -> None:
        """
            Embeds a predefined pattern inside the maze.

            Note:
                Raises an error if the pattern overlaps entry or exit points.
        """
        if self.heigth <= 8 or self.width <= 8:
            return
        list_42 = [
            [1, 0, 1, 0, 1, 1, 1],
            [1, 0, 1, 0, 0, 0, 1],
            [1, 1, 1, 0, 1, 1, 1],
            [0, 0, 1, 0, 1, 0, 0],
            [0, 0, 1, 0, 1, 1, 1]
        ]
        list_13 = [
            [0, 0, 1, 0, 1, 1, 1],
            [0, 0, 1, 0, 0, 0, 1],
            [0, 0, 1, 0, 1, 1, 1],
            [0, 0, 1, 0, 0, 0, 1],
            [0, 0, 1, 0, 1, 1, 1]
        ]
        mid_coord = (int(self.heigth / 2), int(self.width / 2))
        start = (mid_coord[0] - 2, mid_coord[1] - 3)
        count = 0
        pattern_list = list_42 if self.pattern_choice else list_13
        for row in pattern_list:
            for cell in row:
                x, y = start
                if cell == 1:
                    if (x, y) == self.entry:
                        raise ValueError("ENTRY POINT ON PATTERNE.")
                    if (x, y) == self.exit:
                        raise ValueError("EXIT POINT ON PATTERNE.")
                    self.grid[x][y] = -1
                start = (start[0], start[1] + 1)
            start = (start[0] + 1, mid_coord[1] - 3)
            count += 1

    def save_info(self) -> None:
        """
            Saves the maze and solution path to a file.

            Raises:
                ValueError: If no path exists or output file is missing.
                Exception: If file writing fails.
        """
        if not self.path or not self.dir_path:
            raise ValueError("Path Not Found.")
        if not self.output_file:
            raise ValueError("File not insert to save.")
        try:
            with open(self.output_file, "w") as file:
                for line in self.grid:
                    saver = str(line)[1:]
                    line_saver = "".join(
                                [
                                    hex(int(i) if int(i) > 0 else 15)[-1]
                                    for i in saver[:-1].split(",")
                                ]
                            )
                    line_saver1 = line_saver.replace(" ", "").replace("'", "")
                    file.write(line_saver1.upper() + "\n")
                file.write("\n")
                file.write(
                    str(f"{self.entry}\n")
                    .replace("(", "")
                    .replace(")", "")
                    .replace(" ", "")
                )
                file.write(
                    str(f"{self.exit}\n")
                    .replace("(", "")
                    .replace(")", "")
                    .replace(" ", "")
                )
                file.write(str("".join(self.dir_path)))
        except PermissionError:
            print(f"Permission denied: {self.output_file}")
            sys.exit()
        except IsADirectoryError:
            print(f"Path must bellow to file not directory {self.output_file}")
            sys.exit()
        except Exception as err:
            print(f"ERROR: {err}")
            sys.exit()
