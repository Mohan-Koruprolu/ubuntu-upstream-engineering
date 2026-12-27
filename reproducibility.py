"""Capture local toolchain metadata for a backport investigation."""
import json, platform, subprocess

def capture():
    result={"platform":platform.platform()}
    for tool in ("dpkg","gcc","git","python3"):
        try:
            p=subprocess.run([tool,"--version"],capture_output=True,text=True,timeout=10)
            result[tool]={"exit_code":p.returncode,"version":p.stdout.splitlines()[:1]}
        except (OSError,subprocess.TimeoutExpired) as exc:
            result[tool]={"error":str(exc)}
    return result

if __name__=="__main__":
    print(json.dumps(capture(),indent=2))
