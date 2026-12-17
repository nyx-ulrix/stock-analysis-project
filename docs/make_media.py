"""Regenerate the screenshots and demo video in docs/media from a real scripted run.

    python docs/make_media.py

Runs Scripts/main.py in-process with scripted menu answers, captures its real
console output and the matplotlib figures it shows, then renders:
  - terminal-*.png   console screenshots
  - sma.png, runs.png the two plots
  - demo.mp4 / demo.gif  a replay of the session (needs ffmpeg on PATH or imageio-ffmpeg)
"""
import builtins
import io
import os
import shutil
import subprocess
import sys
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "media")
sys.path.insert(0, os.path.join(ROOT, "Scripts"))
import main  # noqa: E402

ANSWERS = ["1", "1", "y", "3", "y", "2", "50", "y", "4", "n"]
PLOT_NAMES = iter(["sma.png", "runs.png"])

events = []  # ("text", line) or ("plot", path)
buf = io.StringIO()


def flush():
    text = buf.getvalue()
    buf.seek(0), buf.truncate()
    for line in text.split("\n")[:-1] if text.endswith("\n") else text.split("\n"):
        events.append(("text", line))


answers = iter(ANSWERS)


def fake_input(prompt=""):
    ans = next(answers)
    buf.write(prompt + ans + "\n")
    return ans


def fake_show():
    flush()
    path = os.path.join(OUT, next(PLOT_NAMES))
    plt.savefig(path, dpi=110, bbox_inches="tight")
    plt.close("all")
    events.append(("plot", path))


def terminal_png(lines, path, rows=34):
    fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#0c0c0c")
    fig.text(0.012, 0.975, "\n".join(lines[-rows:]), family="monospace", size=10.5,
             color="#cccccc", va="top")
    fig.savefig(path, facecolor=fig.get_facecolor())
    plt.close(fig)


def main_run():
    os.makedirs(OUT, exist_ok=True)
    real_print_target = sys.stdout
    builtins.input, plt.show = fake_input, fake_show
    sys.stdout = buf
    try:
        main.main()
    finally:
        sys.stdout = real_print_target
    flush()

    lines = [e[1] for e in events if e[0] == "text"]
    # screenshots: the daily-returns block and the head of the max-profit table
    i = next(n for n, l in enumerate(lines) if "Would you like" in l)
    terminal_png(lines[:i + 1], os.path.join(OUT, "terminal-daily-returns.png"))
    j = next(n for n, l in enumerate(lines) if "Trade Details" in l)
    terminal_png(lines[j - 9:j + 25], os.path.join(OUT, "terminal-max-profit.png"))

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        try:
            import imageio_ffmpeg
            ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
        except ImportError:
            print("screenshots written; no ffmpeg, skipping video")
            return

    frames = tempfile.mkdtemp()
    n = 0

    def frame(path_or_lines, repeat=1):
        nonlocal n
        src = os.path.join(frames, f"f{n:05d}.png")
        if isinstance(path_or_lines, list):
            terminal_png(path_or_lines, src)
        else:
            img = plt.imread(path_or_lines)
            fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="white")
            fig.add_axes([0, 0, 1, 1]).imshow(img), fig.axes[0].axis("off")
            fig.savefig(src)
            plt.close(fig)
        n += 1
        for _ in range(repeat - 1):
            shutil.copy(src, os.path.join(frames, f"f{n:05d}.png"))
            n += 1

    shown = []
    in_table = False
    for kind, val in events:
        if kind == "plot":
            frame(val, repeat=40)  # ~3.3 s at 12 fps
            continue
        shown.append(val)
        in_table = in_table or "Trade Details" in val
        if in_table and val.strip()[:1].isdigit() and len(shown) % 12:
            continue  # scroll the 267-row trade table quickly
        in_table = in_table and "Would you like" not in val
        frame(shown, repeat=6 if ("Select" in val or "Enter" in val) else 1)
    frame(shown, repeat=24)

    mp4 = os.path.join(OUT, "demo.mp4")
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-framerate", "12", "-i",
                    os.path.join(frames, "f%05d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "28", mp4], check=True)
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", mp4, "-vf",
                    "fps=8,scale=720:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse",
                    os.path.join(OUT, "demo.gif")], check=True)
    shutil.rmtree(frames)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main_run()
