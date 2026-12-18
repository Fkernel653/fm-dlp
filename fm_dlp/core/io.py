import sys
from typing import TextIO

RESET = "\033[0m"

BOLD_WHITE = "\033[37m"
GRAY = "\033[90m"

BOLD_RED = "\033[1;31m"
BOLD_GREEN = "\033[1;32m"
BOLD_YELLOW = "\033[1;33m"
BOLD_CYAN = "\033[1;36m"

colors_enabled = True


def echo(text: str, quiet: bool = False, file: TextIO = sys.stdout) -> None:
    """Print a message to the specified output stream with a newline."""
    if not quiet:
        file.write(text + "\n")


def set_colors(enabled: bool):
    global colors_enabled
    colors_enabled = enabled


def styled(text: str, color: str) -> str:
    """Apply ANSI color codes to text if color output is enabled."""
    result = color + text + RESET if colors_enabled else text
    return result


def info(
    text: str, quiet: bool = False, echo_out: bool = True, prefix: str = "Info: "
) -> str:
    """Format text as an informational message with bold cyan coloring."""
    result = (BOLD_CYAN + prefix + RESET + text) if colors_enabled else (prefix + text)
    if not quiet and echo_out:
        echo(result)
    return result


def success(
    text: str, quiet: bool = False, echo_out: bool = True, prefix: str = "Success: "
) -> str:
    """Format text as a success message with bold green coloring."""
    result = (BOLD_GREEN + prefix + RESET + text) if colors_enabled else (prefix + text)
    if not quiet and echo_out:
        echo(result)
    return result


def warning(
    text: str, warnings: bool = True, echo_out: bool = True, prefix: str = "Warning: "
) -> str:
    """Format text as a warning message with bold yellow coloring."""
    result = (
        (BOLD_YELLOW + prefix + RESET + text) if colors_enabled else (prefix + text)
    )
    if warnings and echo_out:
        echo(result)
    return result


def error(text: str, echo_out: bool = True, prefix: str = "Error: ") -> str:
    """Format text as an error message with bold red coloring."""
    result = (BOLD_RED + prefix + RESET + text) if colors_enabled else (prefix + text)
    if echo_out:
        echo(result, file=sys.stderr)
        sys.exit(1)
    return result
