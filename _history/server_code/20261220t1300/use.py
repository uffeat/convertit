def main(*args, **kwargs):
    from datetime import datetime, timezone
    from importlib import import_module
    from pathlib import Path
    import sys
    from types import ModuleType
    import uuid
    from anvil import app
    from anvil.tables import app_tables as db, Row
    from anvil.server import call, get_app_origin, get_session_id


    
    meta = import_module(f"{app.package_name}.utils.meta").meta
    meta._(
        uid=uuid.uuid4().hex,
        session=get_session_id(),
        TEST=kwargs.get("TEST"),
    )

    Base = import_module(f"{app.package_name}.tools.base").Base
    log = import_module(f"{app.package_name}.server.log").log

   

    ##package = import_module(meta.name)
    ##log('dir(package):', dir(package))##
    ##log('package.__dict__:', str(package.__dict__))##
    ##log('package.__spec__:', str(package.__spec__))##

    def transpile(specifier: str, **space) -> dict:
        try:
            text = call("_server", specifier)
            exec(text, space)
        except:
            pass
        return space

    def get_main(specifier: str) -> callable:
        """."""
        specifier = specifier[:-3]
        mod = import_module(f"{app.package_name}.server.{specifier}")
        return getattr(mod, "main", lambda *args, **kwargs: None)

    class Use(Base):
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
                        locals = transpile(f"{specifier}")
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

    use = Use(meta=meta)
    use("server/router.py")
    return use
