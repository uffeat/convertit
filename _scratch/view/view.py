class View:

    def __init__(self, *args, **kwargs):
        self.__dict__.update(__={k: v for k, v in kwargs.items() if v is not None})

    @property
    def _(self) -> dict:
        return self.__dict__["__"]

    def __bool__(self) -> bool:
        return bool(self._)

    def __contains__(self, key: str) -> bool:
        return key in self._

    def __getattr__(self, key: str):
        return self._.get(key)

    def __getitem__(self, key):
        if isinstance(key, str):
            return self._.get(key)
        if isinstance(key, int):
            return (
                list(self._.values())[key] if (-len(self) <= key < len(self)) else None
            )
        if isinstance(key, slice):
            if all(
                [
                    v is None or isinstance(v, int)
                    for v in [getattr(key, k) for k in ["start", "stop", "step"]]
                ]
            ):
                return list(self._.values())[key]

    def __iter__(self):
        return iter(self._)

    def __len__(self) -> int:
        return len(self._)

    def __repr__(self) -> str:
        return str(self._)

    def get(self, key, default=None):
        return self._.get(key, default)

    def items(self, *args, **kwargs):
        return self._.items()

    def keys(self, *args, **kwargs):
        if args or kwargs:
            index = kwargs.get(
                "index",
                next(
                    iter(args),
                    None,
                ),
            )
            if isinstance(index, int) and (-len(self) <= index < len(self)):
                return list(self._.keys())[index]
        else:
            return self._.keys()

    def values(self, *args, **kwargs):
        return self._.values()


view = View(foo=42, bar=8, ding="DING")

print("view:", view)

print("view[0]:", view[0])
print("view.keys(0):", view.keys(0))
print("view.keys(10):", view.keys(10))
print("view.keys(index=1):", view.keys(index=1))

print("view[1:-1]:", view[1:-1])
