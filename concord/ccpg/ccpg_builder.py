"""
CCPG构建器

从CPG构建完整的CCPG的主控制器
"""

from concord.cpg import CPG
from .ccpg import CCPG
from .enhanced_event_extractor import EnhancedEventExtractor
from .improved_thread_analyzer import ImprovedThreadAnalyzer
from .lockset_analyzer import LocksetAnalyzer
from .hb_builder import HappensBeforeBuilder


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
    
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self.ccpg: CCPG = None
    
    def build(self) -> CCPG:
        """构建CCPG"""
        print("\n" + "=" * 70)
        print("开始构建CCPG (Concurrent Code Property Graph)")
        print("=" * 70 + "\n")
        
        # 创建CCPG对象
        self.ccpg = CCPG(self.cpg)
        
        # Phase 1: 事件提取
        print("[Phase 1/5] 事件提取")
        print("-" * 70)
        event_extractor = EnhancedEventExtractor(self.cpg)  # 使用增强版
        events = event_extractor.extract_all_events()
        
        # 将事件添加到CCPG
        for event in events:
            self.ccpg.add_event(event)
        
        print()
        
        # Phase 2: 线程分析
        print("[Phase 2/5] 线程分析")
        print("-" * 70)
        thread_analyzer = ImprovedThreadAnalyzer(self.cpg, events, self.ccpg)
        threads = thread_analyzer.analyze()
        
        # 分析线程关系
        thread_analyzer.analyze_thread_relationships()
        
        # 计算线程并发矩阵
        concurrency_matrix = thread_analyzer.compute_thread_concurrency_matrix()
        
        # 将线程添加到CCPG
        for thread in threads:
            self.ccpg.add_thread(thread)
        
        print()
        
        # Phase 3: 锁集分析
        print("[Phase 3/5] 锁集分析")
        print("-" * 70)
        lockset_analyzer = LocksetAnalyzer(self.ccpg)
        lockset_analyzer.analyze()
        
        print()
        
        # Phase 4: HB图构建
        print("[Phase 4/5] Happens-Before图构建")
        print("-" * 70)
        hb_builder = HappensBeforeBuilder(self.ccpg)
        hb_builder.build()
        
        print()
        
        # Phase 5: 后处理
        print("[Phase 5/5] 后处理")
        print("-" * 70)
        self._post_process()
        
        print()
        
        # 完成
        print("=" * 70)
        print("CCPG构建完成！")
        print("=" * 70)
        self._print_summary()
        
        return self.ccpg
    
    def _post_process(self):
        """后处理"""
        # 预计算一些常用信息（可选）
        print("  生成统计信息...")
        stats = self.ccpg.get_statistics()
        
        # 可以在这里进行一些验证
        self._validate_ccpg()
    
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
