def main(*args, **kwargs):
    from datetime import datetime, timezone
    from anvil.tables import app_tables as tables
    from anvil.server import call
    

    from tools import Base
    from utils import meta

   

    if meta.PROD:

        def log(*args, **kwargs):
            """."""

    else:

        class log(Base):
            def __init__(self):
                self._(
                    messages=[], _row=tables.log.add_row(created=datetime.now(timezone.utc))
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

   
    return log
