from importlib import import_module
from types import ModuleType
from anvil import app


def module(*args, **kwargs) -> ModuleType:
    """Returns module from path.""" 
    path = next((v for i, v in enumerate(args) if not i and isinstance(v, str)), None)
    if isinstance(path, str):
        if path.endswith('.py'):
            path = path[:-3]
        path = path.replace("/", ".") 
        return import_module(f"{app.package_name}.{path}")
    return import_module(app.package_name)
    

            
                 
            

       

