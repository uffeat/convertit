from anvil.server import call


def transpile(specifier: str, **locals) -> dict:
    try:
        text = call("_server", specifier)
        exec(text, {}, locals)

    except:
        pass
    return locals
