"""
CCPG构建器

从CPG构建完整的CCPG的主控制器
"""

import os
import time
from typing import Optional, Iterable

from concord.cpg import CPG
from .ccpg import CCPG
from .enhanced_event_extractor import EnhancedEventExtractor
from .improved_thread_analyzer import ImprovedThreadAnalyzer
from .lockset_analyzer import LocksetAnalyzer
from .hb_builder import HappensBeforeBuilder
from .acfg_builder import ACFGBuilder
from .taint_analyzer import TaintAnalyzer


class CCPGBuilder:
    """CCPG构建器
    
    协调所有组件，从CPG构建完整的CCPG：
    
    Phase 1: 事件提取 (EventExtractor)
      - 从CPG识别所有并发相关的事件
      - 包括API调用、循环等待、内存访问
    
    Phase 2: 线程分析 (ThreadAnalyzer)
      - 识别所有线程（主线程 + 子线程）
      - 构建线程创建树
      - 将事件分配到线程
    
    Phase 3: 锁集分析 (LocksetAnalyzer)
      - 识别所有同步对象（Lock, Semaphore等）
      - 计算每个事件的锁集
    
    Phase 4: HB图构建 (HappensBeforeBuilder)
      - 添加程序顺序边
      - 添加同步边（Lock, Semaphore, Barrier等）
    
    Phase 5: 后处理
      - 计算并发事件对
      - 生成统计信息
    """
    
    def __init__(self, cpg: CPG, spec: Optional[object] = None, specs: Optional[Iterable[object]] = None):
        self.cpg = cpg
        # spec/specs（可选）：用于做“按需事件提取”的裁剪（避免无关事件导致大项目跑不完）
        # 为了避免“每个 spec 构建不同 CCPG”的不一致，支持传入多个 specs，并按“需求并集”裁剪。
        self.spec = spec
        self.specs = list(specs) if specs is not None else None
        self.ccpg: CCPG = None

    def _spec_needs_memory_events(self) -> bool:
        """
        根据 spec 粗略判断是否需要提取内存读写事件。
        目前我们在 DSL 中把 read()/write() 映射为内存事件匹配；
        若 spec 没出现 read()/write()，则默认不生成海量内存事件以提升性能。

        注意：这不是针对某个项目的特化，而是 DSL 语义驱动的通用裁剪。
        """
        # 环境变量强制开关（便于回归/对比）
        v = os.environ.get("CONCORD_INCLUDE_MEMORY_EVENTS", "").strip().lower()
        if v in {"1", "true", "yes", "on"}:
            return True
        if v in {"0", "false", "no", "off"}:
            return False

        # 多 specs：按并集判断
        if self.specs is not None:
            return any(self._spec_needs_memory_events_for_one(s) for s in self.specs) or False
        spec = self.spec
        if spec is None:
            # 没有 spec 时保持原行为
            return True
        return self._spec_needs_memory_events_for_one(spec)

    def _spec_needs_memory_events_for_one(self, spec: object) -> bool:
        events = getattr(spec, "events", None)
        if not isinstance(events, dict):
            return True

        for decl in events.values():
            m = getattr(decl, "match", "") or ""
            ms = m.strip()
            # 只要用到 read()/write()，就必须生成内存事件
            if ms.startswith("read(") or ms.startswith("write("):
                return True
        return False
    
    def build(self) -> CCPG:
        """构建CCPG"""
        print("\n" + "=" * 70)
        print("开始构建CCPG (Concurrent Code Property Graph)")
        print("=" * 70 + "\n")

        t0 = time.perf_counter()
        phase_times = {}
        def _mark(name: str, start: float):
            phase_times[name] = time.perf_counter() - start
        
        # 创建CCPG对象
        t = time.perf_counter()
        self.ccpg = CCPG(self.cpg)
        _mark("Phase 0: init CCPG", t)
        
        # Phase 1: 事件提取
        print("[Phase 1/6] 事件提取")
        print("-" * 70)
        t = time.perf_counter()
        event_extractor = EnhancedEventExtractor(self.cpg)  # 使用增强版
        include_memory = self._spec_needs_memory_events()
        # 如果包含内存事件，plain_reads 会非常重；允许用环境变量进一步控制
        include_plain_reads = os.environ.get("CONCORD_INCLUDE_PLAIN_READS", "").strip().lower()
        if include_plain_reads in {"0", "false", "no", "off"}:
            plain_reads = False
        elif include_plain_reads in {"1", "true", "yes", "on"}:
            plain_reads = True
        else:
            # 默认：如果确实需要内存事件，保守开启 plain_reads；否则关闭
            plain_reads = bool(include_memory)

        events = event_extractor.extract_all_events(
            include_memory_access=include_memory,
            include_arg_reads=include_memory,
            include_plain_reads=plain_reads,
        )
        
        # 将事件添加到CCPG
        for event in events:
            self.ccpg.add_event(event)
        _mark("Phase 1: extract events", t)
        
        print()
        
        # Phase 1.5: 污点分析 (Taint Analysis)
        print("[Phase 1.5/6] 污点分析 (对象实例追踪)")
        print("-" * 70)
        t = time.perf_counter()
        taint_analyzer = TaintAnalyzer(self.cpg)
        taint_map = taint_analyzer.run_analysis()
        self.ccpg.set_taint_map(taint_map) # 保存结果
        self._colorize_events(taint_map)
        _mark("Phase 1.5: taint analysis", t)
        
        print()
        
        # Phase 2: 线程分析
        print("[Phase 2/6] 线程分析")
        print("-" * 70)
        t = time.perf_counter()
        thread_analyzer = ImprovedThreadAnalyzer(self.cpg, events, self.ccpg)
        threads = thread_analyzer.analyze()
        
        # 分析线程关系
        thread_analyzer.analyze_thread_relationships()
        
        # 计算线程并发矩阵
        concurrency_matrix = thread_analyzer.compute_thread_concurrency_matrix()
        
        # 将线程添加到CCPG
        for thread in threads:
            self.ccpg.add_thread(thread)
        _mark("Phase 2: thread analysis", t)
        
        print()
        
        # Phase 3: 锁集分析
        print("[Phase 3/6] 锁集分析")
        print("-" * 70)
        t = time.perf_counter()
        lockset_analyzer = LocksetAnalyzer(self.ccpg)
        lockset_analyzer.analyze()
        _mark("Phase 3: lockset analysis", t)
        
        print()
        
        # Phase 4: ACFG 构建 (新增)
        # print("[Phase 4/6] ACFG边构建")
        # print("-" * 70)
        # acfg_builder = ACFGBuilder(self.ccpg)
        # acfg_builder.build()
        
        print()
        
        # Phase 5: HB图构建
        print("[Phase 5/6] Happens-Before图构建")
        print("-" * 70)
        t = time.perf_counter()
        hb_builder = HappensBeforeBuilder(self.ccpg)
        hb_builder.build()
        _mark("Phase 5: HB build", t)
        
        print()
        
        # Phase 6: 后处理
        print("[Phase 6/6] 后处理")
        print("-" * 70)
        t = time.perf_counter()
        self._post_process()
        _mark("Phase 6: post-process", t)
        
        print()
        
        # 完成
        print("=" * 70)
        print("CCPG构建完成！")
        print("=" * 70)
        self._print_summary()

        total = time.perf_counter() - t0
        print("\n[Timing] CCPGBuilder phases:")
        for k in sorted(phase_times.keys()):
            print(f"  - {k:28s}: {phase_times[k]:8.3f}s")
        print(f"  - {'TOTAL CCPG build':28s}: {total:8.3f}s")
        
        return self.ccpg
    
    def _post_process(self):
        """后处理"""
        # 预计算一些常用信息（可选）
        print("  生成统计信息...")
        stats = self.ccpg.get_statistics()
        
        # 可以在这里进行一些验证
        self._validate_ccpg()
    
    def _colorize_events(self, taint_map):
        """根据污点分析结果，为事件着色"""
        # 这是一个简化的实现
        # 我们需要一种方法将事件关联到CPG节点和变量
        print("  为事件添加颜色标签...")
        colored_events = 0
        for event in self.ccpg.events:
            # 假设event有一个node_id和一个var_name属性（或可以推断）
            # 这需要 EventExtractor 提供更丰富的信息
            if hasattr(event, 'node') and hasattr(event.node, 'id'):
                key = (event.node.id, event.target) # 简化假设
                if key in taint_map:
                    event.colors = taint_map[key]
                    colored_events += 1
        print(f"  ✓ {colored_events} 个事件被成功着色。")

    def _validate_ccpg(self):
        """验证CCPG的完整性"""
        # 检查每个事件是否分配到线程
        unassigned_events = [e for e in self.ccpg.events if e.thread is None]
        if unassigned_events:
            print(f"  警告: {len(unassigned_events)} 个事件未分配到线程")
        
        # 检查是否有孤立的事件（没有HB关系）
        isolated_events = [e for e in self.ccpg.events 
                          if not e.hb_successors and not e.hb_predecessors]
        if isolated_events and len(self.ccpg.threads) > 1:
            print(f"  提示: {len(isolated_events)} 个孤立事件（可能正常）")
    
    def _print_summary(self):
        """打印CCPG摘要"""
        events, threads, sync_objs, hb_edges = self.ccpg.size()
        
        print(f"\nCCPG摘要:")
        print(f"  事件:     {events}")
        print(f"  线程:     {threads}")
        print(f"  同步对象: {sync_objs}")
        print(f"  HB边:     {hb_edges}")
        
        # 详细统计
        stats = self.ccpg.get_statistics()
        
        print(f"\n事件类型分布 (Top 10):")
        event_types = sorted(stats['events']['by_type'].items(), 
                            key=lambda x: x[1], reverse=True)
        for event_type, count in event_types[:10]:
            print(f"  {event_type:30s}: {count:4d}")
        
        print(f"\n线程信息:")
        for thread in self.ccpg.threads[:10]:  # 最多显示10个
            print(f"  {thread.id:15s}: {len(thread.events):4d} events")
        
        if len(self.ccpg.threads) > 10:
            print(f"  ... 还有 {len(self.ccpg.threads) - 10} 个线程")
        
        print()


