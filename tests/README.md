# 测试说明

`check_skill.py` 检查：

- `SKILL.md` 的 frontmatter 是否包含 name、version、description；
- `SKILL.md` 中引用的 `references/*.md` 是否存在；
- 技能目录是否包含 LICENSE、README.md、CHANGELOG.md。

运行方式：

```bash
python3 tests/check_skill.py
```
