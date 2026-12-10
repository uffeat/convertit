from datetime import datetime, timezone
from importlib import import_module
import json
from pathlib import Path
import sys
from types import ModuleType


from tools import file, server

print("sys.path:", sys.path)  ##
parent = Path.cwd().parent
insertion = f"{parent}"
sys.path.insert(0, insertion)
print("sys.path:", sys.path)  ##


def index(*args, **kwargs):
    """."""
    


if __name__ == "__main__":
    with server("Running local server for rebooting path."):
        server.function('index', index)
        server.api('index', index)
        
