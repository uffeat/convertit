def main(*args, log=None, meta=None, module: callable=None, tools=None, transpile: callable=None, **kwargs):
    from importlib import import_module
    from pathlib import Path
    import sys
    from types import ModuleType
    from anvil import app

    log('HERE')##



    ##package = import_module(meta.name)
    ##log('dir(package):', dir(package))##
    ##log('package.__dict__:', str(package.__dict__))##
    ##log('package.__spec__:', str(package.__spec__))##
    

    def get_main(specifier: str, *members) -> callable:
        """."""
        module = import_module(f"{meta.name}.server.server.{specifier}")
        return getattr(module, 'main', lambda *args, **kwargs: None)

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
                    try:

                        def main(specifier: str, **locals):
                            from anvil.server import call

                            text = call("_server", f"server/{specifier}")
                            exec(text, {}, locals)
                            return locals["main"]

                        main = main(specifier)

                        ##log(f"Using uncommitted version of '{specifier}'.")  ##

                    except:
                        main = get_main(specifier)

                result = main(self)
                ##log(f"Caching result for '{specifier}'.")  ##
                self._cache[specifier] = result
            return result

        def add(self, key, value):
            """."""

    use = Use(log=log, meta=meta, tools=tools)
    return use
