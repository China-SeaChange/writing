"""SeaChangeWritten 基础结构检查。"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
    if not frontmatter:
        print("FAIL: SKILL.md 缺少 frontmatter")
        return 1
    meta = frontmatter.group(1)
    required = ["name:", "description:", "version:"]
    missing = [key for key in required if key not in meta]
    if missing:
        print("FAIL: frontmatter 缺少字段:", ", ".join(missing))
        return 1
    links = re.findall(r"\]\((references/[^)]+)\)", skill)
    missing_files = [link for link in links if not (ROOT / link).is_file()]
    if missing_files:
        print("FAIL: 引用的参考文件不存在:", ", ".join(missing_files))
        return 1
    for name in ("LICENSE", "README.md", "CHANGELOG.md"):
        if not (ROOT / name).is_file():
            print(f"FAIL: 缺少 {name}")
            return 1
    print("OK: 结构检查通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
