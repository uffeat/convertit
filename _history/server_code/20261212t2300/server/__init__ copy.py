##from .tools import log, meta, module, transpile

##tools = module("tools")


def main():

    if meta.PROD:
        from .use import main
    else:

        def main():
            """."""
            locals = transpile("use")
            if locals:
                main = locals["main"]
            else:
                from .use import main
            return main

        main = main()

    use = main(log=log, meta=meta, module=module, tools=tools, transpile=transpile)
    use("router")


if meta.PROD:
    main()
else:
    import traceback

    try:
        ...
        ##main()
    except:
        ...
        ##log(traceback.format_exc())
