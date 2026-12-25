def main(use, *args, **kwargs):

    from importlib import import_module
    from types import ModuleType
    import uuid
    from anvil import app
    from anvil.tables import app_tables as tables
    from anvil.server import call, get_session_id
    from tools import Base
    from utils import meta

    # Enrich meta
    meta._(
        instance=uuid.uuid4().hex,
        session=get_session_id(),
    )

    if meta.PROD:

        def log(*args, **kwargs) -> None:
            """Does nothing."""

    else:

        class log(Base):
            def __call__(self, *args, **kwargs) -> None | bool:
                if self["connected"] is False:
                    return
                if self["connected"] is True:
                    return call("_log", *args, **kwargs)
                try:
                    result = call("_log", *args, **kwargs)
                    self._(connected=True)
                    return result
                except:
                    self._(connected=False)

        log = log()

    def module(*args, **kwargs) -> ModuleType:
        """Returns module from path."""
        path = next(
            (v for i, v in enumerate(args) if not i and isinstance(v, str)), None
        )
        if path:
            if path.endswith(".py"):
                path = path[:-3]
            name = path.replace("/", ".")
            return import_module(f"{app.package_name}.{name}")
        return import_module(app.package_name)

    class use(Base):
        def __init__(self, **kwargs):
            self._(**kwargs)(_cache={})

        def __call__(self, *args, **kwargs):
            """Returns pseudo-module."""
            path = next(
                (v for i, v in enumerate(args) if not i and isinstance(v, str)), None
            )
            if path:
                if path.endswith(".py"):
                    if path in self._cache:
                        result = self._cache[path]
                    else:
                        if meta.PROD:
                            result = module(path).main(self)
                        else:
                            space = {}
                            dev = tables.config.get(key="server")["dev"]
                            if dev:
                                try:
                                    text = call("_server", path)
                                    if isinstance(text, str):
                                        exec(text, space)
                                        space.update(dev=dev)
                                except:
                                    pass
                            result = space.pop("main", module(path).main)(self, **space)
                            self._cache[path] = result
                    return result
                return module(path)

    use = use(meta=meta)
    return use
