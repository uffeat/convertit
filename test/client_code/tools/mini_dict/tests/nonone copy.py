def test(MiniDict):
    """."""
    data = MiniDict(foo=8)
    print("data:", data)




if __name__ == "__main__":
    import importlib.util
    from pathlib import Path
    import sys
    from types import ModuleType

    sys.path.insert(0, f'{Path.cwd().parent}/development/client_code')

    import tools as tools

    ##from tools import Base, MiniDict, base
    Base = tools.__dict__.get('Base')
    MiniDict = tools.__dict__.get('MiniDict')
    base = tools.__dict__.get('base')

    print("base:", base)
    


    def use(specifier):
        """Import a module given its name and file path."""
        if specifier in sys.modules:
            module = sys.modules[specifier]
        else:
            path = Path.cwd().parent / f'development/{specifier}'
            spec = importlib.util.spec_from_file_location(path.name, path)
            module = importlib.util.module_from_spec(spec)
            sys.modules[specifier] = module
            spec.loader.exec_module(module)

        
        ##members = [v for k, v in module.__dict__.items() if isinstance(k, str) and not k.startswith('__')]
        ##print("members:", members)

    
        return module

    
    class use:
        def __init__(self):
            """."""
            sys.path.insert(0, f'{Path.cwd().parent}/development/client_code')
            self._.update(parent = __import__())

            sys.path.pop(0)

        @property
        def _(self) -> dict:
            return self.__dict__.setdefault("__", {})

        def __getattr__(self, key: str):
            # Ensure that getattr and hasattr works
            if key not in self._:
                raise AttributeError(key)
            return self._[key]
    
    
    def use(specifier: str) -> ModuleType:
        """."""
       
       
        parts = specifier[6:-3].split('/')
        

        result = tools
        for part in parts:
            if part not in result.__dict__:
                raise ValueError(specifier)
            result = tools.__dict__[part]

    use('tools/base.py')
    
    
    
    ##tools = use('client_code/tools/__init__.py')
    ##print("tools:", tools)

    
    ##Base = use('client_code/tools/base.py').Base
    ##Base = tools.Base

    print("Base:", Base)

    ##tools = import_from_path('tools', f'{Path.cwd().parent}/development/client_code/tools/__init__.py')
    ##print("tools:", tools)

    ##mini_dict = import_from_path('mini_dict', f'{Path.cwd().parent}/development/client_code/tools/mini_dict.py')
    ##print("mini_dict:", mini_dict)

    ##MiniDict = use('mini_dict', f'{Path.cwd().parent}/development/client_code/tools/mini_dict.py').MiniDict
    ##MiniDict = use('client_code/tools/mini_dict.py').MiniDict
    ##MiniDict = use('client_code/tools/mini_dict.py').MiniDict

    
        
    

    ##

    ##sys.path.insert(0, f'{Path.cwd().parent}/development/client_code')
    ##from tools import MiniDict
    ##tools = __import__('tools')
    ##print("tools:", tools)

    ##mini_dict = getattr(tools, 'mini_dict')
    ##mini_dict = tools.__dict__.get('mini_dict')
    ##print("mini_dict:", mini_dict)

    ##MiniDict = tools.__dict__.get('MiniDict')




    ##MiniDict = getattr(tools, 'MiniDict')

    print("MiniDict:", MiniDict)




    ##sys.path.pop(0)

    test(MiniDict)
