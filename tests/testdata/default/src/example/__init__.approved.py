"""example: A Package to..."""

from importlib.metadata import version

__version__ = version(__name__)

name = "example"


def greet() -> str:
    """Greet the User."""
    return "Hello from example"
