"""
并发分析器模块

实现各种并发漏洞检测：
- 数据竞争 (Data Race)
- Use-After-Free (UAF)
- Double-Free
- 死锁 (Deadlock)
"""

from .data_race_detector import DataRaceDetector, DataRace, VariableAccess, Thread
from .concurrency_analyzer import ConcurrencyAnalyzer, AnalysisResults

__all__ = [
    'DataRaceDetector',
    'DataRace',
    'VariableAccess',
    'Thread',
    'ConcurrencyAnalyzer',
    'AnalysisResults',
]

