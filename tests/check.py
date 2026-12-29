import subprocess, tempfile, pathlib

cases = [
    "1 39 0 0|Light: ON",
    "1 51 0 0|Light: OFF",
    "1 70 1 1|Light: ON",
    "1 101 0 0|Invalid Input"
]
with tempfile.TemporaryDirectory() as folder:
    exe = pathlib.Path(folder) / "check"
    subprocess.run(["gcc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-pedantic", "src/light.c", "-o", exe], check=True)
    for case in cases:
        values, expected = case.split("|")
        run = subprocess.run([exe], input=values+"\n", text=True, capture_output=True, timeout=3)
        if expected not in run.stdout or run.returncode not in (0, 1):
            raise RuntimeError((values, run.stdout))
    print(len(cases), "checks passed")
