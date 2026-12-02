# -*- coding: utf-8 -*-
"""
发版元数据：校验 version、抽出 CHANGELOG 片段、写稳定 zip 别名与 GITEE_PARAMS。

供 GitHub Actions / Gitee Go 共用。Gitee Go 可通过 GITEE_PARAMS 把 tag/name
传给后续 release@gitee 步骤。
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from pathlib import Path


def die(msg: str, code: int = 1) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(code)


def read_version(repo: Path) -> str:
    vf = repo / "version"
    if not vf.is_file():
        die("缺少 version 文件")
    ver = vf.read_text(encoding="utf-8").strip()
    if not ver or not all(p.isdigit() for p in ver.split(".")):
        die(f"非法 version: {ver!r}")
    return ver


def resolve_version(repo: Path, explicit: str, tag_ref: str) -> tuple[str, str]:
    file_ver = read_version(repo)
    ver = (explicit or "").strip().lstrip("v")
    tag = (tag_ref or "").strip()

    if not ver and tag.startswith("v"):
        ver = tag[1:]
    if not ver:
        ver = file_ver
    tag = f"v{ver}"

    if ver != file_ver:
        die(
            f"tag/输入版本 {ver} 与根目录 version={file_ver} 不一致"
            f"（Upgrade 检查更新比 version 文件）"
        )
    return ver, tag


def extract_changelog(repo: Path, ver: str) -> str:
    path = repo / "CHANGELOG.md"
    if not path.is_file():
        return f"bole-faka {ver}\n"
    text = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(rf"(?ms)^##\s+{re.escape(ver)}\b.*?(?=^##\s+|\Z)", text)
    if m:
        return m.group(0).strip() + "\n"
    return f"bole-faka {ver}\n"


def main() -> None:
    ap = argparse.ArgumentParser(description="准备 Release 元数据")
    ap.add_argument(
        "--repo",
        default=os.environ.get("GITHUB_WORKSPACE")
        or os.environ.get("GITEE_WORKSPACE")
        or ".",
    )
    ap.add_argument("--out", default="dist")
    ap.add_argument("--version", default="", help="显式版本（勿带 v）；空则读 version / tag")
    ap.add_argument(
        "--tag-ref",
        default=os.environ.get("GITHUB_REF_NAME")
        or os.environ.get("GITEE_REF_NAME")
        or os.environ.get("GITEE_BRANCH")
        or "",
        help="触发的 tag/分支名，用于与 version 交叉校验",
    )
    ap.add_argument(
        "--gitee-params",
        action="store_true",
        help="写入 GITEE_PARAMS，供 Gitee Go 后续步骤引用",
    )
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    out_dir = Path(args.out)
    if not out_dir.is_absolute():
        out_dir = (repo / out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    ver, tag = resolve_version(repo, args.version, args.tag_ref)
    zip_name = f"bole-faka-tp5-{ver}.zip"
    zip_path = out_dir / zip_name
    if not zip_path.is_file():
        die(f"缺少打包产物: {zip_path}")

    alias = out_dir / "bole-faka-tp5-release.zip"
    shutil.copy2(zip_path, alias)

    notes = extract_changelog(repo, ver)
    notes_path = out_dir / "release-notes.md"
    notes_path.write_text(notes, encoding="utf-8")
    (out_dir / "VERSION").write_text(ver + "\n", encoding="utf-8")
    (out_dir / "TAG").write_text(tag + "\n", encoding="utf-8")

    print(f"VERSION={ver}")
    print(f"TAG={tag}")
    print(f"ZIP={zip_path}")
    print(f"ALIAS={alias}")
    print(f"NOTES={notes_path}")
    print(notes[:800])

    if args.gitee_params:
        # Gitee Go：echo 'Key=Value' >> GITEE_PARAMS
        params = Path(os.environ.get("GITEE_PARAMS") or (repo / "GITEE_PARAMS"))
        lines = [
            f"RELEASE_VERSION={ver}",
            f"RELEASE_TAG={tag}",
            f"RELEASE_NAME={ver}",
            f"RELEASE_ZIP=dist/{zip_name}",
            f"RELEASE_ZIP_ALIAS=dist/bole-faka-tp5-release.zip",
            f"RELEASE_NOTES=dist/release-notes.md",
        ]
        with params.open("a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        print(f"appended GITEE_PARAMS -> {params}")


if __name__ == "__main__":
    main()
