from typing import Dict, Union, Tuple, Optional, TypeAlias

ConfigValue: TypeAlias = Union[int, bool, str, Tuple[int, int]]
ConfigDict: TypeAlias = Dict[str, ConfigValue]


class ParseConfig:
    """
        Parses and validates a maze configuration file.

        This class reads a configuration file, extracts key-value pairs,
        and validates them to ensure they meet the required constraints
        for maze generation.

        Args:
            config_path (str): Path to the configuration file.

        Attributes:
            config_path (str): Path to the configuration file.
            config (ConfigDict): Dictionary storing,
            parsed configuration values.

        Raises:
            ValueError: If the configuration file contains invalid data.
    """

    def __init__(self, config_path: str) -> None:
        """
            Initializes the parser with a configuration file path.

            Args:
                config_path (str): Path to the configuration file.
        """
        self.config_path = config_path
        self.config: ConfigDict = {
            "WIDTH": 0,
            "HEIGHT": 0,
            "ENTRY": (0, 0),
            "EXIT": (0, 0),
            "PERFECT": True,
            "OUTPUT_FILE": "maze.txt",
        }

    def parse_config(self) -> Optional[ConfigDict]:
        """
            Parses the configuration file into a dictionary.

            Reads the configuration file line by line,
            validates keys and values,
            and constructs a configuration dictionary.

            Returns:
                Optional[ConfigDict]: Parsed configuration dictionary
                if valid, otherwise None.

            Raises:
                ValueError: If the file contains invalid formatting,
                duplicate keys,
                or missing required keys.
                FileNotFoundError: If the configuration file does not exist.
                PermissionError: If the file cannot be accessed.
        """
        required_keys = {
            "WIDTH", "HEIGHT", "ENTRY",
            "EXIT", "PERFECT", "OUTPUT_FILE"
        }
        optional_keys = required_keys.union({"SEED"})
        found_keys = set()
        keys_list = list(required_keys)
        keys_list.append("SEED")

        try:
            with open(self.config_path, "r") as f:
                for raw_line in f:
                    line = raw_line.strip()
                    if not line:
                        continue
                    if line.startswith("#"):
                        continue
                    if line.count("=") != 1:
                        raise ValueError(f"Invalid line format: '{line}'")

                    key, value = map(str.strip, line.split("=", 1))
                    key = key.upper()

                    if key not in keys_list:
                        if key in self.config:
                            raise ValueError(f"Duplicated {key}")
                        raise ValueError(f"Invalid key: {key}")
                    keys_list.remove(key)
                    self.fill_values(key, value)
                    found_keys.add(key)

            if found_keys != required_keys and found_keys != optional_keys:
                raise ValueError("Missing required keys")

            if self.validate():
                return self.config

        except ValueError as exc:
            print(f"Configuration error: {exc}")
        except FileNotFoundError:
            print(f"File not found: {self.config_path}")
        except PermissionError:
            print(f"Permission denied: {self.config_path}")
        except IsADirectoryError:
            print(f"Path must bellow to file not directory {self.config_path}")
        except Exception as err:
            print(f"{err}")
        return None

    def fill_values(self, key: str, value: str) -> None:
        """
        Assigns a parsed value to the configuration dictionary.

        Args:
            key (str): Configuration key.
            value (str): Raw string value from the config file.

        Raises:
            ValueError: If the value cannot be parsed,
            or is invalid for the key.
        """
        try:
            if key in ("WIDTH", "HEIGHT"):
                self.config[key] = int(value)

            elif key in ("ENTRY", "EXIT"):
                parts = tuple(map(int, value.split(",")))
                if len(parts) != 2:
                    raise ValueError("Coordinates must have two integers")
                self.config[key] = parts

            elif key == "PERFECT":
                if value.lower() not in ("true", "false"):
                    raise ValueError("PERFECT must be true or false")
                self.config[key] = value.lower() == "true"

            elif key == "OUTPUT_FILE":
                if not value:
                    raise ValueError("OUTPUT_FILE cannot be empty")
                self.config[key] = value

            elif key == "SEED":
                if value:
                    self.config[key] = value

        except ValueError as exc:
            raise ValueError(f"Invalid value for {key}: {exc}") from exc

    def validate(self) -> bool:
        """
            Validates the parsed configuration values.

            Ensures all required fields are present
            and conform to expected types
            and constraints (e.g., dimensions, coordinates, and output file).

            Returns:
                bool: True if the configuration is valid.

            Raises:
                ValueError: If any configuration value is invalid.
        """
        width = self.config["WIDTH"]
        height = self.config["HEIGHT"]

        if not isinstance(width, int) or not isinstance(height, int):
            raise ValueError("WIDTH and HEIGHT must be integers")

        if width <= 8 or height <= 8:
            raise ValueError("WIDTH > 8 and HEIGHT > 8 required")

        entry = self.config["ENTRY"]
        exit_ = self.config["EXIT"]

        if not isinstance(entry, tuple) or not isinstance(exit_, tuple):
            raise ValueError("ENTRY and EXIT must be tuples")

        if entry == exit_:
            raise ValueError("ENTRY and EXIT must be different")

        def in_bounds(coord: Tuple[int, int]) -> bool:
            x, y = coord
            return 0 <= x < height and 0 <= y < width

        if not in_bounds(entry):
            raise ValueError(f"ENTRY {entry} out of bounds")

        if not in_bounds(exit_):
            raise ValueError(f"EXIT {exit_} out of bounds")

        if not isinstance(self.config["PERFECT"], bool):
            raise ValueError("PERFECT must be boolean")

        output = self.config["OUTPUT_FILE"]
        if not isinstance(output, str) or not output:
            raise ValueError("OUTPUT_FILE must be a non-empty string")

        if output == self.config_path:
            raise ValueError(f"OUTPUT_FILE must not be the {self.config_path}")

        return True
