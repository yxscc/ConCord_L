#!/usr/bin/env python3
"""Fetch CVE metadata from NVD and scaffold per-CVE report folders."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import textwrap
import time
from pathlib import Path
from typing import Dict, Iterable, List, Optional

import requests


API_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"
DEFAULT_KEYWORDS = [
    "race condition",
    "concurrency",
    "deadlock",
    "use-after-free",
    "use after free",
    "lock",
    "synchronization",
]
DEFAULT_PRODUCTS = ["Linux Kernel", "MySQL", "Firefox"]
DEFAULT_OUTPUT = Path("concurrency_cve_reports")
ANALYSIS_TEMPLATE = textwrap.dedent(
    """\
    # {cve_id} 并发漏洞分析记录

    ## 1. 漏洞概述
    - 受影响组件：
    - 漏洞类型：
    - 关键同步原语：

    ## 2. 官方信息摘录
    （引用 summary.md 中的要点，用于进一步分析）

    ## 3. 同步逻辑重建
    - 线程/事件：
    - 共享资源：
    - 竞态窗口：

    ## 4. 失效模式分类
    - 错误同步范式：
    - 相关 DSL 抽象需求：

    ## 5. 参考链接
    -
    """
).strip()


class DateFilterRejected(Exception):
    """Raised when NVD returns 404 for date-filtered queries."""

    def __init__(self, url: str) -> None:
        super().__init__(url)
        self.url = url


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--product",
        dest="products",
        action="append",
        default=[],
        help="产品/项目关键词，可重复（默认: Linux Kernel, MySQL, Firefox）",
    )
    parser.add_argument(
        "--keyword",
        dest="keywords",
        action="append",
        default=[],
        help="并发相关关键词，可重复（默认包含 race condition 等）",
    )
    parser.add_argument(
        "--start",
        type=str,
        default=(dt.date.today() - dt.timedelta(days=365)).isoformat(),
        help="查询起始日期（ISO 8601, 默认过去一年）",
    )
    parser.add_argument(
        "--end",
        type=str,
        default=dt.date.today().isoformat(),
        help="查询结束日期（ISO 8601, 默认今天）",
    )
    parser.add_argument(
        "--results-per-page",
        type=int,
        default=200,
        help="每页最多返回数量（<=200），默认 200",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="输出目录（默认 concurrency_cve_reports）",
    )
    parser.add_argument(
        "--throttle",
        type=float,
        default=6.0,
        help="请求间隔秒数（NVD 未授权用户建议 >= 6s）",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=None,
        help="每个查询的最大分页数（用于调试）",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="仅打印将要处理的 CVE，不写入文件",
    )
    return parser.parse_args()


def iso_datetime(date_str: str) -> str:
    try:
        dt.datetime.fromisoformat(date_str)
    except ValueError as exc:
        raise SystemExit(f"无效日期格式: {date_str}") from exc
    # NVD API 2.0 要求包含时区偏移，使用 UTC
    return f"{date_str}T00:00:00.000 UTC+00:00"


def build_queries(products: Iterable[str], keywords: Iterable[str]) -> List[str]:
    products = list(products) or DEFAULT_PRODUCTS
    keywords = list(keywords) or DEFAULT_KEYWORDS
    queries: List[str] = []
    for product in products:
        for keyword in keywords:
            query = f"{product} {keyword}".strip()
            queries.append(query)
    return sorted(set(queries))


def build_headers() -> Dict[str, str]:
    headers = {
        "User-Agent": "ConCord-CVE-Fetcher/1.0 (+https://example.com)",
        "Accept": "application/json",
    }
    api_key = os.environ.get("NVD_API_KEY")
    if api_key:
        headers["apiKey"] = api_key
    return headers


def fetch_query(
    session: requests.Session,
    query: str,
    start_date: Optional[str],
    end_date: Optional[str],
    results_per_page: int,
    throttle: float,
    max_pages: Optional[int],
) -> List[Dict]:
    vulnerabilities: List[Dict] = []
    start_index = 0
    page_counter = 0
    while True:
        params = {
            "keywordSearch": query,
            "startIndex": start_index,
            "resultsPerPage": results_per_page,
        }
        if start_date and end_date:
            params["pubStartDate"] = start_date
            params["pubEndDate"] = end_date
        response = session.get(API_URL, params=params, timeout=30)
        if response.status_code == 429:
            retry_after = int(response.headers.get("Retry-After", throttle))
            time.sleep(max(retry_after, throttle))
            continue
        if response.status_code == 404 and start_date and end_date:
            raise DateFilterRejected(response.url)
        response.raise_for_status()
        data = response.json()
        items = data.get("vulnerabilities", [])
        vulnerabilities.extend(items)
        total = data.get("totalResults", 0)
        start_index += results_per_page
        page_counter += 1
        if max_pages and page_counter >= max_pages:
            break
        if start_index >= total:
            break
        time.sleep(throttle)
    return vulnerabilities


def collect_cves(args: argparse.Namespace) -> Dict[str, Dict]:
    queries = build_queries(args.products, args.keywords)
    print(f"[*] 即将执行 {len(queries)} 组查询")
    session = requests.Session()
    session.headers.update(build_headers())
    all_vulns: Dict[str, Dict] = {}
    start_iso = iso_datetime(args.start)
    end_iso = iso_datetime(args.end)
    start_date = dt.date.fromisoformat(args.start)
    end_date = dt.date.fromisoformat(args.end)
    for idx, query in enumerate(queries, 1):
        print(f"[+] 查询 {idx}/{len(queries)}: '{query}'")
        try:
            vulns = fetch_query(
                session,
                query,
                start_iso,
                end_iso,
                args.results_per_page,
                args.throttle,
                args.max_pages,
            )
        except DateFilterRejected as err:
            print(
                f"[!] 日期过滤被拒绝，改用无时间窗口查询: {err.url}",
                file=sys.stderr,
            )
            vulns = fetch_query(
                session,
                query,
                None,
                None,
                args.results_per_page,
                args.throttle,
                args.max_pages,
            )
        except requests.RequestException as exc:
            print(f"[!] 请求失败: {exc}", file=sys.stderr)
            continue
        for entry in vulns:
            cve_id = entry.get("cve", {}).get("id")
            if not cve_id:
                continue
            if not within_date_range(entry, start_date, end_date):
                continue
            if cve_id not in all_vulns:
                all_vulns[cve_id] = entry
        if args.throttle > 0:
            time.sleep(args.throttle)
    print(f"[*] 共收集 {len(all_vulns)} 个唯一 CVE")
    return all_vulns


def first_description(entry: Dict) -> str:
    for desc in entry.get("cve", {}).get("descriptions", []):
        if desc.get("lang") == "en":
            return desc.get("value", "")
    return ""


def extract_references(entry: Dict) -> List[str]:
    refs = []
    for ref in entry.get("cve", {}).get("references", []):
        url = ref.get("url")
        if url:
            refs.append(url)
    return refs


def extract_cwes(entry: Dict) -> List[str]:
    cwes = []
    for weakness in entry.get("cve", {}).get("weaknesses", []):
        for desc in weakness.get("description", []):
            if desc.get("lang") == "en":
                cwes.append(desc.get("value"))
    return cwes


def cvss_summary(entry: Dict) -> Optional[str]:
    metrics = entry.get("cve", {}).get("metrics", {})
    for version in ("cvssMetricV31", "cvssMetricV30", "cvssMetricV2"):
        metric_list = metrics.get(version)
        if not metric_list:
            continue
        metric = metric_list[0]
        base_score = metric.get("cvssData", {}).get("baseScore")
        severity = metric.get("cvssData", {}).get("baseSeverity")
        vector = metric.get("cvssData", {}).get("vectorString")
        if base_score is not None:
            return f"{version}: {base_score} ({severity}), vector={vector}"
    return None


def write_summary(entry: Dict, output_dir: Path) -> None:
    cve_id = entry.get("cve", {}).get("id", "UNKNOWN")
    summary_path = output_dir / "summary.md"
    description = first_description(entry)
    references = extract_references(entry)
    cwes = extract_cwes(entry)
    cvss = cvss_summary(entry)
    lines = [f"# {cve_id} 官方信息摘要", ""]
    if description:
        lines.extend(["## 描述", description, ""])
    if cwes:
        lines.extend(["## CWE", *[f"- {cwe}" for cwe in sorted(set(cwes))], ""])
    if cvss:
        lines.extend(["## CVSS", f"- {cvss}", ""])
    if references:
        lines.append("## 参考链接")
        lines.extend(f"- {url}" for url in references)
        lines.append("")
    summary_path.write_text("\n".join(lines), encoding="utf-8")


def write_metadata(entry: Dict, output_dir: Path) -> None:
    metadata_path = output_dir / "metadata.json"
    metadata_path.write_text(json.dumps(entry, indent=2, ensure_ascii=False), encoding="utf-8")


def ensure_analysis_template(cve_id: str, output_dir: Path) -> None:
    analysis_path = output_dir / "analysis.md"
    if analysis_path.exists():
        return
    analysis_path.write_text(ANALYSIS_TEMPLATE.format(cve_id=cve_id), encoding="utf-8")


def main() -> None:
    args = parse_args()
    entries = collect_cves(args)
    if args.dry_run:
        for cve_id in sorted(entries):
            print(cve_id)
        return

    output_root = args.output.resolve()
    output_root.mkdir(parents=True, exist_ok=True)
    for cve_id, entry in sorted(entries.items()):
        cve_dir = output_root / cve_id
        cve_dir.mkdir(parents=True, exist_ok=True)
        write_metadata(entry, cve_dir)
        write_summary(entry, cve_dir)
        ensure_analysis_template(cve_id, cve_dir)
        print(f"[✓] 写入 {cve_id} → {cve_dir}")


def parse_nvd_timestamp(value: Optional[str]) -> Optional[dt.datetime]:
    if not value:
        return None
    value = value.replace("Z", "+00:00")
    try:
        return dt.datetime.fromisoformat(value)
    except ValueError:
        return None


def within_date_range(entry: Dict, start_date: dt.date, end_date: dt.date) -> bool:
    published = parse_nvd_timestamp(entry.get("cve", {}).get("published"))
    last_modified = parse_nvd_timestamp(entry.get("cve", {}).get("lastModified"))
    candidate = published or last_modified
    if not candidate:
        return True
    day = candidate.date()
    return start_date <= day <= end_date


if __name__ == "__main__":
    main()
