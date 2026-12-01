import os

from collections.abc import Callable
from typing import Any, Literal, overload

AOC_DIR = "aoc_2026"

StripMode = Literal["both", "right"] | None

# overload describes a specific way of calling the function
# transformer omitted -> defaults to returning list[str]
# * forces proceeding arguments to become keyword-only
@overload
def read_input(
    day: int, 
    *, 
    demo: bool = ..., 
    strip: StripMode = ...
) -> list[str] | None: ...

@overload
def read_input[T](
    path: str, 
    transformer: Callable[[str], T], 
    demo: bool = ..., 
    strip: StripMode = ...
) -> list[T] | None: ...

def read_input(
        day: int, 
        transformer: Callable[[str], Any] = str, 
        demo: bool = False,
        strip: StripMode = "both"
    ) -> list[Any] | None:
    """Read and transform lines from an input file

    Args:
        day: Puzzle day number - used to locate 'day_<day>.txt'
        transformer: Callable applied to each line after stripping. Defaults to `str`
        demo: Flag as to whether to read the demo or full puzzle input. Defaults to `False`
        strip: Whitespace stripping mode applied to each line
            - 'both': strip leading and trailing whitespace
            - 'right': strip leading whitespace only
            - 'None': strip only trailing newline character
            Defaults to `both`

    Returns:
        List of transformed lines from the input file (or None)
    """

    filename = f"day_{day}_demo.txt" if demo else f"day_{day}.txt"
    filepath = os.path.join(AOC_DIR, "inputs", filename)

    try:

        with open(filepath) as input_file:
            
            lines = []
            for line in input_file:
                if strip == "both":
                    line = line.strip()
                elif strip == "right":
                    line = line.rstrip()
                elif strip is None:
                    line = line.rstrip("\n")

                lines.append(transformer(line))

            return lines

    except FileNotFoundError:
        print(f"Input file not found: {filepath}")
        return None