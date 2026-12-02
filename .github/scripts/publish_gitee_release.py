# -*- coding: utf-8 -*-
"""在 CI 中创建/覆盖 Gitee Release 并上传 zip（需 GITEE_TOKEN）。"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path


def die(msg: str, code: int = 1) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(code)


def http_json(method: str, url: str, *, headers=None, data=None, ok_empty_404=False):
    req = urllib.request.Request(url, data=data, method=method)
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    req.add_header("User-Agent", "bole-gitee-release")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(req, timeout=600) as resp:
            body = resp.read()
            if not body:
                return None
            return json.loads(body.decode("utf-8"))
    except urllib.error.HTTPError as e:
        err = e.read().decode("utf-8", errors="replace")
        if ok_empty_404 and e.code == 404:
            return None
        die(f"HTTP {e.code} {method} {url}: {err}")


def main() -> None:
    token = (os.environ.get("GITEE_TOKEN") or "").strip()
    if not token:
        print("GITEE_TOKEN 未设置，跳过 Gitee Release")
        return

    owner = (os.environ.get("GITEE_OWNER") or "lailiyun").strip()
    repo = (os.environ.get("GITEE_REPO") or "bole-faka-tp5").strip()
    ver = (os.environ.get("RELEASE_VERSION") or "").strip()
    zip_path = Path(os.environ.get("RELEASE_ZIP") or "")
    sha = (os.environ.get("RELEASE_SHA") or "main").strip()

    if not ver:
        die("缺少 RELEASE_VERSION")
    if not zip_path.is_file():
        die(f"缺少 zip: {zip_path}")

    tag = f"v{ver}"
    base = f"https://gitee.com/api/v5/repos/{owner}/{repo}"

    q = urllib.parse.urlencode({"access_token": token, "tag_name": tag})
    existing = http_json("GET", f"{base}/releases/tags/{tag}?{q}", ok_empty_404=True)
    if existing and existing.get("id"):
        http_json(
            "DELETE",
            f"{base}/releases/{existing['id']}?{urllib.parse.urlencode({'access_token': token})}",
        )
        print(f"removed old Gitee release {tag}")

    body = urllib.parse.urlencode(
        {
            "access_token": token,
            "tag_name": tag,
            "name": ver,
            "body": f"bole-faka {ver}\n\ncommit: `{sha}`\nCI release",
            "target_commitish": sha if len(sha) >= 7 else "main",
            "prerelease": "false",
        }
    ).encode("utf-8")
    rel = http_json(
        "POST",
        f"{base}/releases",
        headers={"Content-Type": "application/x-www-form-urlencoded; charset=utf-8"},
        data=body,
    )
    if not rel or not rel.get("id"):
        die("Gitee 创建 Release 失败，请检查 GITEE_TOKEN 权限")

    boundary = "----bole-" + uuid.uuid4().hex
    file_bytes = zip_path.read_bytes()
    parts = [
        (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="access_token"\r\n\r\n'
            f"{token}\r\n"
        ).encode("utf-8"),
        (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="file"; filename="{zip_path.name}"\r\n'
            f"Content-Type: application/zip\r\n\r\n"
        ).encode("utf-8"),
        file_bytes,
        f"\r\n--{boundary}--\r\n".encode("utf-8"),
    ]
    http_json(
        "POST",
        f"{base}/releases/{rel['id']}/attach_files",
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        data=b"".join(parts),
    )
    html = rel.get("html_url") or f"https://gitee.com/{owner}/{repo}/releases/tag/{tag}"
    print(f"gitee release: {html}")


if __name__ == "__main__":
    main()
