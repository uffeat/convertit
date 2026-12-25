from anvil import app
from anvil.server import call

def log(*args, **kwargs):
    if app.environment.name != "production":
        try:
            call("_log", *args, **kwargs)
        except:
            pass

       

