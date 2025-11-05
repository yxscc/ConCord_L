#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ConCord 完整测试（带结果输出）

功能：
1. 构建CCPG
2. 检测数据竞争（去重+过滤）
3. 输出结果到文件
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from concord.parser import GremlinWebSocketLoader
from concord.ccpg import CCPGBuilder
from concord.output import ResultDumper


def main():
    print("=" * 80)
    print("  ConCord 完整测试（Aget bwritten）")
    print("=" * 80)
    
    loader = GremlinWebSocketLoader('211.71.15.47', 7687)
    
    try:
        # 1. 加载CPG
        print("\n[1/5] 加载CPG...")
        cpg = loader.load_cpg()
        print(f"✓ {cpg.size()[0]} 节点, {cpg.size()[1]} 边")
        
        # 2. 构建CCPG
        print("\n[2/5] 构建CCPG...")
        builder = CCPGBuilder(cpg)
        ccpg = builder.build()
        
        # 3. 数据竞争检测（去重版本）
        print("\n[3/5] 数据竞争检测（去重+过滤）...")
        
        # 关闭DEBUG输出
        import io
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            races_raw = ccpg.find_races()
            races_dedup = ccpg.find_races_deduplicated()
        finally:
            sys.stdout = old_stdout
        
        print(f"  原始竞争: {len(races_raw)} 处")
        print(f"  去重后:   {len(races_dedup)} 处")
        
        # 4. 结果分析
        print("\n[4/5] 结果分析...")
        
        # 按变量统计
        var_stats = {}
        for e1, e2, var in races_dedup:
            var_stats[var] = var_stats.get(var, 0) + 1
        
        print(f"  涉及变量数: {len(var_stats)}")
        print(f"\n  Top 10变量竞争:")
        for var, count in sorted(var_stats.items(), key=lambda x: -x[1])[:10]:
            print(f"    {var:20s}: {count:3d} 处")
        
        # bwritten分析
        bwritten_races = [(e1,e2,v) for e1,e2,v in races_dedup if v == 'bwritten']
        print(f"\n  bwritten竞争: {len(bwritten_races)} 处")
        
        if bwritten_races:
            print(f"\n  bwritten竞争详情:")
            for i, (e1, e2, var) in enumerate(bwritten_races, 1):
                t1_type = 'W' if e1.is_write else 'R'
                t2_type = 'W' if e2.is_write else 'R'
                print(f"    [{i}] {e1.location.file}:{e1.location.line}({t1_type}) <-> "
                      f"{e2.location.file}:{e2.location.line}({t2_type})")
            
            # 检查Signal.c:62
            signal62_races = [(e1,e2,v) for e1,e2,v in bwritten_races
                             if (e1.location.line == 62 and 'Signal' in e1.location.file) or
                                (e2.location.line == 62 and 'Signal' in e2.location.file)]
            
            if signal62_races:
                print(f"\n  ✓ 涉及Signal.c:62无锁读: {len(signal62_races)} 处")
        
        # 5. 导出结果
        print("\n[5/5] 导出结果...")
        dumper = ResultDumper(ccpg, output_dir="concord_output")
        output_path = dumper.dump_all(project_name="Aget")
        
        print(f"\n{'=' * 80}")
        print(f"  ✓ 测试成功！")
        print(f"{'=' * 80}")
        print(f"\n结果已保存到: {output_path}")
        print(f"\n关键文件:")
        print(f"  • summary.txt           - 分析摘要")
        print(f"  • data_races.txt        - 数据竞争报告（文本）")
        print(f"  • data_races.json       - 数据竞争报告（JSON）")
        print(f"  • thread-creation-tree.dot - 线程创建树")
        
        return True
        
    except Exception as e:
        print(f"\n✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        loader.close()


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

