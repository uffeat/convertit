def main(*args, **kwargs):
    from importlib import import_module
    import uuid
    from anvil import app
    from anvil.server import call, get_session_id

    log = import_module(f"{app.package_name}.server.log").log

    meta = import_module(f"{app.package_name}.utils.meta").meta
    meta._(
        uid=uuid.uuid4().hex,
        session=get_session_id(),
        TEST=kwargs.get("TEST"),
        foo=42,
    )

    Base = import_module(f"{app.package_name}.tools.base").Base

    ##package = import_module(meta.name)
    ##log('dir(package):', dir(package))##
    ##log('package.__dict__:', str(package.__dict__))##
    ##log('package.__spec__:', str(package.__spec__))##

    class Use(Base):
        def __init__(self, **kwargs):
            self._(**kwargs)(_cache={})

        def __call__(self, specifier: str, **kwargs):
            """."""
            if specifier in self._cache:
                ##log(f"Using cached result for '{specifier}'.")  ##
                parcel = self._cache[specifier]
            else:
                parcel = {}
                import_specifier = specifier[:-3].replace("/", ".")

                log("import_specifier:", import_specifier)  ##

                if self.meta.PROD:
                    main = import_module(f"{app.package_name}.{import_specifier}").main
                else:

                    try:
                        ...
                        ##exec(call("_server", specifier), parcel)
                        
                    except:
                        pass
                        

                    main = parcel.pop("main", import_module(f"{app.package_name}.{import_specifier}").main)

                
                
                parcel.update(value=main(self))
                self._cache[specifier] = parcel

            return parcel.get("value")

        def add(self, key, value):
            """."""

    use = Use(meta=meta)

    use("server/router.py")
    return use
