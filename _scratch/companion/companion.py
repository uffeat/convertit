import sys
from pathlib import Path
from types import ModuleType

##
sys.path.insert(0, f'{Path.cwd().parent}/development/client_code')
from tools import Base, Dictionary, path

sys.path.pop(0)
print("Base:", Base)
print("Dictionary:", Dictionary)
print("path:", path)


##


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
##