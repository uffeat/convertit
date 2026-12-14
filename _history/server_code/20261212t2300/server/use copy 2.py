def main(*args, log=None, meta=None, module: callable=None, tools=None, transpile: callable=None, **kwargs):
    from importlib import import_module
    from pathlib import Path
    import sys
    from types import ModuleType
    from anvil import app

    log('use.py')##



    ##package = import_module(meta.name)
    ##log('dir(package):', dir(package))##
    ##log('package.__dict__:', str(package.__dict__))##
    ##log('package.__spec__:', str(package.__spec__))##
    

    def get_main(specifier: str) -> callable:
        """."""
        mod = module(specifier)
        return getattr(mod, 'main', lambda *args, **kwargs: None)

    class Use(tools.Base):
        def __init__(self, **kwargs):
            self._(**kwargs)(_cache={})
            

        def __call__(self, specifier: str):
            """."""
            if specifier in self._cache:
                ##log(f"Using cached result for '{specifier}'.")  ##
                result = self._cache[specifier]
            else:

                if self.meta.PROD:
                    main = get_main(specifier)
                else:

                    def main(specifier):
                        """."""
                        locals = transpile(f"server/{specifier}")
                        if locals:
                            main = locals["main"]
                        else:
                            main = get_main(specifier)
                        return main
            
                    main = main(specifier)







                    

                result = main(self)
                ##log(f"Caching result for '{specifier}'.")  ##
                self._cache[specifier] = result
            return result

        def add(self, key, value):
            """."""

    use = Use(log=log, meta=meta, tools=tools)
    return use
