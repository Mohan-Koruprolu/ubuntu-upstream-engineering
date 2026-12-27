"""Local synthetic backport: apply a patch to a temporary git repository."""
import json
import subprocess
import tempfile
from pathlib import Path

OLD='def parse_flag(value):\n    return bool(value)\n'
NEW='def parse_flag(value):\n    return value.strip().lower() in ("true", "yes", "1")\n'
TEST='from flags import parse_flag\nassert not parse_flag("false")\nassert parse_flag("yes")\n'

def run():
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        def git(*args):
            return subprocess.check_output(["git",*args],cwd=root,text=True,stderr=subprocess.STDOUT)
        git("init","-q")
        (root/"flags.py").write_text(OLD)
        (root/"test_flags.py").write_text(TEST)
        git("add","flags.py","test_flags.py")
        def test():
            return subprocess.run(["python3","-B","test_flags.py"],cwd=root,capture_output=True,text=True).returncode
        before=test()
        (root/"flags.py").write_text(NEW)
        patch=git("diff","--","flags.py")
        git("restore","--","flags.py")
        (root/"fix.patch").write_text(patch)
        git("apply","--check","fix.patch")
        git("apply","fix.patch")
        after=test()
        return {"before_exit":before,"after_exit":after,"patch":patch,"verified":before!=0 and after==0,"synthetic":True}

if __name__=="__main__":
    result=run()
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result["verified"] else 1)
