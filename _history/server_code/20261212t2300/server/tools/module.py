from importlib import import_module
from types import ModuleType
from anvil import app




def module(specifier: str) -> ModuleType:
    return import_module(f"{app.package_name}.{specifier}")



Base = module('tools').Base



class Module(ModuleType, Base):
    """."""
    def __init__(self, name):
        super().__init__(name)
