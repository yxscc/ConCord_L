# ConCord Pattern Specs

Tracked ConCord DSL specs for evaluation and reproduction.

## Layout

- `linux_kernel/` — Linux kernel topology + 29 query specs (30 `.concord` files)
- `mysql/` — MySQL server topology + 4 query specs (5 `.concord` files)

## Usage

```bash
python3 concord/main.py -t /path/to/target.c --spec-dir specs/linux_kernel
python3 concord/main.py -t /path/to/target.c --spec-dir specs/mysql
```

See also `docs/DSL_SPEC.md` for DSL syntax and `docs/QUICK_RUN.md` for the full workflow.

## Note

Working copies under `experiments/recall/*/specs` remain gitignored with local eval artifacts.
This directory is the canonical, version-controlled spec set.
