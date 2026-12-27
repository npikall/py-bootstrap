"""example: A Package to..."""

from importlib.metadata import version

__version__ = version("example")

name = "example"


def greet() -> str:
    """Greet the User."""
    return "Hello from example"
