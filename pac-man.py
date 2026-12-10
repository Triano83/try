"""Command-line entry point for Pac-Man."""
import sys


def start() -> int:
    """Check usage and report missing dependencies without a traceback."""
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py <config.json>", file=sys.stderr)
        return 1
    try:
        from pacman_game.cli import main
    except ImportError as error:
        print(f"Cannot start: {error}. Run make install.", file=sys.stderr)
        return 1
    return main()


if __name__ == "__main__":
    sys.exit(start())
