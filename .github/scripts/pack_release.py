# -*- coding: utf-8 -*-
"""
打安装/发版用 zip（供 GitHub Actions / Gitee Go 与本机复用）。

排除规则与 Upgrade.php / 历史 bole_pack_release.py 对齐：
不把 runtime、docs、.github、.gitee、本机 data 状态、单文件安装目录等打进包。
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
import zipfile
from pathlib import Path

EXCLUDE_DIRS = {
    ".git",
    ".github",
    ".gitee",
    "dist",
    "runtime",
    ".codegraph",
    ".cursor",
    ".agents",
    "docs",
    "单文件安装",
    "更新",
    "未修改前版本",
    "git在线升级",
}
EXCLUDE_SUFFIX = {".zip", ".log", ".tmp"}
SKIP_IN_DATA = {"commit", "sql_applied.json", "install.lock", "git_update.php"}


def die(msg: str, code: int = 1) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(code)


def pack(repo: Path, out_dir: Path, ver: str) -> Path:
    root_name = f"bole-faka-tp5-{ver}"
    zip_path = out_dir / f"{root_name}.zip"
    stage = out_dir / f"stage-{ver}"
    dest = stage / root_name

    if stage.exists():
        shutil.rmtree(stage)
    dest.mkdir(parents=True)

    for item in repo.iterdir():
        if item.name in EXCLUDE_DIRS:
            continue
        if item.suffix.lower() in EXCLUDE_SUFFIX:
            continue
        target = dest / item.name
        if item.is_dir():
            shutil.copytree(item, target, dirs_exist_ok=True)
        else:
            shutil.copy2(item, target)

    runtime = dest / "runtime"
    runtime.mkdir(exist_ok=True)
    (runtime / ".gitkeep").write_text("", encoding="utf-8")

    data_dir = dest / "data"
    if data_dir.is_dir():
        for name in SKIP_IN_DATA:
            p = data_dir / name
            if p.exists():
                p.unlink()

    if zip_path.exists():
        zip_path.unlink()

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in dest.rglob("*"):
            if path.is_file():
                zf.write(path, path.relative_to(stage).as_posix())

    shutil.rmtree(stage)
    print(f"packed: {zip_path}")
    print(f"size: {zip_path.stat().st_size}")
    return zip_path


def main() -> None:
    ap = argparse.ArgumentParser(description="打包 bole-faka Release zip")
    ap.add_argument(
        "--repo",
        default=os.environ.get("GITHUB_WORKSPACE")
        or os.environ.get("GITEE_WORKSPACE")
        or ".",
    )
    ap.add_argument("--out", default="dist")
    ap.add_argument("--version", default="", help="默认读根目录 version")
    ap.add_argument(
        "--alias",
        action="store_true",
        help="额外写出 dist/bole-faka-tp5-release.zip，供 Gitee assertFiles 固定路径",
    )
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    out_dir = Path(args.out)
    if not out_dir.is_absolute():
        out_dir = (repo / out_dir).resolve()
    else:
        out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    ver = (args.version or "").strip()
    if not ver:
        vf = repo / "version"
        if not vf.is_file():
            die("缺少 version 文件")
        ver = vf.read_text(encoding="utf-8").strip()
    if not ver or not all(p.isdigit() for p in ver.split(".")):
        die(f"非法 version: {ver!r}")

    zip_path = pack(repo, out_dir, ver)
    # 供后续 step 读取
    print(f"VERSION={ver}")
    (out_dir / "VERSION").write_text(ver + "\n", encoding="utf-8")
    if args.alias:
        alias = out_dir / "bole-faka-tp5-release.zip"
        shutil.copy2(zip_path, alias)
        print(f"alias: {alias}")


if __name__ == "__main__":
    main()
