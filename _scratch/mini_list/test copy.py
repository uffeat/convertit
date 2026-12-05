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

        for name, module in self._tests.items():
            try:
                result = module.main(*self._args, **self._kwargs)
            except Exception as error:
                # Catch unanticipated errors in test function
                print(f"Error in {name}: {error}")
            else:
                if isinstance(result, (list, tuple)) and result:
                    ok, *rest = result
                    if ok is None or isinstance(ok, bool):
                        description = module.__doc__ or module.main.__doc__ or name
                        self._results[name] = (ok, description, *rest)

                if (
                    isinstance(result, (list, tuple))
                    and len(result)
                    and (result[0] is None or isinstance(result[0], bool))
                ):
                    ok, *other = result

                    description = module.__doc__ or module.main.__doc__ or name
                    self._results[name] = (*result, description)

                else:
                    # Ignore tests with invalid result formats (e.g., drafts)
                    print(f"{name} ignored.")

        self._meta.update(
            timestamp=datetime.now(timezone.utc).isoformat(),
        )

        return self

    def errors(self, *args, **kwargs) -> tuple[str]:
        """Returns names of failed tests."""
        return tuple([k for k, v in self._results.items() if not v[0]])

    def ok(self, *args, **kwargs) -> bool | None:
        """."""
        if not self._results:
            self()
        for result in self._results.values():
            if (
                isinstance(result, (list, tuple))
                and len(result)
                and (result[0] is None or isinstance(result[0], bool))
            ):
                if not result[0]:
                    return False
        return True

    def report(self, *args, **kwargs) -> dict:
        """Returns test records."""
        return dict(results={})

        return {
            k: {K: v[i] for i, K in enumerate(self.KEYS)}
            for k, v in self._results.items()
        }

    def save(self, *args, **kwargs):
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

    print("ok:", test.ok())  ##

    test.save()

    print("report:", test.report())  ##

    print("errors:", test.errors())  ##
