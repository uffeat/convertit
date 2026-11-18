def test(MiniDict):
    """."""
    data = MiniDict(foo=8)
    print("data:", data)


if __name__ == "__main__":

    from importlib import import_module
    from pathlib import Path
    import sys
    from types import ModuleType

    class Use:
        def __init__(self, name):
            insertion = f"{Path.cwd().parent}/development/client_code"
            [sys.path.pop(i) for i, v in enumerate(insertion) if v == insertion]
            sys.path.insert(0, insertion)
            self.__dict__.update(_=dict(parent=import_module(name)))
            sys.path.pop(0)

        def __call__(self, specifier: str) -> ModuleType:
            parent = self._["parent"]
            for part in specifier[
                slice(None, -3 if specifier.endswith(".py") else None)
            ].split("/")[1:]:
                parent = parent.__dict__.get(part, {})
            return parent

    use = Use("tools")

    Base = use("tools/base.py").Base
    print("Base:", Base)

    MiniDict = use("tools/mini_dict.py").MiniDict
    print("MiniDict:", MiniDict)

    test(MiniDict)
