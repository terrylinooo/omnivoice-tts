#!/usr/bin/env python3
"""omnivoice-tts CLI: read text with OmniVoice (646 languages) on your own computer.

OmniVoice weights are CC-BY-NC: non-commercial use only.

Subcommands
  doctor        Read-only check: system, tools, what is installed.
  setup         Show an install plan; with --yes, install audio.cpp and the model.
  say           Read text with an automatic voice (the model picks one; the seed fixes it).
  design        Read text with a voice built from attributes, e.g. "male, elderly, low pitch".
  clone         Read text in the voice of a reference recording (with its transcript).
  codex-rule    Print a Codex rule so the GPU works inside the Codex sandbox.

Runs audio.cpp's `audiocpp_cli` with the Q8 GGUF model on Vulkan, CUDA or CPU (Linux) or Metal (macOS).
Only the Python standard library is used here, so it runs with any python3 >= 3.9.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import platform
import random
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SKILL = "omnivoice-tts"
SKILL_VERSION = "0.2.0"


def _env(*names: str) -> str | None:
    for n in names:
        if os.environ.get(n):
            return os.environ[n]
    return None


HOME = Path(_env("OMNIVOICE_TTS_HOME", "OMNIVOICE_HOME") or Path.home() / ".local/share/omnivoice-tts").expanduser()
AUDIOCPP = Path(_env("AUDIOCPP_HOME") or HOME / "audio.cpp").expanduser()
AUDIOCPP_URL = "https://github.com/0xShug0/audio.cpp.git"
AUDIOCPP_REF = os.environ.get("AUDIOCPP_REF", "d09b2d78")  # revision used for the measurements
FAMILY = "omnivoice"
PACKAGE = "omnivoice_q8_0"
GGUF_REL = "models/OmniVoice-GGUF/omnivoice-q8_0.gguf"
GGUF_GB = 1.35
TOOLS_VENV = HOME / "venv-tools"  # tiny venv with OpenCC for Traditional -> Simplified
STATE = HOME / "state.json"
OUT_DEFAULT = "omnivoice-tts-output"
DEFAULT_STEPS = 32
AF = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
      "silenceremove=start_periods=1:start_threshold=-45dB,afade=t=in:d=0.03,areverse")
LICENSE_NOTE = ("OmniVoice weights: CC-BY-NC, non-commercial use only (no game voice-overs for sale, monetised "
                "channels or commercial apps). See references/license.md.")
BAD_LANG = {"ar": "arb", "arabic": "arb"}


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def save_state(st: dict) -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=2))


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:40].strip("-")) or "line"


def model_path() -> Path:
    return Path(_env("OMNIVOICE_MODEL") or AUDIOCPP / GGUF_REL).expanduser()


def is_mac() -> bool:
    return platform.system() == "Darwin"


def default_backend() -> str:
    return "metal" if is_mac() else "vulkan"


def find_cli(backend: str | None = None) -> Path | None:
    if os.environ.get("AUDIOCPP_CLI"):
        p = Path(os.environ["AUDIOCPP_CLI"]).expanduser()
        return p if p.exists() else None
    build = AUDIOCPP / "build"
    hits = []
    if backend:
        hits = sorted(build.glob(f"{'macos' if backend == 'metal' else 'linux'}-{backend}-*/bin/audiocpp_cli"))
    hits = hits or sorted(build.glob("*/bin/audiocpp_cli"))
    if not hits and is_mac() and shutil.which("audiocpp_cli"):
        hits = [Path(shutil.which("audiocpp_cli"))]  # Homebrew: brew install audio-cpp
    return hits[0] if hits else None


def outside_checkout(cli: Path | None) -> bool:
    """A macOS binary from outside the checkout (Homebrew, AUDIOCPP_CLI): full model set, Metal."""
    return bool(cli) and is_mac() and AUDIOCPP / "build" not in Path(cli).parents


def built_backend(cli: Path | None) -> str | None:
    m = re.search(r"(?:linux|macos)-([a-z]+)-", str(cli or ""))
    return m.group(1) if m else ("metal" if outside_checkout(cli) else None)


def built_families(cli: Path | None) -> list[str] | None:
    """Model families compiled into an audio.cpp build (from its CMakeCache), or None if unknown."""
    if not cli:
        return None
    if outside_checkout(cli):
        return ["*"]
    cache = cli.parent.parent / "CMakeCache.txt"
    try:
        for line in cache.read_text(errors="ignore").splitlines():
            if line.startswith("AUDIOCPP_MODEL_SET:") and line.split("=", 1)[1] == "full":
                return ["*"]
            if line.startswith("AUDIOCPP_MODELS:"):
                return [x for x in re.split(r"[;,]", line.split("=", 1)[1]) if x]
    except OSError:
        pass
    return None


def has_family(fams: list[str] | None) -> bool | None:
    return None if fams is None else ("*" in fams or FAMILY in fams)


# ---------------------------------------------------------------- Traditional -> Simplified
def t2s_converter():
    """Return a function list[str] -> list[str] (OpenCC t2s: characters only, no wording changes), or None."""
    try:
        import opencc  # type: ignore
        for cfg in ("t2s", "t2s.json"):
            try:
                conv = opencc.OpenCC(cfg).convert
                return lambda xs: [conv(x) for x in xs]
            except Exception:
                pass
    except ImportError:
        pass
    if shutil.which("opencc"):
        def via_bin(xs):
            r = run(["opencc", "-c", "t2s"], input="\n".join(xs), capture_output=True, check=True)
            return r.stdout.rstrip("\n").split("\n")
        return via_bin
    py = TOOLS_VENV / "bin" / "python"
    if py.exists() and run([str(py), "-c", "import opencc"], capture_output=True).returncode == 0:
        code = ("import json,sys,opencc\n"
                "c=None\n"
                "for cfg in ('t2s','t2s.json'):\n"
                "    try: c=opencc.OpenCC(cfg); break\n"
                "    except Exception: pass\n"
                "print(json.dumps([c.convert(x) for x in json.load(sys.stdin)]))")

        def via_venv(xs):
            r = run([str(py), "-c", code], input=json.dumps(xs), capture_output=True, check=True)
            return json.loads(r.stdout)
        return via_venv
    return None


# ---------------------------------------------------------------- doctor
def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    mac = info["os"] == "Darwin"
    info["ram_gb"] = ram_gb(mac)
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    info["tools"] = {t: bool(shutil.which(t)) for t in ("git", "cmake", "ffmpeg", "xcrun" if mac else "glslc")}
    gpus = []
    if mac:
        gpus.append("apple" if info["arch"] == "arm64" else "metal")
    if info["os"] == "Linux":
        names = {"0x8086": "intel", "0x1002": "amd", "0x10de": "nvidia"}
        for v in Path("/sys/class/drm").glob("card*/device/vendor"):
            try:
                g = names.get(v.read_text().strip())
            except OSError:
                g = None
            if g and g not in gpus:
                gpus.append(g)
    info["gpus"] = gpus
    if mac:
        brew = shutil.which("audiocpp_cli")
        info["recommended"] = "metal"
        info["why"] = ("macOS: audio.cpp runs on the GPU with Metal (Apple Silicon or Intel)."
                       + (f" Homebrew audiocpp_cli found ({brew}); setup reuses it." if brew else ""))
    elif info["os"] != "Linux":
        info["recommended"] = "none"
        info["why"] = "This skill installs and runs on Linux (x86-64) and macOS. On Windows, use it inside WSL2 Ubuntu."
    elif "nvidia" in gpus and shutil.which("nvcc"):
        info["recommended"] = "cuda"
        info["why"] = "NVIDIA GPU with the CUDA toolkit found. Vulkan works too (--backend vulkan)."
    elif gpus:
        info["recommended"] = "vulkan"
        info["why"] = f"GPU found ({', '.join(gpus)}). audio.cpp on Vulkan runs on Intel/AMD integrated graphics and NVIDIA."
    else:
        info["recommended"] = "cpu"
        info["why"] = "No GPU found, so audio.cpp runs on the CPU (slower)."
    return info


def ram_gb(mac: bool) -> float | None:
    try:
        return round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except (ValueError, OSError, AttributeError):
        pass
    if mac:
        r = run(["sysctl", "-n", "hw.memsize"], capture_output=True)
        if r.returncode == 0 and r.stdout.strip().isdigit():
            return round(int(r.stdout) / 1e9, 1)
    return None


def installed() -> dict:
    cli = find_cli(load_state().get("backend"))
    return {
        "audiocpp_home": str(AUDIOCPP),
        "audiocpp_cli": str(cli) if cli else None,
        "audiocpp_backend": built_backend(cli),
        "family_compiled": has_family(built_families(cli)),
        "model": str(model_path()),
        "model_present": model_path().is_file(),
        "opencc": t2s_converter() is not None,
    }


def cmd_doctor(a) -> int:
    info = detect()
    inst = installed()
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "home": str(HOME), "system": info, "installed": inst,
                          "state": load_state(), "license": LICENSE_NOTE}, indent=2))
        return 0
    say(f"{SKILL} {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none detected'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"Home       {HOME}")
    if inst["audiocpp_cli"]:
        fam = {True: "OmniVoice compiled in", False: "OmniVoice NOT compiled in (setup rebuilds)", None: "families unknown"}
        say(f"audio.cpp  {inst['audiocpp_cli']} ({inst['audiocpp_backend'] or '?'}; {fam[inst['family_compiled']]})")
    else:
        say(f"audio.cpp  not built ({AUDIOCPP})")
    say(f"Model      {'present' if inst['model_present'] else 'missing'}: {inst['model']}")
    say(f"OpenCC     {'available' if inst['opencc'] else 'missing (setup installs it; needed to convert Chinese to Simplified)'}")
    ready = bool(inst["audiocpp_cli"]) and inst["model_present"] and inst["family_compiled"] is not False
    say("Ready      " + ("yes" + ("" if inst["opencc"] else " (Chinese needs OpenCC or --no-t2s)") if ready else "no. Run setup."))
    say(f"Suggested  {info['recommended']}: {info['why']}")
    say(f"License    {LICENSE_NOTE}")
    return 0


# ---------------------------------------------------------------- setup
def plan(backend: str) -> dict:
    p = {"backend": backend, "home": str(HOME), "steps": [], "downloads": [], "notes": [], "writes": [str(HOME)]}
    cli = find_cli(backend)
    fams = built_families(cli)
    if AUDIOCPP != HOME / "audio.cpp":
        p["writes"].append(str(AUDIOCPP))
    if cli and built_backend(cli) == backend and has_family(fams):
        p["steps"].append(f"reuse the existing audio.cpp build: {cli}")
    else:
        keep = sorted(set(f for f in (fams or []) if f != "*") | {FAMILY})
        if not (AUDIOCPP / ".git").exists():
            p["steps"].append(f"git clone {AUDIOCPP_URL} at {AUDIOCPP_REF} -> {AUDIOCPP}")
            p["downloads"].append({"what": "audio.cpp source code", "approx_gb": None})
        script = "scripts/build_metal.sh" if backend == "metal" else "scripts/build_linux.sh"
        p["steps"].append(f"build audiocpp_cli for {backend} with {script}, model families: {','.join(keep)}")
        if backend == "vulkan":
            p["notes"].append("The Vulkan build needs the Vulkan headers and glslc (package shaderc, or set VULKAN_SDK).")
        if backend == "metal":
            p["notes"].append("The Metal build needs the Xcode Command Line Tools (xcode-select --install) and cmake "
                              "(brew install cmake). Or install audio.cpp with Homebrew instead (brew tap "
                              "0xShug0/audio-cpp && brew trust 0xShug0/audio-cpp && brew install audio-cpp); setup "
                              "then reuses that audiocpp_cli.")
        if fams and len(keep) > 1:
            p["notes"].append("The existing build is shared with other models; they stay compiled in.")
    if model_path().is_file():
        p["steps"].append(f"reuse the model: {model_path()}")
    else:
        if not (AUDIOCPP / ".git").exists() and not any("git clone" in x for x in p["steps"]):
            p["steps"].append(f"git clone {AUDIOCPP_URL} at {AUDIOCPP_REF} -> {AUDIOCPP} (for its model manager)")
            p["downloads"].append({"what": "audio.cpp source code", "approx_gb": None})
        p["steps"].append(f"download {PACKAGE} with audio.cpp's model manager -> {model_path()}")
        p["downloads"].append({"what": "OmniVoice Q8 GGUF (audio-cpp/audio.cpp-gguf on Hugging Face)", "approx_gb": GGUF_GB})
    if t2s_converter() is None:
        p["steps"].append(f"create {TOOLS_VENV} with opencc-python-reimplemented (Traditional -> Simplified Chinese)")
    p["notes"].append(LICENSE_NOTE)
    return p


def print_plan(p: dict) -> None:
    say(f"Setup plan  backend={p['backend']}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:")
    if not p["downloads"]:
        say("  - nothing (everything is already there)")
    for d in p["downloads"]:
        say(f"  - {d['what']} ({'~%s GB' % d['approx_gb'] if d.get('approx_gb') else 'size varies'})")
    for n in p["notes"]:
        say(f"Note: {n}")


def need(tool: str, hint: str) -> None:
    if not shutil.which(tool):
        raise SystemExit(f"{tool} is required: {hint}")


def setup_tools_venv() -> None:
    if t2s_converter() is not None:
        return
    py = TOOLS_VENV / "bin" / "python"
    if shutil.which("uv"):
        run(["uv", "venv", "-q", str(TOOLS_VENV)], check=True)
        run(["uv", "pip", "install", "-q", "-p", str(py), "opencc-python-reimplemented"], check=True)
    else:
        run([sys.executable, "-m", "venv", str(TOOLS_VENV)], check=True)
        run([str(py), "-m", "pip", "install", "-q", "opencc-python-reimplemented"], check=True)


def clone_audiocpp() -> None:
    if not (AUDIOCPP / ".git").exists():
        run(["git", "clone", AUDIOCPP_URL, str(AUDIOCPP)], check=True)
        run(["git", "-C", str(AUDIOCPP), "checkout", "-q", AUDIOCPP_REF], check=True)


def setup_audiocpp(backend: str) -> None:
    need("git", "install git")
    cli = find_cli(backend)
    fams = built_families(cli)
    if not (cli and built_backend(cli) == backend and has_family(fams)):
        need("cmake", "install cmake and a C++ compiler" + (" (brew install cmake)" if backend == "metal" else ""))
        if backend == "metal":
            need("xcrun", "install the Xcode Command Line Tools: xcode-select --install")
        clone_audiocpp()
        env = dict(os.environ)
        if env.get("VULKAN_SDK"):
            sdk = env["VULKAN_SDK"]
            env["CPATH"] = f"{sdk}/include" + (":" + env["CPATH"] if env.get("CPATH") else "")
            env["LIBRARY_PATH"] = f"{sdk}/lib" + (":" + env["LIBRARY_PATH"] if env.get("LIBRARY_PATH") else "")
            env["PATH"] = f"{sdk}/bin:" + env["PATH"]
        if backend == "vulkan" and not shutil.which("glslc", path=env["PATH"]):
            raise SystemExit("The Vulkan build needs glslc (package shaderc), or set VULKAN_SDK to an unpacked Vulkan SDK.")
        keep = sorted(set(f for f in (fams or []) if f != "*") | {FAMILY})
        script = ["./scripts/build_metal.sh", "--deployment-build"] if backend == "metal" else \
            ["./scripts/build_linux.sh", "--backend", backend]
        r = run([*script, "--model-set", "custom", "--models", ",".join(keep), "--target", "audiocpp_cli"],
                cwd=AUDIOCPP, env=env)
        if r.returncode != 0:
            raise SystemExit("audio.cpp build failed (see output above)")
    if not model_path().is_file():
        clone_audiocpp()
        r = run([sys.executable, "tools/model_manager_v2.py", "install", PACKAGE, "--models-root", "models"], cwd=AUDIOCPP)
        if r.returncode != 0 or not model_path().is_file():
            raise SystemExit("model download failed (see output above); finished files are kept, re-run setup to resume")


def cmd_setup(a) -> int:
    info = detect()
    if info["recommended"] == "none":
        raise SystemExit(info["why"])
    backend = info["recommended"] if a.backend == "auto" else a.backend
    if (backend == "metal") != (info["os"] == "Darwin"):
        raise SystemExit("Metal is the macOS backend: use --backend auto or metal on macOS, and vulkan, cuda or cpu on Linux.")
    p = plan(backend)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    HOME.mkdir(parents=True, exist_ok=True)
    setup_audiocpp(backend)
    setup_tools_venv()
    st = load_state()
    st.update({"skill_version": SKILL_VERSION, "installed_at": dt.datetime.now().isoformat(timespec="seconds"),
               "backend": backend, "audiocpp_ref": AUDIOCPP_REF})
    save_state(st)
    say(f"\nReady. Backend: {backend}")
    return 0


# ---------------------------------------------------------------- generate
def probe_seconds(path: Path) -> float | None:
    if not shutil.which("ffprobe"):
        return None
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def prepare_ref(ref: Path, work: Path, dry: bool) -> Path:
    """audio.cpp reads WAV. Other formats are converted to 24 kHz mono WAV in a temp folder."""
    if ref.suffix.lower() == ".wav" or dry:
        return ref
    if not shutil.which("ffmpeg"):
        raise SystemExit("The reference is not a WAV file and ffmpeg is missing to convert it.")
    out = work / "reference.wav"
    if run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(ref), "-ar", "24000", "-ac", "1", str(out)]).returncode != 0:
        raise SystemExit(f"could not convert the reference recording: {ref}")
    return out


GPU_HINT = ("  GPU_NOT_VISIBLE: audio.cpp cannot see the GPU. If an agent sandbox runs this command, it is hiding the\n"
            "  GPU device: run the same command outside the sandbox, or use a CPU build. Codex users can allow it\n"
            "  permanently: see `omnivoice_tts.py codex-rule`.")


def preflight(backend: str) -> None:
    """Fail before anything is written if audio.cpp or the model is missing. Generation never downloads."""
    cli = find_cli(backend)
    if not cli:
        raise SystemExit(f"audiocpp_cli not found in {AUDIOCPP}/build. Run: setup")
    if has_family(built_families(cli)) is False:
        raise SystemExit(f"{cli} was built without OmniVoice. Run: setup (it rebuilds and keeps the other models)")
    if not model_path().is_file():
        raise SystemExit(f"Model missing: {model_path()}. Run: setup")


def generate(takes: list[dict], ref: Path | None, ref_text: str | None, a, backend: str, dry: bool) -> None:
    cli = find_cli(backend)
    backend = built_backend(cli) or backend
    groups: dict = {}
    for t in takes:
        groups.setdefault((t["seed"], t["instruct"] or "", t["language"] or ""), []).append(t)
    for (seed, instruct, lang), group in groups.items():
        with tempfile.TemporaryDirectory() as work:
            work = Path(work)
            (work / "lines.txt").write_text("\n".join(t["text"] for t in group) + "\n")
            cmd = [str(cli or "audiocpp_cli"), "--task", "tts", "--family", FAMILY, "--backend", backend,
                   "--mode", "offline", "--model", str(model_path()), "--batch-text-file", str(work / "lines.txt"),
                   "--out-dir", str(work / "out"), "--seed", str(seed), "--threads", str(a.threads)]
            if ref:
                cmd += ["--voice-ref", str(ref)]
                if ref_text:
                    cmd += ["--reference-text", ref_text]
            if instruct:
                cmd += ["--instruct", instruct]
            if lang:
                cmd += ["--language", lang]
            if a.steps != DEFAULT_STEPS:
                cmd += ["--num-inference-steps", str(a.steps)]
            if dry:
                say("  " + shlex.join(cmd))
                for t in group:
                    say(f"    line: {t['text']}")
                continue
            t0 = time.time()
            r = run(cmd, capture_output=True, stdin=subprocess.DEVNULL)
            secs = round(time.time() - t0, 1)
            err = (r.stderr or r.stdout or "")[-1500:]
            if r.returncode != 0 and re.search(r"vulkan|cuda|metal|device", err, re.I) and re.search(r"no |not found|unavailable|failed", err, re.I):
                say(GPU_HINT)
                err = "GPU_NOT_VISIBLE: " + err
            for n, t in enumerate(group, 1):
                src = work / "out" / f"line_{n}.wav"
                if r.returncode == 0 and src.exists():
                    shutil.move(str(src), t["raw"])
                    t.update(ok=True, batch_secs=secs, batch_size=len(group))
                else:
                    t.update(ok=False, error=err or "no output")
            say(f"  seed {seed} [{instruct or '-'}|{lang or 'auto'}]: {sum(t['ok'] for t in group)}/{len(group)} lines, {secs} s")


def ff(args: list[str]) -> bool:
    return run(["ffmpeg", "-loglevel", "error", "-y", *args], capture_output=True).returncode == 0


def post(raw: Path, outdir: Path, stem: str, a) -> dict:
    """Trim leading/trailing silence, 30 ms fade-out, loudness normalisation. The raw output is always kept."""
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if not shutil.which("ffmpeg") or a.no_post:
        return files
    wav = outdir / f"{stem}.wav"
    chain = f"{AF},loudnorm=I={a.loudness}:TP=-1.5:LRA=11"
    if not ff(["-i", str(raw), "-af", chain, str(wav)]):
        return files
    files["wav"] = wav.name
    for fmt in a.formats:
        out = outdir / f"{stem}.{fmt}"
        codec = ["-c:a", "libmp3lame", "-b:a", "160k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        if ff(["-i", str(wav), *codec, str(out)]):
            files[fmt] = out.name
    return files


def preview_page(outdir: Path, m: dict) -> None:
    rows = []
    for it in m["items"]:
        if not it["ok"]:
            continue
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        voice = it.get("instruct") or ("cloned" if m["mode"] == "clone" else "automatic")
        rows.append(f"<tr><td>{html.escape(it['id'])}</td><td>{html.escape(it['text'])}</td><td>{html.escape(voice)}</td>"
                    f"<td>seed {it['seed']}</td><td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td></tr>")
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(m['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:1000px;margin:2em auto;padding:0 1em}td{padding:6px 10px;"
            "vertical-align:top}tr:nth-child(even){background:#f6f6f6}.nc{background:#fff4d6;padding:8px 12px}</style>"
            f"<h1>{html.escape(m['name'])}</h1>"
            f"<p>OmniVoice · {html.escape(m['mode'])} · backend {html.escape(m['engine'])} · {m['steps']} steps</p>"
            f"<p class=nc><b>Non-commercial use only.</b> {html.escape(LICENSE_NOTE)}</p>"
            "<table><tr><th>id</th><th>text (as sent to the model)</th><th>voice</th><th>seed</th><th></th></tr>"
            f"{''.join(rows)}</table>"
            "<p><small>Generated locally. Sharing this page also shares the text.</small></p>")
    (outdir / "index.html").write_text(page)


def check_lang(lang: str | None) -> str | None:
    if lang and lang.lower() in BAD_LANG:
        raise SystemExit(f"OmniVoice rejects '{lang}'. Use --language {BAD_LANG[lang.lower()]} for Arabic.")
    return lang


def read_lines(a) -> list[dict]:
    if a.jobs:
        data = json.loads(Path(a.jobs).read_text())
        if not isinstance(data, list) or not data:
            raise SystemExit("--jobs must be a JSON list of {\"id\", \"text\", \"language\"?, \"instruct\"?}")
        lines = []
        for i, j in enumerate(data, 1):
            if isinstance(j, str):
                j = {"text": j}
            if not str(j.get("text", "")).strip():
                raise SystemExit(f"--jobs item {i} has no text")
            lines.append({"id": slugify(str(j.get("id") or f"l{i:02d}")), "text": str(j["text"]),
                          "language": check_lang(j.get("language") or a.language),
                          "instruct": j.get("instruct") or a.voice})
        return lines
    text = Path(a.text_file).read_text().strip() if a.text_file else (a.text or "").strip()
    if not text:
        raise SystemExit("Text is required: --text, --text-file or --jobs")
    return [{"id": slugify(a.name or text), "text": text, "language": check_lang(a.language), "instruct": a.voice}]


def cmd_generate(a) -> int:
    mode = a.cmd
    st = load_state()
    if not 1 <= a.n <= 10:
        raise SystemExit("--n must be between 1 and 10")
    if a.steps < 1:
        raise SystemExit("--steps must be at least 1")
    ref = ref_text = dur = None
    if mode == "clone":
        ref = Path(a.ref).expanduser().resolve()
        if not ref.is_file():
            raise SystemExit(f"Reference recording not found: {ref}")
        ref_text = Path(a.ref_text_file).read_text().strip() if a.ref_text_file else (a.ref_text or "").strip() or None
        if not ref_text:
            say("Note: no --ref-text. A transcript of the reference gives the steadiest result.")
        dur = probe_seconds(ref)
        if dur and not 3 <= dur <= 10.5:
            say(f"Note: the reference is {dur:.1f} s long; 3-10 s works best (longer is slower and sounds worse).")
    lines = read_lines(a)
    if mode == "design" and not all(l["instruct"] for l in lines):
        raise SystemExit("design needs --voice \"<attributes>\" (or \"instruct\" on every --jobs line)")
    if mode == "say" and all(l["instruct"] for l in lines):
        mode = "design"
    for l in lines:
        l["text"] = re.sub(r"\s*\n\s*", " ", l["text"]).strip()

    # Traditional -> Simplified for Chinese lines (Japanese kanji are left alone)
    converted = False
    if not a.no_t2s:
        idx = [i for i, l in enumerate(lines) if (l["language"] or "") in ("", "zh", "auto")
               and re.search(r"[㐀-鿿]", l["text"])]
        if idx:
            conv = t2s_converter()
            if conv is None:
                if not a.dry_run:
                    raise SystemExit("Chinese text must be converted to Simplified and OpenCC is missing. Run setup, "
                                     "or pass --no-t2s.")
                say("Note: OpenCC is missing; the real run converts Chinese to Simplified (setup installs it).")
            else:
                for i, s in zip(idx, conv([lines[i]["text"] for i in idx])):
                    if s != lines[i]["text"]:
                        lines[i]["original_text"], lines[i]["text"] = lines[i]["text"], s
                converted = True

    seeds = [a.seed + i for i in range(a.n)] if a.seed is not None else random.sample(range(1, 2**31 - 1), a.n)
    name = slugify(a.name or (lines[0]["id"] if len(lines) == 1 else Path(a.jobs).stem if a.jobs else "lines"))
    base = Path(a.out_dir or OUT_DEFAULT).resolve()
    outdir = base / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
    while outdir.exists():
        outdir = outdir.with_name(outdir.name + "-x")
    takes = []
    for l in lines:
        for s in seeds:
            stem = f"{l['id']}-seed{s}"
            takes.append({**l, "seed": s, "stem": stem, "raw": str(outdir / "raw" / f"{stem}.wav")})

    backend = a.backend or st.get("backend") or os.environ.get("AUDIOCPP_BACKEND") or default_backend()
    say(f"{'Plan' if a.dry_run else 'Generating'}: {mode}, {len(lines)} line(s) x {a.n} take(s), "
        f"audio.cpp {backend}, {a.steps} steps -> {outdir}")
    say(f"License: {LICENSE_NOTE}")
    with tempfile.TemporaryDirectory() as work:
        refwav = prepare_ref(ref, Path(work), a.dry_run) if ref else None
        if a.dry_run:
            generate(takes, refwav, ref_text, a, backend, True)
            say("\nDry run: nothing was generated or written.")
            return 0
        preflight(backend)
        (outdir / "raw").mkdir(parents=True)
        t0 = time.time()
        generate(takes, refwav, ref_text, a, backend, False)
        total = round(time.time() - t0, 1)

    items = []
    for t in takes:
        it = {k: t[k] for k in ("id", "text", "seed", "ok") if k in t}
        for k in ("original_text", "language", "instruct", "batch_secs", "batch_size", "error"):
            if t.get(k):
                it[k] = t[k]
        if t.get("ok"):
            it["files"] = post(Path(t["raw"]), outdir, t["stem"], a)
        items.append(it)
    manifest = {"skill": SKILL, "skill_version": SKILL_VERSION, "created": dt.datetime.now().isoformat(timespec="seconds"),
                "name": name, "mode": mode, "model": "OmniVoice (Q8 GGUF)", "engine": f"audiocpp-{built_backend(find_cli(backend)) or backend}",
                "model_file": str(model_path()), "audiocpp_ref": st.get("audiocpp_ref"), "steps": a.steps,
                "voice": a.voice, "reference": {"path": str(ref), "transcript": ref_text, "seconds": dur} if ref else None,
                "language": a.language, "simplified": converted, "request": a.request or "", "seeds": seeds,
                "total_secs": total, "post": {"enabled": not a.no_post and bool(shutil.which("ffmpeg")),
                                              "loudness": a.loudness, "formats": a.formats},
                "license": LICENSE_NOTE, "items": items}
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    ok = [i for i in items if i["ok"]]
    if ok:
        preview_page(outdir, manifest)
    say(f"\n{len(ok)}/{len(items)} done in {total} s -> {outdir}")
    for i in ok:
        say(f"  {i['id']} seed {i['seed']}: " + ", ".join(v for k, v in i["files"].items() if k != "raw_wav"))
    for i in items:
        if not i["ok"]:
            say(f"  {i['id']} seed {i['seed']}: FAILED\n{i.get('error', '')[-600:]}")
    if ok:
        say(f"  preview: {outdir / 'index.html'}")
    if not shutil.which("ffmpeg"):
        say("  (ffmpeg not found: kept the raw WAV files only)")
    return 0 if len(ok) == len(items) else 1


# ---------------------------------------------------------------- codex rule
def cmd_codex_rule(a) -> int:
    """Print a Codex rule that lets this script run outside the sandbox (needed for the GPU). Writes nothing."""
    script = Path(__file__)
    say(f"# Save as ~/.codex/rules/{SKILL}.rules, then restart Codex.")
    say("# Lets Codex run the OmniVoice script outside its sandbox without asking, so it can use the GPU.")
    for pth in sorted({str(script.resolve()), str(script.absolute())}):
        say("prefix_rule(")
        say(f'    pattern = ["python3", "{pth}"],')
        say('    decision = "allow",')
        say('    justification = "OmniVoice needs the GPU, which the Codex sandbox hides",')
        say(")")
    return 0


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(prog="omnivoice_tts.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--backend", choices=["auto", "vulkan", "cuda", "metal", "cpu"], default="auto")
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--json", action="store_true")

    sub.add_parser("codex-rule", help="print a Codex rule so the GPU works inside Codex")

    helps = {"say": "read text with an automatic voice",
             "design": "read text with a voice built from attributes",
             "clone": "read text in the voice of a reference recording"}
    for mode, h in helps.items():
        g = sub.add_parser(mode, help=h)
        if mode == "clone":
            g.add_argument("--ref", required=True, help="reference recording (3-10 s, one speaker, clean); non-WAV is converted")
            g.add_argument("--ref-text", help="exact transcript of the reference recording")
            g.add_argument("--ref-text-file", help="file containing the transcript")
        g.add_argument("--voice", help='voice-design attributes, comma separated, e.g. "male, elderly, low pitch"'
                       + (" (required)" if mode == "design" else ""))
        g.add_argument("--text", help="the line to read")
        g.add_argument("--text-file", help="file containing the line (safer for quotes)")
        g.add_argument("--jobs", help='JSON list: [{"id", "text", "language"?, "instruct"?}]')
        g.add_argument("--language", help="language code, e.g. en, ja, ko; Arabic arb; Taiwanese nan (Tai-lo romanisation)")
        g.add_argument("--steps", type=int, default=DEFAULT_STEPS, help=f"diffusion steps (default {DEFAULT_STEPS})")
        g.add_argument("--n", type=int, default=1, help="takes per line, 1-10 (default 1)")
        g.add_argument("--seed", type=int, help="first seed; others count up from it (default random)")
        g.add_argument("--backend", choices=["vulkan", "cuda", "metal", "cpu"], help="which audio.cpp build to use")
        g.add_argument("--threads", type=int, default=6)
        g.add_argument("--no-t2s", action="store_true", help="do not convert Chinese to Simplified")
        g.add_argument("--request", help="the user's original wording, saved in the manifest")
        g.add_argument("--name", help="short name for the folder and files")
        g.add_argument("--out-dir", help=f"parent folder (default ./{OUT_DEFAULT})")
        g.add_argument("--formats", type=lambda v: [x for x in v.split(",") if x in ("mp3", "ogg")], default=["mp3"],
                       help="formats besides WAV: mp3, ogg (default mp3)")
        g.add_argument("--loudness", type=float, default=-16.0, help="target LUFS (default -16)")
        g.add_argument("--no-post", action="store_true", help="keep raw model output only")
        g.add_argument("--dry-run", action="store_true", help="print what would run; generate nothing")

    a = ap.parse_args()
    if a.cmd == "doctor":
        return cmd_doctor(a)
    if a.cmd == "setup":
        return cmd_setup(a)
    if a.cmd == "codex-rule":
        return cmd_codex_rule(a)
    if sum(bool(x) for x in (a.text, a.text_file, a.jobs)) != 1:
        ap.error("give exactly one of --text, --text-file, --jobs")
    return cmd_generate(a)


if __name__ == "__main__":
    sys.exit(main())
