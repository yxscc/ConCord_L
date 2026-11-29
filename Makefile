.PHONY: help tables study-tables eval-tables clean

help:
	@echo "ConGQL Replication Package - Available Targets:"
	@echo ""
	@echo "  make tables        - Reproduce all tables in Section 3 (Tables 2-6) and Section 5 (Tables 8-10)"
	@echo "  make study-tables  - Reproduce Empirical Study tables (Tables 2, 3, 4, 5, 6)"
	@echo "  make eval-tables   - Reproduce Evaluation tables (Section 5.1, Tables 8, 9, 10)"
	@echo "  make clean         - Remove Python bytecode caches"

tables: study-tables eval-tables

study-tables:
	python empirical_study/reproduce_study_tables.py

eval-tables:
	python evaluation/reproduce_eval_tables.py

clean:
	find . -type d -name "__pycache__" -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
