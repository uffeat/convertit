def main(use, *args, **kwargs):
    from base64 import b64decode, b64encode
    from datetime import datetime, timezone
    from importlib import import_module
    import json
    import pathlib
    from mimetypes import guess_type
    import traceback

    from jinja2 import Template
    from anvil import BlobMedia, Media, URLMedia, app, is_server_side
    from anvil.server import (
        HttpResponse,
        FormResponse,
        call,
        callable as server_function,
        context,
        request,
        route,
        session,
        get_app_origin,
    )

  

    log = import_module(f"{app.package_name}.server.log").log

    tools = import_module(f"{app.package_name}.tools")

    Base = tools.Base

    log('server/router.py')##

    ##log("Initializing server with meta:", repr(meta))  ##
    ##log("context.type:", context.type)  ##
    ##log("context.client.type:", context.client.type)  ##

    UTF_8 = "utf-8"

    class Router(Base):
        def __init__(self, **kwargs):
            """."""

        def __call__(self, *args, **kwargs):
            path, query = self.parse(kwargs)

            log("router parsed path:", path)  ##
            log("router parsed query:", query)  ##

            ##
            query.update(meta=dict(use.meta))
            ##

            result = FormResponse("client", path=path, query=query)

            return result

        @staticmethod
        def is_part(key: str) -> bool | None:
            if key.startswith("_") and key.endswith("_") and len(key) > 2:
                return key[1:-1].isnumeric()

        def parse(self, kwargs: dict) -> tuple[str, dict]:
            parts = [v for k, v in kwargs.items() if self.is_part(k)]

            specifier = "/".join(parts)

            query = {k: v for k, v in kwargs.items() if not self.is_part(k)}
            return specifier, query

        def setup(self, depth=5):
            route("/")(self)
            for i in range(depth):
                signature = "".join([f"/:_{j}_" for j in range(i + 1)])
                route(signature)(self)
            return self

    router = Router()
    router.setup()
    return router
