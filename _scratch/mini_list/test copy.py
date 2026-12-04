class test:

    results = {}

    def __init__(self):

        owner = self

        class test:
            def __init__(self, expected, identity=False):
                self._.update(expected=expected, identity=identity)

            @property
            def _(self) -> dict:
                return self.__dict__.setdefault("__", {})

            def __getattr__(self, key: str):
                return self._.get(key)

            def __call__(self, target: callable):
                """."""
                signature = target.__doc__ or target.__name__

                def log(*args):
                    print(*[*args, f"(trace: {signature})"])

                actual = target(log=log)
                success = (
                    actual is self.expected
                    if self.identity
                    else actual == self.expected
                )

                result = dict(actual=actual, expected=self.expected)

                owner.results[signature] = dict(ok=success, **result)
                if success:
                    print(f"Success for '{signature}'.")
                else:
                    print(
                        f"Error in '{signature}': {', '.join([f'{k}: {v}' for k, v in result.items()])}"
                    )

                return self

        self._.update(test=test)

    @property
    def _(self) -> dict:
        return self.__dict__.setdefault("__", {})

    def __getattr__(self, key: str):
        return self._.get(key)

    def __call__(self, *args, **kwargs):
        return self.test(*args, **kwargs)


test = test()


if __name__ == "__main__":

    from mini_list import MiniList

    @test(None)
    def _(log: callable = None):
        """invalid __getitem__"""
        data = MiniList(10, 20, 30, None)
        log("data:", data)
        return data[10]

    @test([True, 10, 20, 30, 40, 50])
    def _(log):
        """__setitem__"""
        data = MiniList(10, 20, 30)
        data[3] = None
        data[4] = 40
        data[4] = 50
        data[-10] = True
        return data

    @test((30, [10, 20]))
    def _(log):
        """pop"""
        data = MiniList(10, 20, 30)
        popped = data.pop(-1)
        return popped, data

    @test((None, [10, 20, 30]))
    def _(log):
        """invalid pop"""
        data = MiniList(10, 20, 30)
        popped = data.pop(-10)
        return popped, data

    @test((30, [10, 20]))
    def _(log):
        """predicate pop"""
        data = MiniList(10, 20, 30)
        popped = data.pop(lambda i, v: v == 30)
        return popped, data

    @test(([20, 30], [10]))
    def _(log):
        """predicate pop all"""
        data = MiniList(10, 20, 30)
        popped = data.pop(lambda i, v: v > 10, all=True)
        return popped, data

    def _(log):
        """invalid pop"""
        data = MiniList(1, 2, 3)
        actual = data.pop(10, False)

        print("data.pop(10, False):", actual)
        print("data:", data)

        print("data.pop(lambda i, v: v=='b'):", data.pop(lambda i, v: v == "b"))
        print("data:", data)

    def _(log):
        """invalid pop"""
        data = MiniList(1, 2, 3)
        print("data.pop(-1):", data.pop(-1))
        print("data.pop(10, False):", data.pop(10, False))
        print("data:", data)

        print("data.pop(lambda i, v: v=='b'):", data.pop(lambda i, v: v == "b"))
        print("data:", data)

    def _(log):
        """execution context"""
        data = MiniList(1, 2, 3)

        @data
        def deferred_scope(context) -> int:
            print("context in deferred_scope:", context)
            return 42

        @data(foo=42)
        def immediate_scope(context: MiniList, *args, **kwargs):
            print("context in immediate_scope:", context)
            print("kwargs:", kwargs)

        print("immediate_scope:", immediate_scope)
        print("deferred_scope():", deferred_scope())

    print("results:", test.results)

    from pathlib import Path
    from types import ModuleType
    import tests


    report = {}

    

    for name, module in [
        (k, v) for k, v in tests.__dict__.items() if isinstance(v, ModuleType)
    ]:
        
        

        ok, message = module.main(MiniList=MiniList)
        result = dict(ok=ok, message=message, name=name, description=module.__doc__)
        report.update({name: result})

        

    print("report:", report)  ##

    failues = [n for n, r in report.items() if not r.get('ok')]
    print("failues:", failues)  ##
        

       