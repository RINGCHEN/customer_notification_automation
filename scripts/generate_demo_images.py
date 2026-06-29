from __future__ import annotations

import subprocess
import sys
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
IMAGE_DIR = ROOT / "docs" / "images"


def run_command(args: list[str]) -> tuple[int, str]:
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    completed = subprocess.run(
        args,
        cwd=ROOT,
        env=env,
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
    )
    output = completed.stdout.strip()
    if completed.stderr.strip():
        output += "\n\n[stderr]\n" + completed.stderr.strip()
    return completed.returncode, output


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "C:/Windows/Fonts/msjh.ttc",
        "C:/Windows/Fonts/mingliu.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ]
    for candidate in candidates:
        path = Path(candidate)
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int) -> list[str]:
    lines: list[str] = []
    for raw_line in text.splitlines():
        if not raw_line:
            lines.append("")
            continue

        current = ""
        for char in raw_line:
            trial = current + char
            if draw.textbbox((0, 0), trial, font=font)[2] <= max_width:
                current = trial
            else:
                lines.append(current)
                current = char
        lines.append(current)
    return lines


def draw_terminal_image(title: str, command: str, output: str, filename: str) -> None:
    width, height = 1440, 900
    margin = 42
    title_font = load_font(34)
    body_font = load_font(24)
    small_font = load_font(20)

    image = Image.new("RGB", (width, height), "#f4f7fb")
    draw = ImageDraw.Draw(image)

    draw.rounded_rectangle((28, 28, width - 28, height - 28), radius=18, fill="#ffffff", outline="#d7dee8")
    draw.text((margin, 50), title, fill="#122033", font=title_font)
    draw.rounded_rectangle((margin, 105, width - margin, 160), radius=10, fill="#101827")
    draw.text((margin + 22, 119), f"$ {command}", fill="#d7f7ff", font=body_font)

    status = "執行成功" if "Traceback" not in output and "[stderr]" not in output else "執行完成，請檢查訊息"
    draw.text((margin, 178), status, fill="#2d6a4f", font=small_font)

    max_width = width - margin * 2 - 30
    lines = wrap_text(draw, output, body_font, max_width)
    y = 220
    line_height = 34
    for line in lines[:18]:
        draw.text((margin, y), line, fill="#263445", font=body_font)
        y += line_height

    if len(lines) > 18:
        draw.text((margin, y + 10), "...輸出內容已截短，實際執行會在終端機完整顯示。", fill="#667085", font=small_font)

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    image.save(IMAGE_DIR / filename)


def main() -> int:
    dry_code, dry_output = run_command([sys.executable, "main.py"])
    draw_terminal_image(
        "Dry-run：處理全部 Webhook 事件並寫入通知紀錄",
        "python main.py",
        dry_output,
        "run-dry-run.png",
    )

    send_code, send_output = run_command([sys.executable, "main.py", "--send"])
    draw_terminal_image(
        "實際 HTTP POST：將通知送到測試 API",
        "python main.py --send",
        send_output,
        "send-real-api.png",
    )

    return 0 if dry_code == 0 and send_code == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
