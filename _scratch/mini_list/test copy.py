def Test(*args, **kwargs):
    from importlib import import_module
    from pathlib import Path
    import sys
    from mini_list import MiniList

    insertion = f"{Path.cwd()}/test/test"
    sys.path.insert(0, insertion)
    Test = import_module("test").Test
    while insertion in sys.path:
        sys.path.remove(insertion)
    return Test(
        __file__,
        MiniList=MiniList,
    )





if __name__ == "__main__":

    test = Test()

    test().save()

    ##print(test._results)  ##

    print("ok:", test.ok())  ##
    print("summary:", test.summary())  ##
    print("report:", test.report())  ##
    print("errors:", test.errors())  ##
