from datetime import datetime, timezone
from importlib import import_module
import json
from pathlib import Path
from types import ModuleType

from mini_list import MiniList

UTF_8 = "utf-8"


class Test:

    KEYS = ("ok", "message", "description")

    def __init__(self, *args, **kwargs):

        self._.update(
            _args=args[1:] if args else args,
            _kwargs=kwargs,
            _meta={},
            _results={},
            _tests=args[0] if args else {},
        )

    @property
    def _(self) -> dict:
        return self.__dict__.setdefault("__", {})

    def __getattr__(self, key: str):
        return self._.get(key)

    def __call__(self, *args, **kwargs) -> "Test":
        """Runs tests."""

        self._results.clear()
        for name, module in self._tests.items():
            try:
                result = module.main(*self._args, **self._kwargs)
                description = module.__doc__
            except Exception as error:
                # Catch unanticipated error in test
                print(f"Error in {name}: {error}")

                if kwargs.get('strict', True):
                    raise error
                self._results[name] = (None, str(error), description)
            else:
                if result is None:
                    self._results[name] = (None, "", description)
                    continue

                if not isinstance(result, (list, tuple)):
                    raise TypeError(f"{name} returns {type(result).__name__}")

                if len(result) != 2:
                    raise TypeError(f"{name} returns {len(result)} items.")

                ok, message = result

                if not isinstance(ok, bool):
                    raise TypeError(f"{name} returns ok of type {type(ok).__name__}")

                if not isinstance(message, str):
                    raise TypeError(f"{name} returns message of type {type(message).__name__}")

                self._results[name] = (ok, message, description)

        self._meta.update(
            timestamp=datetime.now(timezone.utc).isoformat(),
        )

        return self

    def errors(self, *args, **kwargs) -> tuple[str]:
        """Returns names of failed tests."""
        return tuple([k for k, v in self._results.items() if not v[0]])

    
    def summary(self, *args, **kwargs) -> dict:
        """."""
        results = [v[0] for v in self._results.values()]
        return dict(
            total=len(results),
            passed = results.count(True),
            errors = results.count(False),
            unrun = results.count(None),

        )
    
    def ok(self, *args, **kwargs) -> bool | None:
        """."""
        if self._results: 
            strict = kwargs.get('strict', False)
            results = [v[0] for v in self._results.values() if strict or isinstance(v[0], bool)]
            return results.count(True) == len(results)
        

    def report(self, *args, **kwargs) -> dict:
        """Returns test records."""
        return dict(results={})

        return {
            k: {K: v[i] for i, K in enumerate(self.KEYS)}
            for k, v in self._results.items()
        }

    def save(self, *args, **kwargs) -> "Test":
        """."""
        if self._results:
            content = dict(
                meta=dict(
                    **self._meta,
                ),
                results=self._results,
            )
            text = json.dumps(content)
            Path(__file__).with_name("tests.json").write_text(text, encoding=UTF_8)
        return self


test = Test(
    {
        k: import_module(f"tests.{k}")
        for k in [
            p.stem
            for p in (Path(__file__).resolve().parent / "tests").glob("*.py")
            if not p.stem.startswith("__") and p.is_file()
        ]
    },
    MiniList=MiniList,
)


if __name__ == "__main__":

    test()

    ##print(test._results)  ##

    print("ok:", test.ok())  ##

    test.save()

    ##print("report:", test.report())  ##

    ##print("errors:", test.errors())  ##
