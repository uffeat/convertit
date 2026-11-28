def main(use, *args, **kwargs):
    """."""

    class MiniList(list):
        def __init__(self, *args, **kwargs):
            self.append(*args, **kwargs)

        def __getitem__(self, index):
            """Returns value by index (without IndexError risk) or sliced section."""
            if isinstance(index, int):
                if -len(self) <= index < len(self):
                    return list.__getitem__(self, index)
                # Implicit None-return instead of IndexError
            if isinstance(index, slice):
                if all(
                    [
                        v is None or isinstance(v, int)
                        for v in [getattr(index, k) for k in ["start", "stop", "step"]]
                    ]
                ):
                    return list.__getitem__(self, index)

        def __setitem__(self, index, value):
            list.insert(self, index, value)

        def append(self, *args, **kwargs) -> "MiniList":
            for value in args:
                if value is not None:
                    list.append(self, value)
            return self

        def copy(self, *args, **kwargs) -> "MiniList":
            return self.__class__(list.copy(self))

        def dict(self, *args, **kwargs) -> dict:
            """Returns dict representation."""
            return {i: v for i, v in enumerate(self)}

        def extend(self, *args, **kwargs) -> "MiniList":
            for value in args:
                list.extend(self, value)
            return self

        def extract(self, *args, **kwargs):
            """Extracts and returns first value that satisfies predicate."""
            
            predicates = [v for v in args if callable(v)]
            default = next(
                (
                    v
                    for i, v in enumerate(args)
                    if i == len(args) - 1 and not callable(v)
                ),
                None,
            )
            if predicates:
                return next(
                    iter(
                        [
                            list.pop(self, i)
                            for i, v in enumerate(self)
                            if all([p(i, v) for p in predicates])
                        ]
                    ),
                    default,
                )

        def get(self, *args, **kwargs):
            """Returns value by index without IndexError risk (mimics dict.get)."""
            args = iter(args)
            index, default = next(args, -1), next(args, None)
            return (
                list.__getitem__(self, index)
                if isinstance(index, int) and (-len(self) <= index < len(self))
                else default
            )

        def index(self, *args, **kwargs):
            value = kwargs.get('value', next((v for i, v in enumerate(args) if not i), True))
            start = kwargs.get('start', next((v for i, v in enumerate(args) if i==1 and isinstance(v, int)), None))
            stop = kwargs.get('stop', next((v for i, v in enumerate(args) if i==2 and isinstance(v, int)), None))
            if value in self[start:stop]:
                return list.index(self, value, start, stop)

            
           

        def insert(self, *args, **kwargs):
            """."""
            index = kwargs.get('index', next((v for i, v in enumerate(args) if not i and isinstance(v, int)), 0))
            value = kwargs.get('value', next((v for i, v in enumerate(args) if i ==1), True))
            if value is None:
                if value in self:
                    list.remove(self, value)
            else:
                list.insert(self, index, value)
            return self

        def items(self, *args, **kwargs) -> iter:
            """Returns index-value pairs."""
            return ((i, v) for i, v in enumerate(self))

        def keys(self, *args, **kwargs) -> iter:
            """Returns indices."""
            return (i for i, v in enumerate(self))

        def values(self, *args, **kwargs) -> iter:
            """Returns values."""
            return (v for v in self)

        def pop(self, *args, **kwargs):
            """Removes value by index without IndexError risk (mimics dict.pop)."""
            index = kwargs.get('index', next((v for i, v in enumerate(args) if not i and isinstance(v, int)), -1))
            default = kwargs.get('default', next((v for i, v in enumerate(args) if i ==1), None))
            return (
                list.pop(self, index)
                if (-len(self) <= index < len(self))
                else default
            )

        

        def remove(self, *args, **kwargs) -> "MiniList":
            """Removes values without ValueError risk."""
            for value in args:
                if value in self:
                    list.remove(self, value)
            return self

        

        

        

    return MiniList
