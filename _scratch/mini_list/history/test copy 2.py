class Test:

    

    def __init__(self, **tests):
        self._.update(results = {}, tests=tests)

    @property
    def _(self) -> dict:
        return self.__dict__.setdefault("__", {})

    def __getattr__(self, key: str):
        return self._.get(key)

    def __call__(self, *args, **kwargs):
        """."""
        




if __name__ == "__main__":

    from importlib import import_module
    from pathlib import Path
    from types import ModuleType

    from mini_list import MiniList

    tests = {k: import_module(f"tests.{k}") for k in [p.stem for p in (Path(__file__).resolve().parent / "tests").glob("*.py") if not p.stem.startswith('__') and p.is_file()]}
    

    report = {}

    for name, module in tests.items():


    
        result = module.main(MiniList=MiniList)
        if (
            isinstance(result, tuple)
            and len(result)== 2
            and isinstance(result[0], bool)
            and isinstance(result[1], str)
        ):

            

            report.update(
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


    ##print("report:", report)  ##

    failues = [n for n, r in report.items() if not r.get("ok")]
    print("failues:", failues)  ##
