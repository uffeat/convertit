from importlib import import_module
from pathlib import Path
import sys
from mini_list import MiniList

##



import mini_list

sys.modules.update({'tools/mini_list': mini_list})
##

print("sys.path:", sys.path)  ##

##


sys.path.insert(0, f"{Path.cwd()}")
import tools

from test.test.test import Test


##




parent = Path.cwd().parent
insertion = f"{parent}"
sys.path.insert(0, insertion)







Test = import_module(f"{parent.stem}.test.test.test").Test
while insertion in sys.path:
    sys.path.remove(insertion)
test = Test(
    __file__,
    MiniList=MiniList,
)


if __name__ == "__main__":

    ##print("sys.modules:", sys.modules)  ##
    sys.modules.update(dict(use=42))
    print("sys.modules.get('use'):", sys.modules.get('use'))##

    test().save()

    ##print(test._results)  ##

    print("ok:", test.ok())  ##
    ##print("summary:", test.summary())  ##
    ##print("report:", test.report())  ##
    ##print("errors:", test.errors())  ##
