class Test:

    def __init__(self, tests:dict=None, **kwargs):
        self._.update(results = {}, tests=tests, kwargs=kwargs)

    @property
    def _(self) -> dict:
        return self.__dict__.setdefault("__", {})

    def __getattr__(self, key: str):
        return self._.get(key)

    def __call__(self, *args, **kwargs):
        """."""
        
        for name, module in self._.get('tests', {}).items():
            result = module.main(**self._.get('kwargs', {}))
            if (
                isinstance(result, tuple)
                and len(result)== 2
                and isinstance(result[0], bool)
                and isinstance(result[1], str)
            ):
                self._.get('results', {}).update(
                    {
                        name: dict(
                            ok=result[0],
                            message=result[1],
                            name=name,
                            description=module.__doc__,
                        )
                    }
                )
            else:
                print(f"{module.__doc__ or name} ignored due to invalid result format:", result)
        return self

    def errors(self, *args, **kwargs):
        """."""
        return tuple([k for k, v in self._.get('results', {}).items() if not v.get("ok")])

    def report(self, *args, **kwargs):
        """."""
        return self._.get('results', {})
        




if __name__ == "__main__":

    from importlib import import_module
    from pathlib import Path
   

    from mini_list import MiniList

    tests = {k: import_module(f"tests.{k}") for k in [p.stem for p in (Path(__file__).resolve().parent / "tests").glob("*.py") if not p.stem.startswith('__') and p.is_file()]}
    
    test = Test(tests=tests, MiniList=MiniList)

    test()
    


    print("report:", test.report())  ##

    
    print("errors:", test.errors())  ##
