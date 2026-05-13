from render import render, create_maze_obj
import sys


def main() -> None:
    """
        Entry point for rendering a maze from a file.

        This function reads a file name from command-line arguments,
        creates a maze object, and renders it in the terminal using
        predefined colors.

        Args:
            None

        Raises:
            ValueError: If the number of command-line arguments is invalid.
            Exception: Propagates any exception raised during maze creation
                or rendering.
    """
    if len(sys.argv) != 2:
        raise ValueError("Invalid arguments passed.")
    file_name = sys.argv[1]
    base_color = "\033[31m"
    wall_color = "\033[34m"
    create_maze = create_maze_obj(0, file_name)
    render(base_color, create_maze, True, wall_color, 0, file_name)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
