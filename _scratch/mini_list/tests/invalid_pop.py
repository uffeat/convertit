"""Tests pop for out-of-range index."""

def main(MiniList=None, log=lambda *args, **kwargs: None, **kwargs):
    data: list = MiniList(10, 20, 30)
    popped = data.pop(-10)
    
    actual = (popped, data)
    expected = (None, [10, 20, 30])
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

