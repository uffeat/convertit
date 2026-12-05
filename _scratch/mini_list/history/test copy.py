class Test:

    results = {}

    def __init__(self):
        self._.update(tests=42)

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

    

    report = {}

   
        

    names = [p.stem for p in (Path(__file__).resolve().parent / "tests").glob("*.py") if not p.stem.startswith('__') and p.is_file()]
    ##print("names:", names)##
    for name in names:
        module = import_module(f"tests.{name}")
        ##print("module:", module)##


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
            print(f"Invalid result format for {name}:", result)


    ##print("report:", report)  ##

    failues = [n for n, r in report.items() if not r.get("ok")]
    print("failues:", failues)  ##
