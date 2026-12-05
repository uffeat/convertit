from types import ModuleType

class Test:

    def __init__(self, *args, **kwargs):
        if args:
            tests, *args = args
            tests:dict[str, ModuleType] = tests
            self._.update(_tests=tests)
        self._.update(_args=args, _results ={}, _kwargs=kwargs)

    @property
    def _(self) -> dict:
        return self.__dict__.setdefault("__", {})

    def __getattr__(self, key: str):
        return self._.get(key)

    def __call__(self, *args, **kwargs) -> 'Test':
        """Runs tests."""
        if isinstance(self._tests, dict) and self._tests:
            for name, module in self._tests.items():
                try:
                    # Reasonably assume that 'module' is a module with a main function
                    result = module.main(*self._args, **self._kwargs)
                except Exception as error:
                    # Catch unanticipated error in test function
                    print(f"Error in {name}: {error}")
                else:
                    # Check test result format to accomodate draft tests
                    if (
                        isinstance(result, tuple)
                        and len(result)== 2
                        and isinstance(result[0], bool)
                        and isinstance(result[1], str)
                    ):
                        description = module.__doc__ or module.main.__doc__ or name
                        self._results.update(
                            {
                                name: dict(
                                    ok=result[0],
                                    message=result[1],
                                    description=description,
                                )
                            }
                        )
                    else:
                        print(f"{description} ignored due to invalid result format:", result)
            else:
                print('No tests.')
        return self

    def errors(self, *args, **kwargs) -> tuple:
        """Returns names of failed tests."""
        if isinstance(self._tests, dict):
            return tuple([k for k, v in self._results.items() if not v.get("ok")])
        return tuple()

    
        




if __name__ == "__main__":

    from importlib import import_module
    from pathlib import Path
   

    from mini_list import MiniList

    tests = {k: import_module(f"tests.{k}") for k in [p.stem for p in (Path(__file__).resolve().parent / "tests").glob("*.py") if not p.stem.startswith('__') and p.is_file()]}
    
    test = Test(tests, MiniList=MiniList)

    

    test()
    


    print("results:", test._.get('_results'))  ##

    
    print("errors:", test.errors())  ##
