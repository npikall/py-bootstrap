"""my-custom-package: A Package to..."""

from importlib.metadata import version

__version__ = version("my-custom-package")

name = "my_custom_module"


def greet() -> str:
    """Greet the User."""
    return "Hello from my-custom-package"
