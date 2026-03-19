"""
ConCord 输出模块

历史上包含基于 CCPG 的 ResultDumper，但当前 v2.0 token pipeline 不依赖 CCPG。
为了避免未实现/已迁移模块导致 import 失败，这里仅保留稳定导出。
"""

# v2 pipeline uses ReportDumper from bug_report.py; keep package import safe.
__all__ = []

