def test(MiniDict):
    """."""
    data = MiniDict(foo=8)
    print("data:", data)




if __name__ == "__main__":
    import pathlib, sys

    class SysPath(list):
        """."""
        def __init__(self):
            """."""
            for v in sys.path:
                self.append(v)

    sys.path = SysPath()


    

    sys.path.insert(0, str(pathlib.Path(__file__).parent.parent.parent.parent.resolve()))
    from use.mini_dict import MiniDict
    sys.path.pop(0)

    test(MiniDict)
