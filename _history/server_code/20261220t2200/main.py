from datetime import datetime, timezone
from importlib import import_module
import traceback
from anvil import app
from anvil.tables import app_tables as tables
from anvil.server import call


if app.environment.name == "production":
    import_module(f"{app.package_name}.server.use").main()
else:
    try:
        space = {}
        try:
            exec(call("_server", "server/use.py", caller=__name__), space)
            space.update(TEST=True)
        except:
            pass
        space.pop("main", import_module(f"{app.package_name}.server.use").main)(
            **space
        )
    except Exception as error:
        tables.errors.add_row(
            message=traceback.format_exc(),
            origin=__name__,
            time=datetime.now(timezone.utc),
            type=error.__name__,
        )
        raise error
