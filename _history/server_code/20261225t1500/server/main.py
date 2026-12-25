from anvil.tables import app_tables as tables
from anvil.server import call, callable as server_function
from tools import Base
from utils import log, meta
from .tools import module

if meta.PROD:
    pass
else:

    @server_function
    def _server(*args, **kwargs) -> None:
        """Local overload target."""
        # HACK Prevents errors re call to unregistered server function


class use(Base):
    def __init__(self, *args, **kwargs):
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
                        try:
                            text = call("_server", path, caller=__name__)
                            if isinstance(text, str):
                                exec(text, space)
                                space.update(dev=True)
                                log(f"Using uncommitted code for {path}")  ##
                        except:
                            log(f"Using committed code for {path}")  ##

                        result = space.pop("main", module(path).main)(self, **space)
                        self._cache[path] = result
                return result
            return module(path)


use = use(meta=meta)


use("server/router.py")
