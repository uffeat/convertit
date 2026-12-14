from anvil import app


class log:
    def __call__(self, *args, **kwargs):
        """."""
        if app.environment.name == "production":
            return

        try:
            from anvil.server import call

            call("_log", *args)
        except:
            self.print(*args)

    def print(self, *args, **kwargs):
        try:
            print(*args)
        except:
            pass


log = log()
