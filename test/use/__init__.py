def use():
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent.resolve()))
    
    
    ##sys.path = list({v: i for i, v in enumerate(sys.path)}.keys())
    ##[sys.path.pop(i) for i, v in enumerate(sys.path) if sys.path.count(v)>1]

    ##print("sys.path:", sys.path)

    import tools as tools
    sys.path.pop(0)
    print("tools:", tools)

    print("sys.path:", sys.path)

    from .use import main





    return main(test.client_code.tools=tools)

use = use()
