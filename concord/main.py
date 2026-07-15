#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ConCord 主程序入口（v4 DSL: topology + pattern）
"""
import argparse
import json
import os
import glob
import subprocess
import sys
import importlib.util
import time
from typing import List

# 将项目根目录添加到 PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from concord.cpg.cpg import CPG
from concord.parser.gremlin_ws_loader import GremlinWebSocketLoader

from concord.dsl.v4_parser import parse_v4_spec_file
from concord.dsl.v4_ast import Spec as V4Spec
from concord.acpg.v4_checker import V4PatternChecker
from concord.output.bug_report import ReportDumper, AnyBug

# Legacy imports (archived)
# from concord.legacy_archive.ccpg.ccpg_builder import CCPGBuilder

C_SOURCE_EXTENSIONS = (
    ".c",
    ".cc",
    ".cpp",
    ".cxx",
    ".h",
    ".hh",
    ".hpp",
    ".hxx",
)

C2GRAPH_SCRIPT_PATH = os.path.abspath(
    os.environ.get(
        "CONCORD_C2GRAPH_SCRIPT",
        os.path.join(os.path.dirname(__file__), '..', 'scripts', 'run_c2graph.sh'),
    )
)
C2GRAPH_CONFIG_PATH = os.path.abspath(
    os.environ.get(
        "CONCORD_C2GRAPH_CONFIG",
        os.path.join(os.path.dirname(__file__), '..', 'C2Graph', 'config.json'),
    )
)


def _read_text_head(path: str, limit: int = 8192) -> str:
    """
    读取文本文件头部用于 DSL 版本探测（避免全量读大文件）。
    """
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read(limit)
    except Exception:
        return ""


def _merge_v4_specs(specs: List[V4Spec]) -> V4Spec:
    merged = V4Spec()
    for s in specs:
        merged.topologies.extend(s.topologies)
        merged.patterns.extend(s.patterns)
    return merged



def run_c2graph(target_path: str) -> bool:
    """
    调用 C2Graph 生成 CPG。
    """
    target_path = os.path.abspath(target_path)
    if not os.path.exists(target_path):
        print(f"Error: Target path '{target_path}' does not exist.")
        return False
    if not (os.path.isfile(target_path) or os.path.isdir(target_path)):
        print(f"Error: Target path '{target_path}' is not a valid file or directory.")
        return False

    norm = target_path.rstrip(os.sep)
    project_dir = os.path.dirname(norm) + "/"
    concrete = os.path.basename(norm)
    print(f"Running C2Graph on target: {target_path}")

    try:
        with open(C2GRAPH_CONFIG_PATH, 'r') as f:
            original_config = json.load(f)
    except Exception as e:
        print(f"Error reading C2Graph config: {e}")
        return False

    new_config = original_config.copy()
    new_config['project'] = project_dir
    new_config['dir'] = concrete
    # C2Graph ProjectConfig 仅支持固定字段；移除历史遗留的未知字段，避免 JSON 反序列化失败
    if 'is_full_path' in new_config:
        new_config.pop('is_full_path', None)

    try:
        with open(C2GRAPH_CONFIG_PATH, 'w') as f:
            json.dump(new_config, f, indent=2)

        print("Executing C2Graph script...")
        t0 = time.perf_counter()
        # Removed capture_output=True to allow real-time output to terminal
        process = subprocess.run([C2GRAPH_SCRIPT_PATH], check=False)
        dt_s = time.perf_counter() - t0
        
        if process.returncode != 0:
            print(f"C2Graph execution failed with exit code {process.returncode}.")
            print(f"[Timing] C2Graph: {dt_s:.3f}s (failed)")
            return False
        
        print(f"[Timing] C2Graph: {dt_s:.3f}s")
        return True

    except subprocess.CalledProcessError as e:
        print("C2Graph execution failed.")
        print(e.stdout)
        return False
    except Exception as e:
        print(f"An error occurred during CPG generation: {e}")
        return False
    finally:
        with open(C2GRAPH_CONFIG_PATH, 'w') as f:
            json.dump(original_config, f, indent=2)
        print("C2Graph config restored.")


def load_query_def_from_file(filepath: str):
    """
    从指定的Python文件动态加载 define_query 函数 (Legacy)
    """
    filepath = os.path.abspath(filepath)
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"Query file not found: {filepath}")

    module_name = os.path.splitext(os.path.basename(filepath))[0]
    spec = importlib.util.spec_from_file_location(module_name, filepath)
    if spec is None:
        raise ImportError(f"Could not create module spec for {filepath}")
        
    query_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(query_module)
    
    if hasattr(query_module, 'define_query') and callable(query_module.define_query):
        return query_module.define_query
    else:
        raise AttributeError(f"'define_query' function not found or not callable in {filepath}")


def run_legacy_query(query_file: str, cpg: CPG):
    """
    运行旧版 Python 查询 (Legacy fallback) - DISABLED in v0.9 cleanup
    """
    print("\n[Legacy Mode] Legacy Python query support has been archived.")
    print("Please use DSL specs or migrate your query logic to concord.acpg.")
    sys.exit(1)


def main():
    """主函数入口"""
    parser = argparse.ArgumentParser(description="ConCord - A Concurrent Vulnerability Analyzer")
    parser.add_argument("-t", "--target", required=True, help="Path to the source code file or directory to analyze")
    parser.add_argument("-q", "--query", required=False, help="Path to the Python query definition file (legacy)")
    parser.add_argument("--spec", action="append", required=False, help="Path to the text DSL spec file (repeatable)")
    parser.add_argument(
        "--spec-dir",
        action="append",
        required=False,
        help='Directory containing text DSL spec files (loads "*.concord" files, repeatable)',
    )
    parser.add_argument(
        "--exclude-pattern",
        action="append",
        default=[],
        help="DSL pattern name to skip after loading specs (repeatable)",
    )
    parser.add_argument("--skip-c2graph", action="store_true", help="Skip running C2Graph and load existing CPG from server")
    
    args = parser.parse_args()
    t_total = time.perf_counter()
    
    target_file = os.path.abspath(args.target)
    query_file = os.path.abspath(args.query) if args.query else None
    spec_files: list[str] = []
    if args.spec:
        spec_files.extend([os.path.abspath(s) for s in args.spec])
    if args.spec_dir:
        for d in args.spec_dir:
            d = os.path.abspath(d)
            if not os.path.isdir(d):
                print(f"Error: --spec-dir is not a directory: {d}")
                sys.exit(2)
            spec_files.extend(sorted(glob.glob(os.path.join(d, "*.concord"))))
    
    seen = set()
    spec_files = [p for p in spec_files if not (p in seen or seen.add(p))]

    if not query_file and not spec_files:
        print("Error: You must provide either --query (Python) or --spec (text DSL).")
        sys.exit(2)
    
    print(f"Analyzing target: {target_file}")
    if spec_files:
        print(f"Using {len(spec_files)} DSL spec(s):")
        for s in spec_files:
            print(f"  - {s}")

    # 1. (可选) 运行 C2Graph 生成 CPG
    if not args.skip_c2graph:
        t0 = time.perf_counter()
        if not run_c2graph(target_file):
            sys.exit(1)
        print(f"[Timing] Step 0 (run_c2graph wrapper): {time.perf_counter() - t0:.3f}s")

    # 2. 从 Gremlin Server 加载 CPG
    config_path = C2GRAPH_CONFIG_PATH
    host = os.environ.get("CONCORD_GREMLIN_HOST")
    port_env = os.environ.get("CONCORD_GREMLIN_PORT")
    port = int(port_env) if port_env else None
    if not host or port is None:
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            host = host or config.get('host', 'localhost')
            port = port if port is not None else int(config.get('port', 7687))
        except Exception as e:
            print(f"Could not read Gremlin server config: {e}")
            print("Set CONCORD_GREMLIN_HOST/CONCORD_GREMLIN_PORT to use a remote Gremlin server without C2Graph/config.json.")
            sys.exit(1)

    loader = GremlinWebSocketLoader(host=host, port=port)
    try:
        print(f"\n[Step 1] Connecting to Gremlin Server at {host}:{port}...")
        t0 = time.perf_counter()
        if not loader.test_connection():
            print("✗ Connection failed. Please ensure Gremlin Server is running and accessible.")
            sys.exit(1)
        print("✓ Connection successful.")
        print(f"[Timing] Step 1 (test_connection): {time.perf_counter() - t0:.3f}s")

        print("\n[Step 2] Loading CPG from server...")
        t0 = time.perf_counter()
        cpg = loader.load_cpg()
        print(f"✓ CPG loaded ({cpg.size()[0]} nodes, {cpg.size()[1]} edges).")
        print(f"[Timing] Step 2 (load_cpg): {time.perf_counter() - t0:.3f}s")

        # 3. 运行 v4 DSL Pipeline (topology + pattern)
        if spec_files:
            print("\n[Step 3] Running v4 DSL Pipeline...")

            specs: list[V4Spec] = []
            for sp in spec_files:
                try:
                    print(f"  - Loading spec: {sp}")
                    specs.append(parse_v4_spec_file(sp))
                except Exception as e:
                    print(f"  x Failed to parse {sp}: {e}")

            if not specs:
                print("  x 未加载到任何可用的 v4 DSL 规范。")
                sys.exit(2)

            merged = _merge_v4_specs(specs)
            excluded_patterns = set(args.exclude_pattern or [])
            if excluded_patterns:
                before = len(merged.patterns)
                merged.patterns = [p for p in merged.patterns if p.name not in excluded_patterns]
                skipped = before - len(merged.patterns)
                print(f"  - Excluded patterns: {', '.join(sorted(excluded_patterns))} ({skipped} skipped)")
            print(f"  - Topologies: {len(merged.topologies)}")
            print(f"  - Patterns:   {len(merged.patterns)}")

            t0 = time.perf_counter()
            source_paths: list[str] = []
            if os.path.isfile(target_file):
                source_paths = [target_file]
            elif os.path.isdir(target_file):
                for root, _, files in os.walk(target_file):
                    for name in files:
                        if name.endswith(C_SOURCE_EXTENSIONS):
                            source_paths.append(os.path.join(root, name))
            checker = V4PatternChecker(cpg, merged, source_paths=source_paths)
            all_bugs: list[AnyBug] = checker.run()
            if all_bugs:
                print(f"  - Found {len(all_bugs)} violations.")

            print("\n[Step 4] Generating Reports...")
            dumper = ReportDumper()  # 使用环境变量 CONCORD_OUTPUT_DIR 或默认 concord_output
            dumper.dump_json(all_bugs)
            dumper.dump_sarif(all_bugs)

            print(f"\n[Timing] Total Pipeline: {time.perf_counter() - t0:.3f}s")
        elif query_file:
            # Fallback to legacy query mode
            run_legacy_query(query_file, cpg)

    except Exception as e:
        print(f"\n✗ An error occurred during analysis: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        if 'loader' in locals():
            loader.close()

    print(f"[Timing] TOTAL (main): {time.perf_counter() - t_total:.3f}s")


if __name__ == "__main__":
    main()
