from datetime import datetime, timezone
import json
from pathlib import Path
from types import ModuleType

UTF_8 = "utf-8"


class Test:

    KEYS = ("ok", "message", "description")

    def __init__(self, *args, **kwargs):

        self._.update(
            _args=args[1:] if args else args,
            _kwargs=kwargs,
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

        for name, module in self._tests.items():
            try:
                result = module.main(*self._args, **self._kwargs)
            except Exception as error:
                # Catch unanticipated errors in test function
                print(f"Error in {name}: {error}")
            else:
                # Ignore draft tests
                if result:
                    self._results.update(
                        {
                            name: (
                                result[0],
                                result[1],
                                module.__doc__ or module.main.__doc__ or name,
                            )
                        }
                    )
                else:
                    print(f"{name} ignored.")

        return self

    def errors(self, *args, **kwargs) -> tuple:
        """Returns names of failed tests."""
        return tuple([k for k, v in self._results.items() if not v[0]])

    def report(self, *args, **kwargs) -> dict:
        """Returns test records."""
        return {
            k: {K: v[i] for i, K in enumerate(self.KEYS)}
            for k, v in self._results.items()
        }

    def save(self, *args, **kwargs):
        """."""
        if self._results:

            content = dict(
                schema=dict(name=dict(ok=[True, False], message="", description="")),
                data=self._results,
            )

            text = json.dumps(content)

            Path(__file__).with_name("tests.json").write_text(text, encoding=UTF_8)

        return self


if __name__ == "__main__":

    from importlib import import_module
    from mini_list import MiniList

    tests = {
        k: import_module(f"tests.{k}")
        for k in [
            p.stem
            for p in (Path(__file__).resolve().parent / "tests").glob("*.py")
            if not p.stem.startswith("__") and p.is_file()
        ]
    }

    test = Test(tests, MiniList=MiniList)

    test()

    test.save()

    print("report:", test.report())  ##

    print("errors:", test.errors())  ##
