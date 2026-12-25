def main():
    """."""
    


if __name__ == "__main__":
    from importlib import import_module
    from pathlib import Path
    import sys
    from types import ModuleType

    def run():
        """."""

        container = Path.cwd().parent
        print(f'container: {container}')

        


        parent = (Path.cwd().parent / 'development').resolve()
        insertion = f"{parent}"
        sys.path.insert(0, insertion)

        print('sys.path:', sys.path)

        development = import_module(f"development")


        return

        

        tools = import_module(f"{parent.stem}.tools")

        print('tools:', tools)

        

    run()



    
    

    

    ##from tools import MiniDict
    ##print('MiniDict:', MiniDict)