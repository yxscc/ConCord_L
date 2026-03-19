"""
`python -m concord` 的模块入口。

历史上这里曾指向基于 CCPG 的旧管线（已归档/移除，仓库中也不再提供 `concord/ccpg`）。
当前可用的入口是 v2 token/obligation DSL 管线：`concord/main.py`。

因此该模块仅做“向后兼容”的转发：等价于直接运行 `python3 concord/main.py ...`。
"""

from __future__ import annotations

from concord.main import main


if __name__ == "__main__":
    main()
