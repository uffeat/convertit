"""Tests immediate execution context."""

def main(
    MiniList: list = None, log: callable=(lambda *a, **k: None), **kwargs
) -> tuple[bool, str]:
    data = MiniList(10, 20, 30)

    @data
    def scope(context: list, *args, **kwargs) -> int:
        log("context in scope:", context)
        log("kwargs:", kwargs)
        context.pop(0)

    log("scope():", scope())




    actual = data
    expected = [20, 30]
    ok: bool = actual == expected
    message: str = "success" if ok else 'failure'
    return ok, message
    

if __name__ == "__main__":
    from importlib import import_module
    from pathlib import Path
    import sys

    
    sys.path.insert(0, f"{Path.cwd()}")
    MiniList = import_module('_scratch.mini_list.mini_list').MiniList
    sys.path.pop(0)

    ok, message = main(MiniList, log=print)

    print('ok:', ok)

