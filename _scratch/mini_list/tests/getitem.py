"""Tests __getitem__ for in-range index."""

def main(
    MiniList: list = None, log: callable=(lambda *a, **k: None), **kwargs
) -> dict[bool, str]:
    data = MiniList(10, 20, 30)
    actual = data[0]
    expected = 10
    ok: bool = actual == expected
    message: str = "Correct reassignment to index 0" if ok else f'Incorrect reassignment to index 0'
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

