"""my-awesome-project: A Package to..."""

from importlib.metadata import version

__version__ = version("my-awesome-project")

name = "my_awesome_project"


def greet() -> str:
    """Greet the User."""
    return "Hello from my-awesome-project"
