from anvil import app



PROD = app.environment.name == "production"


def main():

    if PROD:
        from .use import main
    else:

        def main(**space):
            try:
                from anvil.server import call
                text = call("_server", "use.py")
                exec(text, space)
                main = space["main"]
            except:

                from .use import main
            return main

        main = main()

    use = main()
    use("router.py")


if PROD:
    main()
else:
    import traceback

    try:
        main()
    except:
        from anvil.tables import app_tables as db
        db.log.add_row(text=traceback.format_exc())
