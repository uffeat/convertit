import sys
from pathlib import Path
from types import ModuleType
import tests

##
sys.path.insert(0, f'{Path.cwd().parent}/development')
from scripts import test
sys.path.pop(0)
print("test:", test)
print("test.foo:", test.foo)
##

##


text = (Path.cwd().parent / 'development/scripts/test.py').read_text(encoding="utf-8").strip()
print("text:", text)
##

##
path = Path(f'{Path.cwd().parent}/development/scripts/ding.py')
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text("""
ding = "DING"
""", encoding="utf-8")

print("parent:", str(Path.cwd().parent))
##

sys.path.insert(0, str(Path(__file__).parent.parent.parent.resolve()))

from use.mini_dict import MiniDict

from test import use
sys.path.pop(0)

##MiniDict = use('use/mini_dict/mini_dict.py')


tests = {
    k: v
    for k, v in tests.__dict__.items()
    if isinstance(k, str) and not k.startswith("_") and isinstance(v, ModuleType)
}

results = {
    name: test(MiniDict)
    for name, test in {
        k: getattr(v, "test") for k, v in tests.items() if hasattr(v, "test")
    }.items()
}
print("results:", results)


results = {
    name: main(use)
    for name, main in {
        k: getattr(v, "main") for k, v in tests.items() if hasattr(v, "main")
    }.items()
}
print("results:", results)
