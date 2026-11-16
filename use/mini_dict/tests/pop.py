def main(use, *args, **kwargs):
    """."""
    MiniDict = use('use/mini_dict/mini_dict.py')
    data = MiniDict(foo=42, bar=8)
    print("data:", data)
    data(bar=None)
    print("data:", data)





if __name__ == "__main__":
    import pathlib, sys

    sys.path.insert(0, str(pathlib.Path(__file__).parent.parent.parent.parent.resolve()))
    from test import use
    sys.path.pop(0)
    main(use)
