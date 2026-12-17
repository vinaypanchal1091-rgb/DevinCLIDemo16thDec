"""Display a personalized greeting for a given name."""

import sys


def build_greeting(name):
    """Return a greeting message for ``name``."""
    return f"Hello, {name}!"


def main(argv=None):
    """Greet the name passed on the command line, or prompt for one."""
    args = sys.argv[1:] if argv is None else argv
    name = " ".join(args).strip() if args else input("Enter your name: ")
    print(build_greeting(name.strip() or "World"))


if __name__ == "__main__":
    main()
