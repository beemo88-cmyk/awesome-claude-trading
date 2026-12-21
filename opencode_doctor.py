"""Verify project OpenCode discovery through an authenticated loopback server.

No model requests, provider credentials, private corpora or public ports.
The optional bootstrap installs a pinned, local V1 CLI, not a global upgrade.
"""
import argparse
import base64
import json
from fnmatch import fnmatchcase
import os
from pathlib import Path
import secrets
import shutil
import socket
import subprocess
import tempfile
import time
from urllib.request import Request, ProxyHandler, build_opener

ROOT = Path(__file__).resolve().parent
PACKAGE = "opencode-ai@1.19.6"
RUNTIME = ROOT / ".opencode-runtime"
MANIFEST = ROOT / "opencode-health.json"

def load_manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8"))

def bootstrap():
    npm = shutil.which("npm")
    if not npm:
        raise RuntimeError("npm is required for --bootstrap; install Node.js/npm first")
    RUNTIME.mkdir(exist_ok=True)
    subprocess.run([npm, "install", "--prefix", str(RUNTIME), "--no-audit",
                    "--no-fund", "--save-exact", PACKAGE], check=True, timeout=180)
    binary = RUNTIME / "node_modules" / ".bin" / "opencode"
    if not binary.is_file():
        raise RuntimeError("npm completed but the OpenCode executable was not found")
    return binary

def isolated_env(home, password):
    return {"HOME": str(home), "PATH": os.environ.get("PATH", ""),
            "LANG": "C.UTF-8", "OPENCODE_SERVER_USERNAME": "opencode",
            "OPENCODE_SERVER_PASSWORD": password}

def reserve_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]

def read_json(port, path, password):
    token = base64.b64encode(("opencode:" + password).encode()).decode()
    req = Request(f"http://127.0.0.1:{port}{path}",
                  headers={"Authorization": "Basic " + token})
    with build_opener(ProxyHandler({})).open(req, timeout=3) as response:
        return json.load(response)

def effective_permission(rules, permission, pattern="*"):
    """Resolve matching rules in order; the last matching rule wins."""
    result = None
    for rule in rules:
        if fnmatchcase(permission, rule["permission"]) and fnmatchcase(pattern, rule["pattern"]):
            result = rule["action"]
    return result

def copy_profiles(project):
    """Copy only exact manifest inputs, not plugins, credentials or course data."""
    spec = load_manifest()
    source = ROOT / spec["profile_directory"]
    files = (
        [f"agents/{name}.md" for name in spec["agents"]]
        + [f"commands/{name}.md" for name in spec["commands"]]
        + [f"skills/{name}/SKILL.md" for name in spec["skills"]]
    )
    for name in files:
        target = project / ".opencode" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / name, target)
    for name in spec.get("root_files", []):
        shutil.copyfile(ROOT / name, project / name)

def evaluate(agents, commands, skills, spec):
    actual_agents = {a["name"]: a for a in agents}
    actual_commands = {c["name"] for c in commands}
    actual_skills = {s["name"] for s in skills}
    checks = {}
    for name, expected in spec["agents"].items():
        agent = actual_agents.get(name, {})
        checks[f"agent:{name}"] = agent.get("mode") == expected["mode"]
        for permission, action in expected["permissions"].items():
            checks[f"permission:{name}:{permission}"] = effective_permission(
                agent.get("permission", []), permission) == action
    for name in spec["commands"]:
        checks[f"command:{name}"] = name in actual_commands
    for name in spec["skills"]:
        checks[f"skill:{name}"] = name in actual_skills
    return checks

def check(binary):
    binary = Path(binary).resolve()
    if not binary.is_file():
        raise RuntimeError("OpenCode binary not found; use --bootstrap or --binary")
    with tempfile.TemporaryDirectory(prefix="toolkit-opencode-doctor-") as scratch:
        scratch = Path(scratch)
        home = scratch / "home"; home.mkdir()
        project = scratch / "project"; project.mkdir()
        copy_profiles(project)
        password = secrets.token_urlsafe(32)
        env = isolated_env(home, password)
        version = subprocess.run([str(binary), "--version"], cwd=project, env=env,
                                 check=True, capture_output=True, text=True, timeout=15).stdout.strip()
        if version.removeprefix("opencode v") != PACKAGE.split("@")[-1]:
            raise RuntimeError("Unexpected OpenCode version; use --bootstrap for the pinned doctor runtime")
        port = reserve_port()
        with (scratch / "server.log").open("w") as log:
            server = subprocess.Popen([str(binary), "serve", "--hostname", "127.0.0.1",
                                       "--port", str(port)], cwd=project, env=env,
                                      stdout=log, stderr=subprocess.STDOUT)
            try:
                deadline = time.monotonic() + 30
                while True:
                    if server.poll() is not None:
                        raise RuntimeError("Local OpenCode server exited before readiness")
                    try:
                        agents = read_json(port, "/agent", password)
                        commands = read_json(port, "/command", password)
                        skills = read_json(port, "/skill", password)
                        break
                    except (OSError, ValueError):
                        if time.monotonic() >= deadline:
                            raise RuntimeError("Timed out checking authenticated local OpenCode API")
                        time.sleep(.25)
                if not all(isinstance(x, list) for x in (agents, commands, skills)):
                    raise RuntimeError("Unexpected V1 API response")
                checks = evaluate(agents, commands, skills, load_manifest())
                return {"version": version, "transport": "authenticated HTTP on loopback",
                        "checks": checks, "model_requests": 0,
                        "status": "PASS" if all(checks.values()) else "FAIL"}
            finally:
                server.terminate()
                try:
                    server.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    server.kill()
                    server.wait(timeout=5)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    opt = parser.add_mutually_exclusive_group()
    opt.add_argument("--bootstrap", action="store_true", help="Install pinned V1 into ignored project directory")
    opt.add_argument("--binary", type=Path, help="Path to an existing V1 CLI")
    args = parser.parse_args()
    try:
        exe = bootstrap() if args.bootstrap else args.binary or RUNTIME / "node_modules" / ".bin" / "opencode"
        result = check(exe)
    except (OSError, RuntimeError, subprocess.SubprocessError, ValueError) as exc:
        print(json.dumps({"status": "FAIL", "reason": str(exc)}, indent=2))
        return 1
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
