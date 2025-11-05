"""
CCPG (Concurrent Code Property Graph) 模块

这是ConCord的核心模块，实现基于事件的并发分析框架

主要组件：
- Event: 并发事件抽象（30+种事件类型）
- Thread: 线程抽象和线程创建树
- CCPG: 并发CPG核心数据结构
- CCPGBuilder: CCPG构建器（从CPG构建CCPG）

使用示例：
    from concord.parser import GremlinWebSocketLoader
    from concord.ccpg import CCPGBuilder
    
    # 加载CPG
    loader = GremlinWebSocketLoader(host="localhost", port=7687)
    cpg = loader.load_cpg()
    
    # 构建CCPG
    builder = CCPGBuilder(cpg)
    ccpg = builder.build()
    
    # 查询
    races = ccpg.find_races()
"""

from .event import (
    Event,
    EventType,
    Location,
    Context,
    SemaphoreEvent,
    BarrierEvent,
    AtomicEvent,
    SpinWaitEvent,
    RWLockEvent,
)

from .thread import (
    Thread,
    Lock,
    Semaphore,
    Barrier,
    ConditionVariable,
)

from .ccpg import CCPG
from .ccpg_builder import CCPGBuilder

__all__ = [
    # Event相关
    'Event',
    'EventType',
    'Location',
    'Context',
    'SemaphoreEvent',
    'BarrierEvent',
    'AtomicEvent',
    'SpinWaitEvent',
    'RWLockEvent',
    
    # Thread和同步对象
    'Thread',
    'Lock',
    'Semaphore',
    'Barrier',
    'ConditionVariable',
    
    # CCPG
    'CCPG',
    'CCPGBuilder',
]
