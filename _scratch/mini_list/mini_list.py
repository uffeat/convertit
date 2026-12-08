class MiniList(list):
    def __init__(self, *args, **kwargs):
        self.append(*args, **kwargs)

    def __call__(self, *args, **kwargs):
        """Decorates execution context with DataList instance passed."""
        target = kwargs.pop(
            "target",
            next((v for i, v in enumerate(args) if not i and callable(v)), None),
        )
        if target:

            def run():
                try:
                    result = target(self, *args, **kwargs)
                    return target if result is None else result
                except:
                    pass

            # NOTE Any no-None return annotation returns a deferred execution context
            return (
                run()
                if getattr(target, "__annotations__", {}).get("return") is None
                else run
            )

        # Enable param decorator
        return lambda target: self(*args, target=target, **kwargs)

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
        if value is not None:
            (list.__setitem__ if (-len(self) <= index < len(self)) else list.insert)(
                self, index, value
            )

    def append(self, *args, **kwargs) -> "MiniList":
        for value in args:
            if value is not None:
                list.append(self, value)
        if kwargs:
            list.append(self, kwargs)
        return self

    def copy(self, *args, **kwargs) -> "MiniList":
        return self.__class__(list.copy(self))

    def dict(self, *args, **kwargs) -> dict:
        """Returns dict representation."""
        return {i: v for i, v in enumerate(self)}

    def extend(self, *args, **kwargs) -> "MiniList":
        for value in args:
            if isinstance(value, (dict, list, tuple)):
                list.extend(self, value)
            else:
                list.extend(self, list(value))
                try:
                    list.extend(self, list(value))
                except:
                    pass
        if kwargs:
            list.append(self, kwargs)
        return self

    def get(self, *args, **kwargs):
        """Returns value by index without IndexError risk (mimics dict.get)."""
        index = kwargs.get(
            "index",
            next((v for i, v in enumerate(args) if not i and isinstance(v, int)), -1),
        )

        return (
            list.__getitem__(self, index)
            if (-len(self) <= index < len(self))
            else kwargs.get("default", next((v for i, v in enumerate(args) if i), None))
        )

    def index(self, *args, **kwargs):
        value = kwargs.get(
            "value", next((v for i, v in enumerate(args) if not i), True)
        )
        start = kwargs.get(
            "start",
            next(
                (v for i, v in enumerate(args) if i == 1 and isinstance(v, int)), None
            ),
        )
        stop = kwargs.get(
            "stop",
            next(
                (v for i, v in enumerate(args) if i == 2 and isinstance(v, int)), None
            ),
        )
        if value in self[start:stop]:
            return list.index(self, value, start, stop)

    def insert(self, *args, **kwargs):
        """."""
        index = kwargs.get(
            "index",
            next((v for i, v in enumerate(args) if not i and isinstance(v, int)), 0),
        )
        value = kwargs.get("value", next((v for i, v in enumerate(args) if i), True))
        if value is None:
            if -len(self) <= index < len(self):
                list.pop(self, index)
        else:
            list.insert(self, index, value)
        return self

    def items(self, *args, **kwargs) -> iter:
        """Returns index-value pairs."""
        return ((i, v) for i, v in enumerate(self))

    def keys(self, *args, **kwargs) -> iter:
        """Returns indices."""
        return (i for i, v in enumerate(self))

    def pop(self, *args, **kwargs):
        """Removes value by index or predicate without IndexError risk and with optional default."""
        index = kwargs.get(
            "index",
            next((v for i, v in enumerate(args) if not i and isinstance(v, int)), None),
        )
        if index is None:
            predicate = kwargs.get(
                "predicate",
                next((v for i, v in enumerate(args) if not i and callable(v)), None),
            )
            if predicate:
                # Do predicate-based pop
                if kwargs.get("all"):
                    result = []
                    for index, value in enumerate(self):
                        if predicate(index, value):
                            list.__setitem__(self, index, None)
                            result.append(value)
                    while None in self:
                        list.remove(self, None)

                    return result

                for index, value in enumerate(self):
                    try:
                        if predicate(index, value):
                            return list.pop(self, index)
                    except:
                        pass
                return kwargs.get(
                    "default", next((v for i, v in enumerate(args) if i), None)
                )
            # Set default index
            index = -1
        # Do classic pop, but with index guard rails
        return (
            list.pop(self, index)
            if (-len(self) <= index < len(self))
            else kwargs.get("default", next((v for i, v in enumerate(args) if i), None))
        )

    def values(self, *args, **kwargs) -> iter:
        """Returns values."""
        return (v for v in self)

    def remove(self, *args, **kwargs) -> "MiniList":
        """Removes values without ValueError risk."""
        all_ = kwargs.get("all") is True
        for value in args:
            if all_:
                while value in self:
                    list.remove(self, value)
            else:

                if value in self:
                    list.remove(self, value)
        return self

    def dedupe(self, *args, **kwargs):
        """."""
        values = set()
        for v in self:
            if v in values:
                list.remove(self, v)
            else:
                values.add(v)

        return self
