"""Tests predicate pop for multiple indices."""

def main(
    MiniList: list = None, log: callable=(lambda *a, **k: None), **kwargs
) -> tuple[bool, str]:
    data: list = MiniList(10, 20, 30)

    data = MiniList(10, 20, 30)
    popped = data.pop(lambda i, v: v > 10, all=True)
    actual = popped, data
    expected = ([20, 30], [10])
    ok: bool = actual == expected
    message: str = "success" if ok else "failure"
    return ok, message
    
    

if __name__ == "__main__":
    from importlib import import_module
    from pathlib import Path
    import sys

    
    sys.path.insert(0, f"{Path.cwd()}")
    MiniList = import_module('_scratch.mini_list.mini_list').MiniList
    sys.path.pop(0)

    ok, message = main(MiniList, log=print)
    
    print("ok:", ok)

    

