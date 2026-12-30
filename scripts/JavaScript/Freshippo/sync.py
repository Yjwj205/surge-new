#!/usr/bin/env python3
"""同步上游 xingjiu29/Freshippo 的 Freeshippo.js → Surge 中文参数版

Surge 版的改动只有参数键中文化（Loon 版是英文键，在 loon-modules 里单独维护）：
mine_hide_member_card → 隐藏会员卡
mine_hide_saving_card → 隐藏省钱卡
mine_hide_toolbar → 隐藏常用工具栏
"""
import sys
import urllib.request
from pathlib import Path

UPSTREAM = "https://raw.githubusercontent.com/xingjiu29/Freshippo/refs/heads/main/Freeshippo.js"
ROOT = Path(__file__).resolve().parents[3]  # 仓库根（surge-new）
OUT = ROOT / "scripts/JavaScript/Freshippo/Freeshippo.js"

KEY_MAP = {
    "mine_hide_member_card": "隐藏会员卡",
    "mine_hide_saving_card": "隐藏省钱卡",
    "mine_hide_toolbar": "隐藏常用工具栏",
}


def main():
    try:
        raw = urllib.request.urlopen(UPSTREAM, timeout=30).read().decode("utf-8")
    except Exception as e:
        print(f"下载上游失败: {e}", file=sys.stderr)
        sys.exit(1)

    s = raw
    for k, v in KEY_MAP.items():
        s = s.replace(k, v)

    if OUT.exists() and OUT.read_text(encoding="utf-8") == s:
        print("上游无变化，Freeshippo.js 保持不变")
        return

    OUT.write_text(s, encoding="utf-8")
    print(f"已更新 Freeshippo.js ({len(s)} 字节)")


if __name__ == "__main__":
    main()
