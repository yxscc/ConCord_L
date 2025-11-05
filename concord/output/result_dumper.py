"""
结果导出器

参考ConCodeQL的LLM_dump格式，输出分析结果
"""

import os
import json
from datetime import datetime
from typing import List, Dict, Tuple
from pathlib import Path

from concord.ccpg import CCPG, Event, Thread


class ResultDumper:
    """结果导出器
    
    输出内容：
    1. CCPG统计信息
    2. 线程创建树
    3. 数据竞争报告
    4. 中间结果（事件、锁集等）
    """
    
    def __init__(self, ccpg: CCPG, output_dir: str = "concord_output"):
        self.ccpg = ccpg
        self.output_dir = output_dir
        self.timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    
    def dump_all(self, project_name: str = "unknown"):
        """导出所有结果"""
        # 创建输出目录
        run_dir = Path(self.output_dir) / f"{project_name}_{self.timestamp}"
        run_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"\n导出结果到: {run_dir}")
        
        # 1. 统计信息
        self._dump_statistics(run_dir)
        
        # 2. 线程创建树
        self._dump_thread_tree(run_dir)
        
        # 3. 事件列表
        self._dump_events(run_dir)
        
        # 4. 锁集信息
        self._dump_locksets(run_dir)
        
        # 5. 数据竞争
        self._dump_races(run_dir)
        
        print(f"✓ 结果导出完成")
        
        return run_dir
    
    def _dump_statistics(self, run_dir: Path):
        """导出统计信息"""
        stats = self.ccpg.get_statistics()
        
        # 添加额外统计
        stats['cpg'] = {
            'nodes': self.ccpg.cpg.size()[0],
            'edges': self.ccpg.cpg.size()[1],
        }
        
        with open(run_dir / "statistics.json", 'w') as f:
            json.dump(stats, f, indent=2)
        
        # 生成可读文本
        with open(run_dir / "summary.txt", 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("ConCord 分析摘要\n")
            f.write("=" * 80 + "\n\n")
            
            f.write(f"CPG:\n")
            f.write(f"  节点: {stats['cpg']['nodes']}\n")
            f.write(f"  边:   {stats['cpg']['edges']}\n\n")
            
            f.write(f"CCPG:\n")
            f.write(f"  事件:     {stats['events']['total']}\n")
            f.write(f"  线程:     {stats['threads']['total']}\n")
            f.write(f"  同步对象: {stats['sync_objects']['locks'] + stats['sync_objects']['semaphores'] + stats['sync_objects']['barriers'] + stats['sync_objects']['condition_variables']}\n")
            f.write(f"  HB边:     {stats['happens_before']['edges']}\n\n")
            
            f.write(f"事件类型分布:\n")
            for event_type, count in sorted(stats['events']['by_type'].items(), 
                                           key=lambda x: -x[1])[:15]:
                f.write(f"  {event_type:30s}: {count:4d}\n")
    
    def _dump_thread_tree(self, run_dir: Path):
        """导出线程创建树（DOT格式）"""
        with open(run_dir / "thread-creation-tree.dot", 'w') as f:
            f.write("digraph ThreadCreationTree {\n")
            f.write("  node [shape=box];\n")
            
            for thread in self.ccpg.threads:
                label_parts = [
                    f"Thread: {thread.id}",
                    f"Events: {len(thread.events)}",
                ]
                
                if thread.entry_function:
                    label_parts.append(f"Entry: {thread.entry_function.get_signature()[:50]}")
                
                if thread.fork_event:
                    label_parts.append(f"Fork: {thread.fork_event.location}")
                
                if thread.join_event:
                    label_parts.append(f"Join: {thread.join_event.location}")
                
                label = "\\n".join(label_parts)
                f.write(f"  {thread.id} [label=\"{label}\"];\n")
            
            # 添加边
            for thread in self.ccpg.threads:
                if thread.parent:
                    f.write(f"  {thread.parent.id} -> {thread.id};\n")
            
            f.write("}\n")
    
    def _dump_events(self, run_dir: Path):
        """导出事件列表"""
        with open(run_dir / "events.txt", 'w') as f:
            f.write(f"总事件数: {len(self.ccpg.events)}\n\n")
            
            for event in self.ccpg.events:
                thread_id = event.thread.id if event.thread else 'None'
                f.write(f"{event.id}:\n")
                f.write(f"  类型: {event.type.value}\n")
                f.write(f"  位置: {event.location}\n")
                f.write(f"  线程: {thread_id}\n")
                if event.target:
                    f.write(f"  目标: {event.target}\n")
                if event.lockset:
                    f.write(f"  锁集: {event.lockset}\n")
                f.write(f"  读写: {'W' if event.is_write else 'R' if event.is_read else '-'}\n")
                f.write("\n")
    
    def _dump_locksets(self, run_dir: Path):
        """导出锁集信息"""
        with open(run_dir / "locksets.txt", 'w') as f:
            f.write(f"锁总数: {len(self.ccpg.locks)}\n\n")
            
            for lock_name, lock in self.ccpg.locks.items():
                f.write(f"锁: {lock_name}\n")
                f.write(f"  获取次数: {len(lock.acquire_events)}\n")
                f.write(f"  释放次数: {len(lock.release_events)}\n")
                
                if lock.acquire_events:
                    f.write(f"  获取位置:\n")
                    for acq in lock.acquire_events:
                        thread_id = acq.thread.id if acq.thread else '?'
                        f.write(f"    - {acq.location} [线程: {thread_id}]\n")
                
                if lock.release_events:
                    f.write(f"  释放位置:\n")
                    for rel in lock.release_events:
                        thread_id = rel.thread.id if rel.thread else '?'
                        f.write(f"    - {rel.location} [线程: {thread_id}]\n")
                
                f.write("\n")
    
    def _dump_races(self, run_dir: Path):
        """导出数据竞争"""
        print("  导出数据竞争报告...")
        races = self.ccpg.find_races()
        
        # 去重：按(location1, location2, variable)去重
        unique_races = self._deduplicate_races(races)
        
        print(f"  原始竞争: {len(races)} 处")
        print(f"  去重后:   {len(unique_races)} 处")
        
        # 导出JSON格式
        races_json = []
        for i, (e1, e2, var) in enumerate(unique_races, 1):
            races_json.append({
                'id': i,
                'variable': var,
                'location1': {
                    'file': e1.location.file,
                    'line': e1.location.line,
                    'function': e1.location.function,
                    'thread': e1.thread.id if e1.thread else 'unknown',
                    'access_type': 'write' if e1.is_write else 'read',
                    'lockset': list(e1.lockset) if e1.lockset else [],
                },
                'location2': {
                    'file': e2.location.file,
                    'line': e2.location.line,
                    'function': e2.location.function,
                    'thread': e2.thread.id if e2.thread else 'unknown',
                    'access_type': 'write' if e2.is_write else 'read',
                    'lockset': list(e2.lockset) if e2.lockset else [],
                },
            })
        
        with open(run_dir / "data_races.json", 'w') as f:
            json.dump(races_json, f, indent=2)
        
        # 导出文本格式
        with open(run_dir / "data_races.txt", 'w') as f:
            f.write(f"数据竞争报告\n")
            f.write(f"=" * 80 + "\n\n")
            f.write(f"检测到 {len(unique_races)} 处数据竞争（去重后）\n\n")
            
            for i, (e1, e2, var) in enumerate(unique_races, 1):
                f.write(f"[{i}] 变量: {var}\n")
                f.write(f"  位置1: {e1.location.file}:{e1.location.line} (in {e1.location.function})\n")
                f.write(f"    线程: {e1.thread.id if e1.thread else 'unknown'}\n")
                f.write(f"    访问: {'写' if e1.is_write else '读'}\n")
                f.write(f"    锁集: {e1.lockset if e1.lockset else '{}'}\n")
                f.write(f"  位置2: {e2.location.file}:{e2.location.line} (in {e2.location.function})\n")
                f.write(f"    线程: {e2.thread.id if e2.thread else 'unknown'}\n")
                f.write(f"    访问: {'写' if e2.is_write else '读'}\n")
                f.write(f"    锁集: {e2.lockset if e2.lockset else '{}'}\n")
                f.write("\n")
    
    def _deduplicate_races(self, races: List[Tuple[Event, Event, str]]) -> List[Tuple[Event, Event, str]]:
        """去重数据竞争
        
        去重策略：
        1. 按(file:line, file:line, variable)去重，忽略线程ID
        2. 这样同一代码位置在不同线程实例中的竞争只报告一次
        """
        seen = set()
        unique = []
        
        for e1, e2, var in races:
            # 创建位置键（忽略线程）
            loc1 = (e1.location.file, e1.location.line)
            loc2 = (e2.location.file, e2.location.line)
            
            # 规范化顺序
            if loc1 > loc2:
                loc1, loc2 = loc2, loc1
            
            key = (loc1, loc2, var)
            
            if key not in seen:
                seen.add(key)
                unique.append((e1, e2, var))
        
        return unique

