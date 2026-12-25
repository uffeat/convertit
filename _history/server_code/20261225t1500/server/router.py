def main(use, *args, **kwargs):
    from anvil import BlobMedia, Media, URLMedia, app
    from anvil.server import (
        HttpResponse,
        FormResponse,
        call,
        context,
        request,
        route,
        session,
    )

    log = use("utils").log
    Base = use("tools").Base

    UTF_8 = "utf-8"

    dev = kwargs.get("dev")

    class Router(Base):
        def __init__(self, *args, **kwargs):
            """."""

        def __call__(self, *args, **kwargs):
            path, query = self.parse(kwargs)
            ##log("router parsed path:", path)  ##
            ##log("router parsed query:", query)  ##
            messages = dict()
            if dev:
                messages.update(dev=dev)
            result = FormResponse(
                "client",
                messages=messages,
                meta=dict(instance=use.meta.instance, session=use.meta.session),
                path=path,
                query=query,
            )
            return result

        @staticmethod
        def is_part(key: str) -> bool | None:
            if key.startswith("_") and key.endswith("_") and len(key) > 2:
                return key[1:-1].isnumeric()

        def parse(self, kwargs: dict) -> tuple[str, dict]:
            # XXX TODO Build parts and query in a single kwargs.items() loop
            parts = [v for k, v in kwargs.items() if self.is_part(k)]
            path = "/".join(parts)
            # XXX TODO interpret query
            query = {k: v for k, v in kwargs.items() if not self.is_part(k)}
            return path, query

        def setup(self, depth=5):
            route("/")(self)
            for i in range(depth):
                signature = "".join([f"/:_{j}_" for j in range(i + 1)])
                route(signature)(self)
            return self

    router = Router().setup()
    return router
