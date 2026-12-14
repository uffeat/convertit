def main(*args, **kwargs):
    from datetime import datetime, timezone
    from importlib import import_module
    from pathlib import Path
    import sys
    from types import ModuleType
    from anvil import app
    from anvil.tables import app_tables as db, Row
    from anvil.server import call, get_app_origin, get_session_id
    import tools
    import utils

    def meta():
        meta = utils.meta
        meta._(session=get_session_id())
        return meta

    meta = meta()

    def dev():
        if not meta.PROD:
            try:
                return call("_dev")
            except:
                pass

    dev = dev() or False

    if meta.PROD:

        def log(*args, **kwargs):
            """."""

    else:

        class log(tools.Base):
            def __init__(self):
                self._(
                    messages=[], _row=db.log.add_row(created=datetime.now(timezone.utc))
                )

            def __call__(self, *args, **kwargs):
                """."""

                try:
                    return call("_log", *args, **kwargs)
                except:
                    pass

                return self

            def save(self, *args, **kwargs):
                """."""
                if args:
                    try:
                        self._row.update(text=" ".join([str(v) for v in args]))
                    except:
                        pass
                if kwargs:
                    try:
                        self._row.update(simple=kwargs)
                    except:
                        pass

                return self

            def print(self, *args, **kwargs):
                try:
                    print(*args)
                except:
                    pass
                return self

        log = log()

        log('HERE')##

    ##package = import_module(meta.name)
    ##log('dir(package):', dir(package))##
    ##log('package.__dict__:', str(package.__dict__))##
    ##log('package.__spec__:', str(package.__spec__))##

    class Py:
        def __init__(self, owner):
            """."""
            self._(cache={}, owner=owner)
        
        def __call__(self, specifier: str):
            """."""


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
        mod = import_module(f"{app.package_name}.{specifier}")
        return getattr(mod, "main", lambda *args, **kwargs: None)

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

    use = Use(log=log, meta=meta, tools=tools)
    return use
