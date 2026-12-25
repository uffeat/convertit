class MiniDict(dict):
    def __init__(self, *args, **kwargs):
        kwargs = self.__class__.update(kwargs, *args)
        for key, value in kwargs.items():
            if value is not None:
                dict.__setitem__(self, key, value)

    def __call__(self, *args, **kwargs) -> "MiniDict":
        return self.update(*args, **kwargs)

    def __getitem__(self, key):
        return dict.get(self, key)

    def __setitem__(self, key, value):
        getattr(dict, "pop" if value is None else "__setitem__")(self, key, value)
        return self

    def pop(self, *args, **kwargs):
        return dict.pop(self, *[*args, *[None, None][len(args) :]][0:2])

    def setdefault(self, *args, **kwargs):
        key, value = [*args, *[None, True][len(args) :]][0:2]
        if value is not None:
            return dict.setdefault(self, key, value)

    def update(self, *args, **kwargs) -> "MiniDict":
        for value in args:
            if isinstance(value, dict):
                kwargs.update(value)
            else:
                try:
                    kwargs.update(dict(value))
                except:
                    pass
        for key, value in kwargs.items():
            getattr(dict, "pop" if value is None else "__setitem__")(self, key, value)
        return self
