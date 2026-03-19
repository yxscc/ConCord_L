# Patch Context: MYSQL-GH-1f66f950017c

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/1f66f950017c8ca0209f8cbb66ea99f96c63c5ab

### Commit Message
```
[PATCH] WL#16620 - JSON Relation Duality View Version-I
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

This WL implements JSON Relational Duality view feature for MySQL.
The JSON Relational Duality view feature dynamically presents
data from relational table as JSON documents. Consequently, data
can now be accessed and viewed as either relational tables or
JSON documents.

This commit specifically covers the implementation of the read-only
JSON Relational Duality view feature.

WL16620 is an Umbrella WL, following WLs implements the read-only
JSON Relational Duality View feature:

  *) WL#16616 - Implement DDL for Json Duality View

     This WL brings DDL support for JSON Relational Duality views
     in MySQL. It extends existing CREATE and ALTER view syntax.

     Syntax for views:

       CREATE [OR REPLACE] JSON [RELATIONAL] DUALITY VIEW
              [ALGORITHM = {UNDEFINED | MERGE | TEMPTABLE}]
              [DEFINER = user]
              [SQL SECU.... { DEFINER | INVOKER }]
              VIEW view_name AS select_statement
              [WITH [CASCADED | LOCAL] CHECK OPTION]

       ALTER [OR REPLACE] JSON [RELATIONAL] DUALITY VIEW
             [ALGORITHM = {UNDEFINED | MERGE | TEMPTABLE}]
             [DEFINER = user]
             [SQL SECU.... { DEFINER | INVOKER }]
             VIEW view_name AS select_statement
             [WITH [CASCADED | LOCAL] CHECK OPTION]

     To ensure consistent JSON document generation and also to support
     DML later on JSON document, this WL implements set of syntax
     and semantic rules for the JSON Relational Duality Views.

     Additionally, WL extends SHOW CREATE VIEW and DROP VIEW support
     for JSON Relational Duality views.

     Furthermore, a new JSON creation function JSON_DUALITY_OBJECT()
     is introduced with TAG support and NULL (i.e. NULL ON NULL
     or ABSENT ON NULL) handling support for the JSON_ARRAYAGG()
     is introduced.

     Authors: Tarang Ranpara 
```

### File: `mysql-test/include/excludenoskip.list`

**Changed lines:**
```diff
+
+# 43. Skip tests which expect DML support on JSON duality view.
+not_have_jdv_dml.inc
```

### File: `mysql-test/include/not_have_jdv_dml.inc`

**Changed lines:**
```diff
+--disable_query_log
+--let $_jdv_dml_not_available_error= convert_error(ER_JDV_FEATURE_EDITION_LIMIT)
+CREATE TABLE __jdv_tab(f1 INT PRIMARY KEY);
+CREATE OR REPLACE JSON DUALITY VIEW __jdv_dv AS SELECT JSON_DUALITY_OBJECT(WITH (INSERT, UPDATE, DELETE) "_id" : f1) FROM __jdv_tab;
+--error 0, $_jdv_dml_not_available_error
+INSERT INTO __jdv_dv VALUES('{ "_id" : 1 }');
+--let $_ins_error= query_get_value(SHOW ERRORS, Code, 1)
+DROP VIEW __jdv_dv;
+DROP TABLE __jdv_tab;
+--enable_query_log
+if ($_ins_error != $_jdv_dml_not_available_error)
+{
+  --skip DML on JSON duality view is supported
+}
+
+
```

### File: `mysql-test/mysql-test-run.pl`

**Changed lines:**
```diff
+  jdv
```

### File: `mysql-test/r/dd_is_compatibility_ci.result`

**Changed lines:**
```diff
+JSON_DUALITY_VIEWS
+JSON_DUALITY_VIEW_COLUMNS
+JSON_DUALITY_VIEW_LINKS
+JSON_DUALITY_VIEW_TABLES
```

### File: `mysql-test/r/dd_is_compatibility_cs.result`

**Changed lines:**
```diff
+JSON_DUALITY_VIEWS
+JSON_DUALITY_VIEW_COLUMNS
+JSON_DUALITY_VIEW_LINKS
+JSON_DUALITY_VIEW_TABLES
```

### File: `mysql-test/r/information_schema_ci.result`

**Changed lines:**
```diff
+JSON_DUALITY_VIEWS
+JSON_DUALITY_VIEW_COLUMNS
+JSON_DUALITY_VIEW_LINKS
+JSON_DUALITY_VIEW_TABLES
+JSON_DUALITY_VIEWS	TABLE_NAME	select
+JSON_DUALITY_VIEW_COLUMNS	TABLE_NAME	select
+JSON_DUALITY_VIEW_LINKS	TABLE_NAME	select
+JSON_DUALITY_VIEW_TABLES	TABLE_NAME	select
-information_schema	49
+information_schema	53
-varchar(7)	information_schema.INNODB_TABLESPACES_BRIEF,information_schema.ST_UNITS_OF_MEASURE,information_schema.VIEWS	3
+varchar(7)	information_schema.INNODB_TABLESPACES_BRIEF,information_schema.JSON_DUALITY_VIEWS,information_schema.JSON_DUALITY_VIEWS,information_schema.ST_UNITS_OF_MEASURE,information_schema.VIEWS	5
+JSON_DUALITY_VIEWS	information_schema.JSON_DUALITY_VIEWS	1
+JSON_DUALITY_VIEW_COLUMNS	information_schema.JSON_DUALITY_VIEW_COLUMNS	1
+JSON_DUALITY_VIEW_LINKS	information_schema.JSON_DUALITY_VIEW_LINKS	1
+JSON_DUALITY_VIEW_TABLES	information_schema.JSON_DUALITY_VIEW_TABLES	1
-SCHEMATA_EXTENSIONS	information_schema.SCHEMATA_EXTENSIONS	1
-USER_ATTRIBUTES	information_schema.USER_ATTRIBUTES	1
+JSON_DUALITY_VIEWS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_COLUMNS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_LINKS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_TABLES	TABLE_SCHEMA
+JSON_DUALITY_VIEWS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_COLUMNS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_LINKS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_TABLES	TABLE_SCHEMA
```

### File: `mysql-test/r/information_schema_cs.result`

**Changed lines:**
```diff
+JSON_DUALITY_VIEWS
+JSON_DUALITY_VIEW_COLUMNS
+JSON_DUALITY_VIEW_LINKS
+JSON_DUALITY_VIEW_TABLES
+JSON_DUALITY_VIEWS	TABLE_NAME	select
+JSON_DUALITY_VIEW_COLUMNS	TABLE_NAME	select
+JSON_DUALITY_VIEW_LINKS	TABLE_NAME	select
+JSON_DUALITY_VIEW_TABLES	TABLE_NAME	select
-information_schema	49
+information_schema	53
-varchar(7)	information_schema.INNODB_TABLESPACES_BRIEF,information_schema.ST_UNITS_OF_MEASURE,information_schema.VIEWS	3
+varchar(7)	information_schema.INNODB_TABLESPACES_BRIEF,information_schema.JSON_DUALITY_VIEWS,information_schema.JSON_DUALITY_VIEWS,information_schema.ST_UNITS_OF_MEASURE,information_schema.VIEWS	5
+JSON_DUALITY_VIEWS	information_schema.JSON_DUALITY_VIEWS	1
+JSON_DUALITY_VIEW_COLUMNS	information_schema.JSON_DUALITY_VIEW_COLUMNS	1
+JSON_DUALITY_VIEW_LINKS	information_schema.JSON_DUALITY_VIEW_LINKS	1
+JSON_DUALITY_VIEW_TABLES	information_schema.JSON_DUALITY_VIEW_TABLES	1
-SCHEMATA_EXTENSIONS	information_schema.SCHEMATA_EXTENSIONS	1
-USER_ATTRIBUTES	information_schema.USER_ATTRIBUTES	1
+JSON_DUALITY_VIEWS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_COLUMNS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_LINKS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_TABLES	TABLE_SCHEMA
+JSON_DUALITY_VIEWS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_COLUMNS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_LINKS	TABLE_SCHEMA
+JSON_DUALITY_VIEW_TABLES	TABLE_SCHEMA
```

### File: `mysql-test/r/information_schema_keywords.result`

**Changed lines:**
```diff
+ABSENT	0
+DUALITY	0
+RELATIONAL	0
```

### File: `mysql-test/r/mysqlshow_ci.result`

**Changed lines:**
```diff
+| JSON_DUALITY_VIEW_COLUMNS             |
+| JSON_DUALITY_VIEW_LINKS               |
+| JSON_DUALITY_VIEW_TABLES              |
+| JSON_DUALITY_VIEWS                    |
+| JSON_DUALITY_VIEW_COLUMNS             |
+| JSON_DUALITY_VIEW_LINKS               |
+| JSON_DUALITY_VIEW_TABLES              |
+| JSON_DUALITY_VIEWS                    |
```

### File: `mysql-test/r/mysqlshow_cs.result`

**Changed lines:**
```diff
+| JSON_DUALITY_VIEWS                    |
+| JSON_DUALITY_VIEW_COLUMNS             |
+| JSON_DUALITY_VIEW_LINKS               |
+| JSON_DUALITY_VIEW_TABLES              |
+| JSON_DUALITY_VIEWS                    |
+| JSON_DUALITY_VIEW_COLUMNS             |
+| JSON_DUALITY_VIEW_LINKS               |
+| JSON_DUALITY_VIEW_TABLES              |
```

### File: `mysql-test/suite/funcs_1/r/is_columns_is_ci.result`

**Changed lines:**
```diff
+def	information_schema	JSON_DUALITY_VIEWS	TABLE_CATALOG	1	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	TABLE_SCHEMA	2	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	TABLE_NAME	3	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	DEFINER	4	NULL	YES	varchar	288	864	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(288)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	SECURITY_TYPE	5	NULL	YES	varchar	7	21	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(7)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	JSON_COLUMN_NAME	6	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ROOT_TABLE_CATALOG	7	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ROOT_TABLE_SCHEMA	8	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ROOT_TABLE_NAME	9	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ALLOW_INSERT	10	NULL	YES	varchar	4	12	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(4)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ALLOW_UPDATE	11	NULL	YES	varchar	4	12	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(4)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ALLOW_DELETE	12	NULL	YES	varchar	4	12	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(4)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	READ_ONLY	13	NULL	YES	varchar	4	12	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(4)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	STATUS	14		NO	varchar	7	21	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(7)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	TABLE_CATALOG	1	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	TABLE_SCHEMA	2	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	TABLE_NAME	3	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_TABLE_CATALOG	4	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_TABLE_SCHEMA	5	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_TABLE_NAME	6	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	IS_ROOT_TABLE	7	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_TABLE_ID	8	NULL	YES	int	NULL	NULL	10	0	NULL	NULL	NULL	int			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_COLUMN_NAME	9	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	JSON_KEY_NAME	10	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	ALLOW_INSERT	11	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	ALLOW_UPDATE	12	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	ALLOW_DELETE	13	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	READ_ONLY	14	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	TABLE_CATALOG	1	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	TABLE_SCHEMA	2	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	TABLE_NAME	3	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	PARENT_TABLE_CATALOG	4	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	PARENT_TABLE_SCHEMA	5	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	PARENT_TABLE_NAME	6	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	CHILD_TABLE_CATALOG	7	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	CHILD_TABLE_SCHEMA	8	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	CHILD_TABLE_NAME	9	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	PARENT_COLUMN_NAME	10	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	CHILD_COLUMN_NAME	11	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	JOIN_TYPE	12	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	JSON_KEY_NAME	13	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	TABLE_CATALOG	1	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	TABLE_SCHEMA	2	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	TABLE_NAME	3	NULL	YES	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	REFERENCED_TABLE_CATALOG	4	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	REFERENCED_TABLE_SCHEMA	5	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	REFERENCED_TABLE_NAME	6	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_as_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	WHERE_CLAUSE	7	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	ALLOW_INSERT	8	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	ALLOW_UPDATE	9	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
... (truncated)
```

### File: `mysql-test/suite/funcs_1/r/is_columns_is_cs.result`

**Changed lines:**
```diff
+def	information_schema	JSON_DUALITY_VIEWS	TABLE_CATALOG	1	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	TABLE_SCHEMA	2	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	TABLE_NAME	3	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	DEFINER	4	NULL	YES	varchar	288	864	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(288)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	SECURITY_TYPE	5	NULL	YES	varchar	7	21	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(7)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	JSON_COLUMN_NAME	6	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ROOT_TABLE_CATALOG	7	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ROOT_TABLE_SCHEMA	8	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ROOT_TABLE_NAME	9	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ALLOW_INSERT	10	NULL	YES	varchar	4	12	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(4)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ALLOW_UPDATE	11	NULL	YES	varchar	4	12	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(4)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	ALLOW_DELETE	12	NULL	YES	varchar	4	12	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(4)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	READ_ONLY	13	NULL	YES	varchar	4	12	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(4)			select			NULL
+def	information_schema	JSON_DUALITY_VIEWS	STATUS	14		NO	varchar	7	21	NULL	NULL	NULL	utf8mb3	utf8mb3_general_ci	varchar(7)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	TABLE_CATALOG	1	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	TABLE_SCHEMA	2	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	TABLE_NAME	3	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_TABLE_CATALOG	4	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_TABLE_SCHEMA	5	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_TABLE_NAME	6	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	IS_ROOT_TABLE	7	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_TABLE_ID	8	NULL	YES	int	NULL	NULL	10	0	NULL	NULL	NULL	int			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	REFERENCED_COLUMN_NAME	9	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	JSON_KEY_NAME	10	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	ALLOW_INSERT	11	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	ALLOW_UPDATE	12	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	ALLOW_DELETE	13	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_COLUMNS	READ_ONLY	14	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	TABLE_CATALOG	1	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	TABLE_SCHEMA	2	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	TABLE_NAME	3	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	PARENT_TABLE_CATALOG	4	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	PARENT_TABLE_SCHEMA	5	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	PARENT_TABLE_NAME	6	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	CHILD_TABLE_CATALOG	7	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	CHILD_TABLE_SCHEMA	8	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	CHILD_TABLE_NAME	9	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	PARENT_COLUMN_NAME	10	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	CHILD_COLUMN_NAME	11	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	JOIN_TYPE	12	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_LINKS	JSON_KEY_NAME	13	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	TABLE_CATALOG	1	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	TABLE_SCHEMA	2	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	TABLE_NAME	3	NULL	NO	varchar	64	192	NULL	NULL	NULL	utf8mb3	utf8mb3_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	REFERENCED_TABLE_CATALOG	4	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	REFERENCED_TABLE_SCHEMA	5	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	REFERENCED_TABLE_NAME	6	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_bin	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	WHERE_CLAUSE	7	NULL	YES	varchar	64	256	NULL	NULL	NULL	utf8mb4	utf8mb4_0900_ai_ci	varchar(64)			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	ALLOW_INSERT	8	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
+def	information_schema	JSON_DUALITY_VIEW_TABLES	ALLOW_UPDATE	9	NULL	YES	tinyint	NULL	NULL	3	0	NULL	NULL	NULL	tinyint			select			NULL
... (truncated)
```

### File: `mysql-test/suite/funcs_1/r/is_tables_is.result`

**Changed lines:**
```diff
+TABLE_NAME	JSON_DUALITY_VIEWS
+TABLE_TYPE	SYSTEM VIEW
+ENGINE	NULL
+VERSION	10
+ROW_FORMAT	NULL
+TABLE_ROWS	#TBLR#
+AVG_ROW_LENGTH	#ARL#
+DATA_LENGTH	#DL#
+MAX_DATA_LENGTH	#MDL#
+INDEX_LENGTH	#IL#
+DATA_FREE	#DF#
+AUTO_INCREMENT	#AI#
+CREATE_TIME	#CRT#
+UPDATE_TIME	#UT#
+CHECK_TIME	#CT#
+TABLE_COLLATION	NULL
+CHECKSUM	NULL
+CREATE_OPTIONS	#CO#
+TABLE_COMMENT	#TC#
+user_comment	
+Separator	-----------------------------------------------------
+TABLE_CATALOG	def
+TABLE_SCHEMA	information_schema
+TABLE_NAME	JSON_DUALITY_VIEW_COLUMNS
+TABLE_TYPE	SYSTEM VIEW
+ENGINE	NULL
+VERSION	10
+ROW_FORMAT	NULL
+TABLE_ROWS	#TBLR#
+AVG_ROW_LENGTH	#ARL#
+DATA_LENGTH	#DL#
+MAX_DATA_LENGTH	#MDL#
+INDEX_LENGTH	#IL#
+DATA_FREE	#DF#
+AUTO_INCREMENT	#AI#
+CREATE_TIME	#CRT#
+UPDATE_TIME	#UT#
+CHECK_TIME	#CT#
+TABLE_COLLATION	NULL
+CHECKSUM	NULL
+CREATE_OPTIONS	#CO#
+TABLE_COMMENT	#TC#
+user_comment	
+Separator	-----------------------------------------------------
+TABLE_CATALOG	def
+TABLE_SCHEMA	information_schema
+TABLE_NAME	JSON_DUALITY_VIEW_LINKS
+TABLE_TYPE	SYSTEM VIEW
+ENGINE	NULL
+VERSION	10
... (truncated)
```

### File: `mysql-test/suite/information_schema/include/i_s_schema_assert_and_fill_table_names.inc`

**Changed lines:**
```diff
+  ('JSON_DUALITY_VIEW_COLUMNS'),
+  ('JSON_DUALITY_VIEW_LINKS'),
+  ('JSON_DUALITY_VIEW_TABLES'),
+  ('JSON_DUALITY_VIEWS'),
```

### File: `mysql-test/suite/information_schema/include/i_s_schema_dump_table_defs_debug.inc`

**Changed lines:**
```diff
+let $WHERE_COND = AND TABLE_NAME='JSON_DUALITY_VIEW_COLUMNS';
+replace_regex /(cat|sch|tbl).name COLLATE utf8mb3_tolower_ci/\1.name/
+              /columns.referenced_table_(catalog|schema|name) COLLATE utf8mb4_(0900_as_ci|bin)/columns.referenced_table_\1/;
+let $str = `$SELECT_CMD $WHERE_COND`;
+echo $str;
+eval INSERT INTO I_S_check_table(t) VALUES ("$str");
+
+let $WHERE_COND = AND TABLE_NAME='JSON_DUALITY_VIEW_LINKS';
+replace_regex /(cat|sch|tbl).name COLLATE utf8mb3_tolower_ci/\1.name/
+              /links.(parent|child)_table_(catalog|schema|name) COLLATE utf8mb4_(0900_as_ci|bin)/links.\1_table_\2/;
+let $str = `$SELECT_CMD $WHERE_COND`;
+echo $str;
+eval INSERT INTO I_S_check_table(t) VALUES ("$str");
+
+let $WHERE_COND = AND TABLE_NAME='JSON_DUALITY_VIEW_TABLES';
+replace_regex /(cat|sch|tbl).name COLLATE utf8mb3_tolower_ci/\1.name/
+              /tables.referenced_table_(catalog|schema|name) COLLATE utf8mb4_(0900_as_ci|bin)/tables.referenced_table_\1/;
+let $str = `$SELECT_CMD $WHERE_COND`;
+echo $str;
+eval INSERT INTO I_S_check_table(t) VALUES ("$str");
+
+let $WHERE_COND = AND TABLE_NAME='JSON_DUALITY_VIEWS';
+replace_regex /(cat|sch|tbl).name COLLATE utf8mb3_tolower_ci/\1.name/
+              /COLLATE utf8mb4_(0900_as_ci|bin) AS ROOT_TABLE_(CATALOG|SCHEMA|NAME)/AS ROOT_TABLE_\2/;
+
+let $str = `$SELECT_CMD $WHERE_COND`;
+echo $str;
+eval INSERT INTO I_S_check_table(t) VALUES ("$str");
+
```

### File: `mysql-test/suite/information_schema/r/i_s_schema_definition_debug.result`

**Changed lines:**
```diff
-include/assert.inc [There are 46 system views.]
-include/assert.inc [There are 46 I_S system views in total.]
+include/assert.inc [There are 50 system views.]
+include/assert.inc [There are 50 I_S system views in total.]
-Current I_S_VERSION=90300
+Current I_S_VERSION=90400
+CREATE OR REPLACE DEFINER=`mysql.infoschema`@`localhost` VIEW information_schema.JSON_DUALITY_VIEW_COLUMNS AS SELECT 
+  cat.name AS TABLE_CATALOG,
+  sch.name AS TABLE_SCHEMA,
+  tbl.name AS TABLE_NAME,
+  columns.referenced_table_catalog AS REFERENCED_TABLE_CATALOG,
+  columns.referenced_table_schema AS REFERENCED_TABLE_SCHEMA,
+  columns.referenced_table_name AS REFERENCED_TABLE_NAME,
+  columns.is_root_table AS IS_ROOT_TABLE,
+  columns.referenced_table_id AS REFERENCED_TABLE_ID,
+  columns.referenced_column_name AS REFERENCED_COLUMN_NAME,
+  columns.json_key_name AS JSON_KEY_NAME,
+  columns.allow_insert AS ALLOW_INSERT,
+  columns.allow_update AS ALLOW_UPDATE,
+  columns.allow_delete AS ALLOW_DELETE,
+  columns.read_only AS READ_ONLY FROM 
+  mysql.tables tbl
+  JOIN mysql.schemata sch ON tbl.schema_id=sch.id
+  JOIN mysql.catalogs cat ON cat.id=sch.catalog_id
+  JOIN JSON_TABLE(GET_JDV_PROPERTY_KEY_VALUE(sch.name, tbl.name, GET_DD_PROPERTY_KEY_VALUE(tbl.options, 'view_valid'), 'JSON_DUALITY_VIEW_COLUMNS'), '$.entries[*]'   COLUMNS (     referenced_table_id INT PATH '$.referenced_table_id',     referenced_table_catalog VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.referenced_table_catalog',     referenced_table_schema VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.referenced_table_schema',     referenced_table_name VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.referenced_table_name',     is_root_table TINYINT PATH '$.is_root_table',     referenced_column_name VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.referenced_column_name',     json_key_name VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.json_key_name',     allow_insert TINYINT PATH '$.allow_insert',     allow_update TINYINT PATH '$.allow_update',     allow_delete TINYINT PATH '$.allow_delete',     read_only TINYINT PATH '$.read_only'   ) ) AS columns WHERE 
+  CAN_ACCESS_VIEW(sch.name, tbl.name, tbl.view_definer, tbl.options)
+  AND CAN_ACCESS_COLUMN(columns.referenced_table_schema, columns.referenced_table_name, columns.referenced_column_name)
+  AND tbl.type = 'VIEW'
+  AND GET_DD_PROPERTY_KEY_VALUE(tbl.options, 'view_type') = 'JSON_DUALITY'
+
+INSERT INTO I_S_check_table(t) VALUES ("CREATE OR REPLACE DEFINER=`mysql.infoschema`@`localhost` VIEW information_schema.JSON_DUALITY_VIEW_COLUMNS AS SELECT 
+  cat.name AS TABLE_CATALOG,
+  sch.name AS TABLE_SCHEMA,
+  tbl.name AS TABLE_NAME,
+  columns.referenced_table_catalog AS REFERENCED_TABLE_CATALOG,
+  columns.referenced_table_schema AS REFERENCED_TABLE_SCHEMA,
+  columns.referenced_table_name AS REFERENCED_TABLE_NAME,
+  columns.is_root_table AS IS_ROOT_TABLE,
+  columns.referenced_table_id AS REFERENCED_TABLE_ID,
+  columns.referenced_column_name AS REFERENCED_COLUMN_NAME,
+  columns.json_key_name AS JSON_KEY_NAME,
+  columns.allow_insert AS ALLOW_INSERT,
+  columns.allow_update AS ALLOW_UPDATE,
+  columns.allow_delete AS ALLOW_DELETE,
+  columns.read_only AS READ_ONLY FROM 
+  mysql.tables tbl
+  JOIN mysql.schemata sch ON tbl.schema_id=sch.id
+  JOIN mysql.catalogs cat ON cat.id=sch.catalog_id
+  JOIN JSON_TABLE(GET_JDV_PROPERTY_KEY_VALUE(sch.name, tbl.name, GET_DD_PROPERTY_KEY_VALUE(tbl.options, 'view_valid'), 'JSON_DUALITY_VIEW_COLUMNS'), '$.entries[*]'   COLUMNS (     referenced_table_id INT PATH '$.referenced_table_id',     referenced_table_catalog VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.referenced_table_catalog',     referenced_table_schema VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.referenced_table_schema',     referenced_table_name VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.referenced_table_name',     is_root_table TINYINT PATH '$.is_root_table',     referenced_column_name VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.referenced_column_name',     json_key_name VARCHAR(64) CHARACTER SET utf8mb4 PATH '$.json_key_name',     allow_insert TINYINT PATH '$.allow_insert',     allow_update TINYINT PATH '$.allow_update',     allow_delete TINYINT PATH '$.allow_delete',     read_only TINYINT PATH '$.read_only'   ) ) AS columns WHERE 
+  CAN_ACCESS_VIEW(sch.name, tbl.name, tbl.view_definer, tbl.options)
... (truncated)
```

### File: `mysql-test/suite/information_schema/r/information_schema_db.result`

**Changed lines:**
```diff
+JSON_DUALITY_VIEWS
+JSON_DUALITY_VIEW_COLUMNS
+JSON_DUALITY_VIEW_LINKS
+JSON_DUALITY_VIEW_TABLES
```

### File: `mysql-test/suite/information_schema/t/i_s_schema_definition_debug.test`

**Changed lines:**
```diff
-let $expected_system_view_count = 46;
+let $expected_system_view_count = 50;
+INSERT INTO I_S_published_schema
+         VALUES ('90400', '90400', 0,
+                 'd5c7a6c854f676b1f8e096728c7d178225a745d172a4bcbca6536a7e807ffe26');
+INSERT INTO I_S_published_schema
+         VALUES ('90400', '90400', 1,
+                 '027170b29c123596a675415c0e95542856cdd7bb837da87a74ce3c9bff8103fd');
```

### File: `mysql-test/suite/jdv/r/jdv_ddl.result`

**Changed lines:**
```diff
+CREATE TABLE T1 (
+C1 INT PRIMARY KEY,
+C2 INT
+);
+CREATE TABLE T2 (
+C1 INT PRIMARY KEY,
+C2 INT REFERENCES T1(C1)
+);
+CREATE VIEW V AS SELECT * FROM T1;
+# Requirements for view name: It should be a valid Identifier name.
+# Using keyword as a identifier name
+CREATE JSON DUALITY VIEW SELECT AS
+SELECT JSON_DUALITY_OBJECT(
+"_id" : C1,
+"C2" : C2
+)
+FROM T1;
+ERROR 42000: You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'SELECT AS
+SELECT JSON_DUALITY_OBJECT(
+"_id" : C1,
+"C2" : C2
+)
+FROM T1' at line 1
+CREATE JSON DUALITY VIEW
+abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklm
+AS SELECT JSON_DUALITY_OBJECT(
+"_id" : C1,
+"C2" : C2
+)
+FROM T1;
+ERROR 42000: Identifier name 'abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklm' is too long
+CREATE JSON DUALITY VIEW dv1
+AS SELECT JSON_DUALITY_OBJECT(
+"_id" : C1,
+"C2" : C2
+)
+FROM T1;
+# Name conflict handling for view name
+CREATE JSON DUALITY VIEW dv1
+AS SELECT JSON_DUALITY_OBJECT(
+"_id" : C1
+)
+FROM T1;
+ERROR 42S01: Table 'dv1' already exists
+CREATE JSON DUALITY VIEW V
+AS SELECT JSON_DUALITY_OBJECT(
+"_id" : C1
+)
+FROM T1;
+ERROR 42S01: Table 'V' already exists
... (truncated)
```

### File: `mysql-test/suite/jdv/r/jdv_dml.result`

**Changed lines:**
```diff
+CREATE TABLE t1(t1c1 INT PRIMARY KEY, t1c2 INT);
+INSERT INTO t1 VALUES (0,0), (1,1), (2,2);
+CREATE JSON DUALITY VIEW dv0 AS
+SELECT JSON_DUALITY_OBJECT(
+WITH (INSERT, UPDATE, DELETE)
+"_id" : t1c1,
+"kt1c2" : t1c2)
+FROM t1;
+SELECT * FROM dv0;
+data
+{"_id": 0, "kt1c2": 0, "_metadata": {"etag": "7120281344652076322"}}
+{"_id": 1, "kt1c2": 1, "_metadata": {"etag": "16927677231443708220"}}
+{"_id": 2, "kt1c2": 2, "_metadata": {"etag": "13004248409575512764"}}
+INSERT INTO dv0 VALUES ('{ "_id": 3, "kt1c2": 3}');
+ERROR HY000: Feature not available in this edition.
+UPDATE dv0 SET data = JSON_REPLACE(data, '$."kt1c2"', 6)
+WHERE data->'$._id' = 2;
+ERROR HY000: Feature not available in this edition.
+DELETE FROM dv0 WHERE data->'$._id' = 2;
+ERROR HY000: Feature not available in this edition.
+DROP VIEW dv0;
+DROP TABLE t1;
+#
+# Bug#37943451: sql_union.cc:503: bool Query_expression::optimize(THD *,
+#  TABLE *, bool): Assertion `is_prepared() && !is_optimized()'
+#
+CREATE TABLE t1(id INT PRIMARY KEY, x INT, y INT);
+INSERT INTO t1 VALUES (1,2,3), (2,3,4), (3,4,5);
+CREATE JSON DUALITY VIEW v1 AS SELECT
+JSON_DUALITY_OBJECT(
+WITH(UPDATE, DELETE, INSERT)
+'_id' : id,
+'x' : x,
+'y' : y)
+FROM t1;
+UPDATE v1,t1 SET DATA = '{"_id":1, "x":100, "y":200}' WHERE data->'$._id' = 1;
+ERROR HY000: Feature not available in this edition.
+DROP VIEW v1;
+DROP TABLE t1;
```

### File: `mysql-test/suite/jdv/r/jdv_etag_select.result`

**Changed lines:**
```diff
+CREATE DATABASE DB1;
+USE DB1;
+CREATE TABLE `t1x` (
+`T1C1` int NOT NULL AUTO_INCREMENT,
+`T1C2` float DEFAULT NULL,
+PRIMARY KEY (`T1C1`)
+);
+CREATE TABLE `t2x` (
+`T2C1` int NOT NULL,
+`T2C2` double DEFAULT NULL,
+PRIMARY KEY (`T2C1`),
+CONSTRAINT `t2x_ibfk_1` FOREIGN KEY (`T2C1`) REFERENCES `t1x` (`T1C1`)
+);
+INSERT INTO t1x VALUES (1, 1.1), (2, 2.1), (3, 3.1);
+INSERT INTO t2x VALUES (1, 1.1), (2, 2.1), (3, 3.1);
+CREATE JSON RELATIONAL DUALITY VIEW `dv_float`
+AS SELECT JSON_DUALITY_OBJECT(
+'_id':`t1x`.`T1C1`,
+'T1C2':`t1x`.`T1C2`,
+'T2X':(
+SELECT JSON_ARRAYAGG(
+JSON_DUALITY_OBJECT(
+'T2C1':`t2x`.`T2C1`,
+'T2C2':`t2x`.`T2C2`
+                )
+) FROM `t2x` WHERE (`t2x`.`T2C1` = `t1x`.`T1C1`)
+)
+) AS `Name_exp_1` from `t1x`;
+"way-1:  Explicit function call"
+SELECT data FROM dv_float;
+data
+{"T2X": [{"T2C1": 1, "T2C2": 1.1}], "_id": 1, "T1C2": 1.100000023841858, "_metadata": {"etag": "15044137258542924868"}}
+{"T2X": [{"T2C1": 2, "T2C2": 2.1}], "_id": 2, "T1C2": 2.0999999046325684, "_metadata": {"etag": "6853536288757443536"}}
+{"T2X": [{"T2C1": 3, "T2C2": 3.1}], "_id": 3, "T1C2": 3.0999999046325684, "_metadata": {"etag": "1212972071371095630"}}
+"way-2: Make above function implicit during JDV SELECT callflow"
+CREATE TABLE t1 (f1 INT PRIMARY KEY, f2 int);
+INSERT INTO t1 VALUES (0, 0), (1, 10), (2, 20);
+CREATE JSON DUALITY VIEW dv_test AS SELECT JSON_DUALITY_OBJECT(WITH (INSERT, UPDATE, DELETE) "_id": t1.f1) FROM t1;
+Query with single duality view.
+SELECT * FROM dv_test;
+data
+{"_id": 0, "_metadata": {"etag": "5631603775668932191"}}
+{"_id": 1, "_metadata": {"etag": "10792866646887509753"}}
+{"_id": 2, "_metadata": {"etag": "13647057490375175604"}}
+Query with two duality view.
+SELECT * FROM dv_test a, dv_test b;
+data	data
+{"_id": 0, "_metadata": {"etag": "5631603775668932191"}}	{"_id": 0, "_metadata": {"etag": "5631603775668932191"}}
+{"_id": 0, "_metadata": {"etag": "5631603775668932191"}}	{"_id": 1, "_metadata": {"etag": "10792866646887509753"}}
+{"_id": 0, "_metadata": {"etag": "5631603775668932191"}}	{"_id": 2, "_metadata": {"etag": "13647057490375175604"}}
... (truncated)
```

### File: `mysql-test/suite/jdv/r/json_duality_car_racing_demo.result`

**Changed lines:**
```diff
+# Step-1: Create Schema and tables required for
+# car racing example.
+CREATE SCHEMA car_racing;
+USE car_racing;
+CREATE TABLE team (
+team_id INT AUTO_INCREMENT PRIMARY KEY,
+name VARCHAR(255),
+points INT NOT NULL
+);
+CREATE TABLE driver (
+driver_id INT AUTO_INCREMENT PRIMARY KEY,
+name VARCHAR(255),
+points INT NOT NULL,
+team_id INT NULL,
+FOREIGN KEY (team_id) REFERENCES team(team_id)
+);
+CREATE TABLE race (
+race_id INT AUTO_INCREMENT PRIMARY KEY,
+name VARCHAR(255),
+laps INT NOT NULL,
+race_date DATE
+);
+CREATE TABLE driver_race_map (
+driver_race_map_id INT AUTO_INCREMENT PRIMARY KEY,
+race_id INT NOT NULL,
+driver_id INT NOT NULL,
+position INT NOT NULL,
+CONSTRAINT driver_race_map_uk UNIQUE (race_id, driver_id),
+FOREIGN KEY (race_id) REFERENCES race(race_id),
+FOREIGN KEY (driver_id) REFERENCES driver(driver_id)
+);
+# Step-2: Create Duality views
+CREATE JSON DUALITY VIEW team_dv AS
+SELECT JSON_DUALITY_OBJECT(
+'_id' : team.team_id,
+'name' : team.name,
+'points' : team.points,
+'drivers' : (
+SELECT JSON_ARRAYAGG(
+JSON_DUALITY_OBJECT(
+'driver_id' : driver.driver_id,
+'name' : driver.name,
+'points' : driver.points
+)
+)
+FROM driver WHERE driver.team_id = team.team_id
+)
+)
+FROM team;
+SHOW CREATE VIEW team_dv;
... (truncated)
```

### File: `mysql-test/suite/jdv/t/jdv_ddl.test`

**Changed lines:**
```diff
+########################################################################
+#   Test for DDL of JSON duality views.                                #
+########################################################################
+
+--source include/have_case_sensitive_file_system.inc
+
+CREATE TABLE T1 (
+    C1 INT PRIMARY KEY,
+    C2 INT
+);
+
+CREATE TABLE T2 (
+    C1 INT PRIMARY KEY,
+    C2 INT REFERENCES T1(C1)
+);
+
+CREATE VIEW V AS SELECT * FROM T1;
+
+--echo # Requirements for view name: It should be a valid Identifier name.
+--echo # Using keyword as a identifier name
+--error ER_PARSE_ERROR
+CREATE JSON DUALITY VIEW SELECT AS
+SELECT JSON_DUALITY_OBJECT(
+    "_id" : C1,
+    "C2" : C2
+)
+FROM T1;
+
+--error ER_TOO_LONG_IDENT
+CREATE JSON DUALITY VIEW
+abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklm
+AS SELECT JSON_DUALITY_OBJECT(
+    "_id" : C1,
+    "C2" : C2
+)
+FROM T1;
+
+CREATE JSON DUALITY VIEW dv1
+AS SELECT JSON_DUALITY_OBJECT(
+    "_id" : C1,
+    "C2" : C2
+)
+FROM T1;
+
+--echo # Name conflict handling for view name
+--error ER_TABLE_EXISTS_ERROR
+CREATE JSON DUALITY VIEW dv1
+AS SELECT JSON_DUALITY_OBJECT(
+    "_id" : C1
+)
... (truncated)
```

### File: `mysql-test/suite/jdv/t/jdv_dml.test`

**Changed lines:**
```diff
+--source include/not_have_jdv_dml.inc
+
+CREATE TABLE t1(t1c1 INT PRIMARY KEY, t1c2 INT);
+INSERT INTO t1 VALUES (0,0), (1,1), (2,2);
+
+CREATE JSON DUALITY VIEW dv0 AS
+SELECT JSON_DUALITY_OBJECT(
+    WITH (INSERT, UPDATE, DELETE)
+    "_id" : t1c1,
+    "kt1c2" : t1c2)
+FROM t1;
+
+SELECT * FROM dv0;
+
+--error ER_JDV_FEATURE_EDITION_LIMIT
+INSERT INTO dv0 VALUES ('{ "_id": 3, "kt1c2": 3}');
+
+--error ER_JDV_FEATURE_EDITION_LIMIT
+UPDATE dv0 SET data = JSON_REPLACE(data, '$."kt1c2"', 6)
+WHERE data->'$._id' = 2;
+
+--error ER_JDV_FEATURE_EDITION_LIMIT
+DELETE FROM dv0 WHERE data->'$._id' = 2;
+
+DROP VIEW dv0;
+DROP TABLE t1;
+
+--echo #
+--echo # Bug#37943451: sql_union.cc:503: bool Query_expression::optimize(THD *,
+--echo #  TABLE *, bool): Assertion `is_prepared() && !is_optimized()'
+--echo #
+
+CREATE TABLE t1(id INT PRIMARY KEY, x INT, y INT);
+INSERT INTO t1 VALUES (1,2,3), (2,3,4), (3,4,5);
+
+CREATE JSON DUALITY VIEW v1 AS SELECT
+JSON_DUALITY_OBJECT(
+  WITH(UPDATE, DELETE, INSERT)
+  '_id' : id,
+  'x' : x,
+  'y' : y)
+FROM t1;
+
+--error ER_JDV_FEATURE_EDITION_LIMIT
+UPDATE v1,t1 SET DATA = '{"_id":1, "x":100, "y":200}' WHERE data->'$._id' = 1;
+
+DROP VIEW v1;
+DROP TABLE t1;
+
```

### File: `mysql-test/suite/jdv/t/jdv_etag_select.test`

**Changed lines:**
```diff
+CREATE DATABASE DB1;
+
+USE DB1;
+
+CREATE TABLE `t1x` (
+  `T1C1` int NOT NULL AUTO_INCREMENT,
+  `T1C2` float DEFAULT NULL,
+  PRIMARY KEY (`T1C1`)
+);
+
+CREATE TABLE `t2x` (
+  `T2C1` int NOT NULL,
+  `T2C2` double DEFAULT NULL,
+  PRIMARY KEY (`T2C1`),
+  CONSTRAINT `t2x_ibfk_1` FOREIGN KEY (`T2C1`) REFERENCES `t1x` (`T1C1`)
+);
+
+INSERT INTO t1x VALUES (1, 1.1), (2, 2.1), (3, 3.1);
+INSERT INTO t2x VALUES (1, 1.1), (2, 2.1), (3, 3.1);
+
+CREATE JSON RELATIONAL DUALITY VIEW `dv_float`
+AS SELECT JSON_DUALITY_OBJECT(
+    '_id':`t1x`.`T1C1`,
+    'T1C2':`t1x`.`T1C2`,
+    'T2X':(
+            SELECT JSON_ARRAYAGG(
+                JSON_DUALITY_OBJECT(
+                    'T2C1':`t2x`.`T2C1`,
+                    'T2C2':`t2x`.`T2C2`
+                )
+            ) FROM `t2x` WHERE (`t2x`.`T2C1` = `t1x`.`T1C1`)
+    )
+) AS `Name_exp_1` from `t1x`;
+
+--echo "way-1:  Explicit function call"
+SELECT data FROM dv_float;
+
+--echo "way-2: Make above function implicit during JDV SELECT callflow"
+
+CREATE TABLE t1 (f1 INT PRIMARY KEY, f2 int);
+INSERT INTO t1 VALUES (0, 0), (1, 10), (2, 20);
+CREATE JSON DUALITY VIEW dv_test AS SELECT JSON_DUALITY_OBJECT(WITH (INSERT, UPDATE, DELETE) "_id": t1.f1) FROM t1;
+
+--echo Query with single duality view.
+--sorted_result
+SELECT * FROM dv_test;
+
+--echo Query with two duality view.
+--sorted_result
+SELECT * FROM dv_test a, dv_test b;
... (truncated)
```

### File: `mysql-test/suite/jdv/t/json_duality_car_racing_demo.test`

**Changed lines:**
```diff
+--echo # Step-1: Create Schema and tables required for
+--echo # car racing example.
+
+CREATE SCHEMA car_racing;
+
+USE car_racing;
+
+CREATE TABLE team (
+    team_id INT AUTO_INCREMENT PRIMARY KEY,
+    name VARCHAR(255),
+    points INT NOT NULL
+);
+
+CREATE TABLE driver (
+    driver_id INT AUTO_INCREMENT PRIMARY KEY,
+    name VARCHAR(255),
+    points INT NOT NULL,
+    team_id INT NULL,
+    FOREIGN KEY (team_id) REFERENCES team(team_id)
+);
+
+CREATE TABLE race (
+    race_id INT AUTO_INCREMENT PRIMARY KEY,
+    name VARCHAR(255),
+    laps INT NOT NULL,
+    race_date DATE
+);
+
+CREATE TABLE driver_race_map (
+    driver_race_map_id INT AUTO_INCREMENT PRIMARY KEY,
+    race_id INT NOT NULL,
+    driver_id INT NOT NULL,
+    position INT NOT NULL,
+    CONSTRAINT driver_race_map_uk UNIQUE (race_id, driver_id),
+    FOREIGN KEY (race_id) REFERENCES race(race_id),
+    FOREIGN KEY (driver_id) REFERENCES driver(driver_id)
+);
+
+--echo # Step-2: Create Duality views
+
+CREATE JSON DUALITY VIEW team_dv AS
+SELECT JSON_DUALITY_OBJECT(
+    '_id' : team.team_id,
+    'name' : team.name,
+    'points' : team.points,
+    'drivers' : (
+                SELECT JSON_ARRAYAGG(
+                    JSON_DUALITY_OBJECT(
+                        'driver_id' : driver.driver_id,
+                        'name' : driver.name,
... (truncated)
```

### File: `mysql-test/suite/json/r/json_agg.result`

**Changed lines:**
```diff
+#
+# Test case to verify NULL ON NULL and ABSENT ON NULL usage
+# in JSON_ARRAYAGG.
+#
+CREATE TABLE t1 (f1 INT PRIMARY KEY, f2 INT);
+SELECT JSON_ARRAYAGG(JSON_OBJECT("f1" , f1, "f2" , f2)) FROM t1;
+JSON_ARRAYAGG(JSON_OBJECT("f1" , f1, "f2" , f2))
+NULL
+SELECT JSON_ARRAYAGG(JSON_OBJECT("f1" , f1, "f2" , f2) NULL ON NULL) FROM t1;
+JSON_ARRAYAGG(JSON_OBJECT("f1" , f1, "f2" , f2) NULL ON NULL)
+NULL
+SELECT JSON_ARRAYAGG(JSON_OBJECT("f1" , f1, "f2" , f2) ABSENT ON NULL) FROM t1;
+ERROR 42000: This version of MySQL doesn't yet support 'JSON constructor null clause ABSENT ON NULL in JSON_ARRAYAGG'
+DROP TABLE t1;
```

### File: `mysql-test/suite/json/t/json_agg.test`

**Changed lines:**
```diff
+
+
+--echo #
+--echo # Test case to verify NULL ON NULL and ABSENT ON NULL usage
+--echo # in JSON_ARRAYAGG.
+--echo #
+
+CREATE TABLE t1 (f1 INT PRIMARY KEY, f2 INT);
+
+SELECT JSON_ARRAYAGG(JSON_OBJECT("f1" , f1, "f2" , f2)) FROM t1;
+SELECT JSON_ARRAYAGG(JSON_OBJECT("f1" , f1, "f2" , f2) NULL ON NULL) FROM t1;
+
+--error ER_NOT_SUPPORTED_YET
+SELECT JSON_ARRAYAGG(JSON_OBJECT("f1" , f1, "f2" , f2) ABSENT ON NULL) FROM t1;
+
+DROP TABLE t1;
```

### File: `share/messages_to_clients.txt`

**Changed lines:**
```diff
+ER_JDV_INVALID_DEFINITION_WRONG_ANNOTATIONS
+  eng "Invalid JSON duality view definition: Invalid, Duplicate or Conflicting annotations for the JSON field."
+
+ER_JDV_ALGO_TEMPTABLE_NOT_SUPPORTED
+  eng "ALGORITHM = TEMPTABLE is not supported for duality views."
+
+ER_JDV_WITH_CHECK_OPTION_NOT_SUPPORTED
+  eng "Invalid JSON duality view definition: WITH [LOCAL/CASCADED] CHECK OPTION clause is not supported."
+
+ER_JDV_INVALID_DEFINITION_NON_SIMPLE_SELECT_NOT_SUPPORTED
+  eng "Invalid JSON duality view definition: Invalid JSON duality view definition: Set Operations such as UNION, INTERSECT, EXCEPT and multi-level ORDER are not supported. Object \"%s\" violates this rule."
+
+ER_JDV_INVALID_DEFINITION_CTE_NOT_SUPPORTED
+  eng "Invalid JSON duality view definition: Common Table Expressions (CTE) are not supported. Object \"%s\" violates this rule."
+
+ER_JDV_INVALID_DEFINITION_GROUPBY_NOT_SUPPORTED
+  eng "Invalid JSON duality view definition: Clauses like GROUP BY, HAVING are not supported. Object \"%s\" violates this rule."
+
+ER_JDV_INVALID_DEFINITION_WINDOW_FUNCTION_NOT_SUPPORTED
+  eng "Invalid JSON duality view definition: WINDOW functions are not supported. Object \"%s\" violates this rule."
+
+ER_JDV_INVALID_DEFINITION_LIMIT_NOT_SUPPORTED
+  eng "Invalid JSON duality view definition: LIMIT clause is not supported. Object \"%s\" violates this rule."
+
+ER_JDV_INVALID_DEFINITION_ORDERBY_NOT_SUPPORTED
+  eng "Invalid JSON duality view definition: ORDER BY clause is not supported. Object \"%s\" violates this rule."
+
+ER_JDV_INVALID_DEFINITION_MULTI_TABLES_NOT_SUPPORTED
+  eng "Invalid JSON duality view definition: FROM clause must include exactly one table. Object \"%s\" violates this rule."
+
+ER_JDV_INVALID_DEFINITION_NO_WHERE_CONDITION_IN_SUBOBJECT
+  eng "Invalid JSON duality view definition: WHERE clause is mandatory with sub-objects. Object \"%s\" is missing this clause."
+
+ER_JDV_INVALID_DEFINITION_WHERE_CONDITION_IN_ROOTOBJECT
+  eng "Invalid JSON duality view definition: WHERE clause is not supported with root object."
+
+ER_JDV_INVALID_DEFINITION_WRONG_WHERE_FORMAT_FOR_SUBOBJECT
+  eng "Invalid JSON Duality View Definition: The WHERE clause in sub-objects must consist of a single condition being an equality comparison between parent object and sub-object's table columns. Object \"%s\" violates this rule."
+
+ER_JDV_INVALID_DEFINITION_WRONG_FIELD_TYPE
+  eng "Invalid JSON duality view definition: JSON_DUALITY_OBJECT value must be either a table column or a sub-query. Object \"%s\" contains an invalid value."
+
+ER_JDV_INVALID_DEFINITION_CONTEXT_PREPARE_FAILED
+  eng "JSON duality view context initialization failed."
+
+ER_JDV_INVALID_DEFINITION_NO_JSON_OBJECT_IN_ROOT
+  eng "Invalid JSON duality view definition: Only JSON_DUALITY_OBJECT() is allowed in the select list of root object's query."
+
+ER_JDV_INVALID_DEFINITION_MUSTBE_JSON_OBJECT_FOR_SINGLETON
+  eng "Invalid JSON duality view definition: Only JSON_DUALITY_OBJECT() is allowed in the select list of singleton descendant object's query. Object \"%s\" violates this rule."
... (truncated)
```

### File: `sql/CMakeLists.txt`

**Changed lines:**
```diff
+  dd/impl/system_views/json_duality_view_columns.cc
+  dd/impl/system_views/json_duality_view_links.cc
+  dd/impl/system_views/json_duality_view_tables.cc
+  dd/impl/system_views/json_duality_views.cc
+  json_duality_view/content_tree.cc
+  json_duality_view/ddl.cc
+  json_duality_view/dml.cc
+  json_duality_view/i_s.cc
+  json_duality_view/option_usage.cc
+  json_duality_view/utils.cc
+IF (WITH_INTERNAL)
+  LIST(REMOVE_ITEM SQL_SHARED_SOURCES
+      json_duality_view/dml.cc
+      )
+ENDIF()
+
```

### File: `sql/dd/dd_view.cc`

**Changed lines:**
```diff
+/**
+ * @brief Helper function to get type in string format for a view type.
+ *        View type in string format is used store "view_type='<type>'"
+ *        option in options column of DD table.
+ *
+ * @param type       View type.
+ *
+ * @returns View type in string form.
+ */
+static String_type get_dd_view_type(enum_view_type type) {
+  switch (type) {
+    case enum_view_type::SQL_VIEW:
+      return String_type("SQL");
+
+    case enum_view_type::JSON_DUALITY_VIEW:
+      return String_type("JSON_DUALITY");
+
+    case enum_view_type::UNDEFINED:
+    default:
+      break;
+  }
+
+  /* purecov: begin deadcode */
+  LogErr(ERROR_LEVEL, ER_DD_FAILSAFE, "view type.");
+  assert(false);
+
+  return String_type("SQL");
+  /* purecov: end */
+}
+
+enum_view_type get_sql_view_type(String_type dd_view_type) {
+  if (dd_view_type == "SQL") return enum_view_type::SQL_VIEW;
+
+  if (dd_view_type == "JSON_DUALITY") return enum_view_type::JSON_DUALITY_VIEW;
+
+  /* purecov: begin deadcode */
+  LogErr(ERROR_LEVEL, ER_DD_FAILSAFE, "view type.");
+  assert(false);
+
+  return enum_view_type::SQL_VIEW;
+  /* purecov: end */
+}
+
+  view_options->set("view_type", get_dd_view_type(view->view_type));
+
+  // Get view type.
+  const dd::Properties *view_options = &view_obj.options();
+  String_type view_type = "SQL";
+  if (view_options->exists("view_type") &&
+      view_options->get("view_type", &view_type)) {
... (truncated)
```

### File: `sql/dd/dd_view.h`

**Changed lines:**
```diff
+#include "sql/dd/string_type.h"
+
+enum class enum_view_type;
+/**
+ * @brief Get the view type from type stored in DD table.
+ *
+ * @param  dd_view_type    View type stored in the DD table.
+ *
+ * @return enum_view_type  view type.
+ */
+enum_view_type get_sql_view_type(String_type dd_view_type);
```

### File: `sql/dd/impl/system_registry.cc`

**Changed lines:**
```diff
-#include "sql/dd/impl/system_views/key_column_usage.h"  // key_column_usage
-#include "sql/dd/impl/system_views/keywords.h"          // keywords
-#include "sql/dd/impl/system_views/libraries.h"         // Libraries
-#include "sql/dd/impl/system_views/parameters.h"        // Parameters
-#include "sql/dd/impl/system_views/partitions.h"        // Partitions
+#include "sql/dd/impl/system_views/json_duality_view_columns.h"  // json_duality_view_columns
+#include "sql/dd/impl/system_views/json_duality_view_links.h"  // json_duality_view_links
+#include "sql/dd/impl/system_views/json_duality_view_tables.h"  // json_duality_view_tables
+#include "sql/dd/impl/system_views/json_duality_views.h"  // json_duality_views
+#include "sql/dd/impl/system_views/key_column_usage.h"    // key_column_usage
+#include "sql/dd/impl/system_views/keywords.h"            // keywords
+#include "sql/dd/impl/system_views/libraries.h"           // Libraries
+#include "sql/dd/impl/system_views/parameters.h"          // Parameters
+#include "sql/dd/impl/system_views/partitions.h"          // Partitions
+  register_view<dd::system_views::Json_duality_view_columns>(is);
+  register_view<dd::system_views::Json_duality_view_links>(is);
+  register_view<dd::system_views::Json_duality_view_tables>(is);
+  register_view<dd::system_views::Json_duality_views>(is);
```

### File: `sql/dd/impl/system_views/json_duality_view_columns.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "sql/dd/impl/system_views/json_duality_view_columns.h"
+
+#include <string>
+
+#include "sql/stateless_allocator.h"
+
+namespace dd {
+namespace system_views {
+
+const Json_duality_view_columns &Json_duality_view_columns::instance() {
+  static Json_duality_view_columns *s_instance =
+      new Json_duality_view_columns();
+  return *s_instance;
+}
+
+Json_duality_view_columns::Json_duality_view_columns() {
+  m_target_def.set_view_name(view_name());
+  m_target_def.add_field(FIELD_TABLE_CATALOG, "TABLE_CATALOG",
+                         "cat.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_TABLE_SCHEMA, "TABLE_SCHEMA",
+                         "sch.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_TABLE_NAME, "TABLE_NAME",
+                         "tbl.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_REFERENCED_TABLE_CATALOG,
+                         "REFERENCED_TABLE_CATALOG",
+                         "columns.referenced_table_catalog" +
+                             m_target_def.fs_name_collation_utf8mb4());
... (truncated)
```

### File: `sql/dd/impl/system_views/json_duality_view_columns.h`

**Changed lines:**
```diff
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#pragma once
+
+#include "sql/dd/impl/system_views/system_view_definition_impl.h"
+#include "sql/dd/impl/system_views/system_view_impl.h"
+#include "sql/dd/string_type.h"
+
+namespace dd {
+namespace system_views {
+
+/*
+  The class representing the INFORMATION_SCHEMA.JSON_DUALITY_VIEW_COLUMNS system
+  view definition.
+*/
+class Json_duality_view_columns
+    : public System_view_impl<System_view_select_definition_impl> {
+ public:
+  enum enum_fields {
+    FIELD_TABLE_CATALOG,
+    FIELD_TABLE_SCHEMA,
+    FIELD_TABLE_NAME,
+    FIELD_REFERENCED_TABLE_CATALOG,
+    FIELD_REFERENCED_TABLE_SCHEMA,
+    FIELD_REFERENCED_TABLE_NAME,
+    FIELD_IS_ROOT_TABLE,
+    FIELD_REFERENCED_TABLE_ID,
+    FIELD_REFERENCED_COLUMN_NAME,
+    FIELD_JSON_KEY_NAME,
... (truncated)
```

### File: `sql/dd/impl/system_views/json_duality_view_links.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "sql/dd/impl/system_views/json_duality_view_links.h"
+
+#include <string>
+
+#include "sql/stateless_allocator.h"
+
+namespace dd {
+namespace system_views {
+
+const Json_duality_view_links &Json_duality_view_links::instance() {
+  static Json_duality_view_links *s_instance = new Json_duality_view_links();
+  return *s_instance;
+}
+
+Json_duality_view_links::Json_duality_view_links() {
+  m_target_def.set_view_name(view_name());
+  m_target_def.add_field(FIELD_TABLE_CATALOG, "TABLE_CATALOG",
+                         "cat.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_TABLE_SCHEMA, "TABLE_SCHEMA",
+                         "sch.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_TABLE_NAME, "TABLE_NAME",
+                         "tbl.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(
+      FIELD_PARENT_TABLE_CATALOG, "PARENT_TABLE_CATALOG",
+      "links.parent_table_catalog" + m_target_def.fs_name_collation_utf8mb4());
+  m_target_def.add_field(
+      FIELD_PARENT_TABLE_SCHEMA, "PARENT_TABLE_SCHEMA",
... (truncated)
```

### File: `sql/dd/impl/system_views/json_duality_view_links.h`

**Changed lines:**
```diff
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#pragma once
+
+#include "sql/dd/impl/system_views/system_view_definition_impl.h"
+#include "sql/dd/impl/system_views/system_view_impl.h"
+#include "sql/dd/string_type.h"
+
+namespace dd {
+namespace system_views {
+
+/*
+  The class representing the INFORMATION_SCHEMA.JSON_DUALITY_VIEW_LINKS system
+  view definition.
+*/
+class Json_duality_view_links
+    : public System_view_impl<System_view_select_definition_impl> {
+ public:
+  enum enum_fields {
+    FIELD_TABLE_CATALOG,
+    FIELD_TABLE_SCHEMA,
+    FIELD_TABLE_NAME,
+    FIELD_PARENT_TABLE_CATALOG,
+    FIELD_PARENT_TABLE_SCHEMA,
+    FIELD_PARENT_TABLE_NAME,
+    FIELD_CHILD_TABLE_CATALOG,
+    FIELD_CHILD_TABLE_SCHEMA,
+    FIELD_CHILD_TABLE_NAME,
+    FIELD_PARENT_COLUMN_NAME,
... (truncated)
```

### File: `sql/dd/impl/system_views/json_duality_view_tables.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "sql/dd/impl/system_views/json_duality_view_tables.h"
+
+#include <string>
+
+#include "sql/stateless_allocator.h"
+
+namespace dd {
+namespace system_views {
+
+const Json_duality_view_tables &Json_duality_view_tables::instance() {
+  static Json_duality_view_tables *s_instance = new Json_duality_view_tables();
+  return *s_instance;
+}
+
+Json_duality_view_tables::Json_duality_view_tables() {
+  m_target_def.set_view_name(view_name());
+  m_target_def.add_field(FIELD_TABLE_CATALOG, "TABLE_CATALOG",
+                         "cat.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_TABLE_SCHEMA, "TABLE_SCHEMA",
+                         "sch.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_TABLE_NAME, "TABLE_NAME",
+                         "tbl.name" + m_target_def.fs_name_collation());
+
+  m_target_def.add_field(FIELD_REFERENCED_TABLE_CATALOG,
+                         "REFERENCED_TABLE_CATALOG",
+                         "tables.referenced_table_catalog" +
+                             m_target_def.fs_name_collation_utf8mb4());
... (truncated)
```

### File: `sql/dd/impl/system_views/json_duality_view_tables.h`

**Changed lines:**
```diff
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#pragma once
+
+#include "sql/dd/impl/system_views/system_view_definition_impl.h"
+#include "sql/dd/impl/system_views/system_view_impl.h"
+#include "sql/dd/string_type.h"
+
+namespace dd {
+namespace system_views {
+
+/*
+  The class representing INFORMATION_SCHEMA.JSON_DUALITY_VIEW_TABLES system
+  view definition.
+*/
+class Json_duality_view_tables
+    : public System_view_impl<System_view_select_definition_impl> {
+ public:
+  enum enum_fields {
+    FIELD_TABLE_CATALOG,
+    FIELD_TABLE_SCHEMA,
+    FIELD_TABLE_NAME,
+    FIELD_REFERENCED_TABLE_CATALOG,
+    FIELD_REFERENCED_TABLE_SCHEMA,
+    FIELD_REFERENCED_TABLE_NAME,
+    FIELD_WHERE_CLAUSE,
+    FIELD_ALLOW_INSERT,
+    FIELD_ALLOW_UPDATE,
+    FIELD_ALLOW_DELETE,
... (truncated)
```

### File: `sql/dd/impl/system_views/json_duality_views.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "sql/dd/impl/system_views/json_duality_views.h"
+
+#include <string>
+
+#include "sql/stateless_allocator.h"
+
+namespace dd {
+namespace system_views {
+
+const Json_duality_views &Json_duality_views::instance() {
+  static Json_duality_views *s_instance = new Json_duality_views();
+  return *s_instance;
+}
+
+Json_duality_views::Json_duality_views() {
+  m_target_def.set_view_name(view_name());
+  m_target_def.add_field(FIELD_TABLE_CATALOG, "TABLE_CATALOG",
+                         "cat.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_TABLE_SCHEMA, "TABLE_SCHEMA",
+                         "sch.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_TABLE_NAME, "TABLE_NAME",
+                         "tbl.name" + m_target_def.fs_name_collation());
+  m_target_def.add_field(FIELD_DEFINER, "DEFINER", "tbl.view_definer");
+  m_target_def.add_field(FIELD_SECURITY_TYPE, "SECURITY_TYPE",
+                         "IF (tbl.view_security_type='DEFAULT', 'DEFINER', "
+                         "tbl.view_security_type)");
+  m_target_def.add_field(FIELD_JSON_COLUMN_NAME, "JSON_COLUMN_NAME",
... (truncated)
```

### File: `sql/dd/impl/system_views/json_duality_views.h`

**Changed lines:**
```diff
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#pragma once
+
+#include "sql/dd/impl/system_views/system_view_definition_impl.h"
+#include "sql/dd/impl/system_views/system_view_impl.h"
+#include "sql/dd/string_type.h"
+
+namespace dd {
+namespace system_views {
+
+/*
+  The class representing INFORMATION_SCHEMA.JSON_DUALITY_VIEWS system view
+  definition.
+*/
+class Json_duality_views
+    : public System_view_impl<System_view_select_definition_impl> {
+ public:
+  enum enum_fields {
+    FIELD_TABLE_CATALOG,
+    FIELD_TABLE_SCHEMA,
+    FIELD_TABLE_NAME,
+    FIELD_DEFINER,
+    FIELD_SECURITY_TYPE,
+    FIELD_JSON_COLUMN_NAME,
+    FIELD_ROOT_TABLE_CATALOG,
+    FIELD_ROOT_TABLE_SCHEMA,
+    FIELD_ROOT_TABLE_NAME,
+    FIELD_ALLOW_INSERT,
... (truncated)
```

### File: `sql/dd/impl/system_views/system_view_definition_impl.h`

**Changed lines:**
```diff
+  /**
+    Get collation clause to append to view definition for some
+    utf8mb4 view columns that depend on lower_case_table_names.
+
+    Copying the behavior of fs_name_collation(), but wondering
+    why we don't use the the ci collation only for LCTN=2, that
+    would be more in line with the behavior oF the DD tables,
+    see Object_table_definition_impl::fs_name_collation().
+
+    @return utf8mb4_bin if lctn=0, otherwise utf8mb4_0900_as_ci.
+  */
+  static const String_type fs_name_collation_utf8mb4() {
+    if (lower_case_table_names != 0) return " COLLATE utf8mb4_0900_as_ci";
+    return " COLLATE utf8mb4_bin";
+  }
+
```

### File: `sql/dd/impl/types/abstract_table_impl.cc`

**Changed lines:**
```diff
-    "gipk"};
+    "gipk",
+    "view_type"};
```

### File: `sql/dd/info_schema/metadata.h`

**Changed lines:**
```diff
+
+  90400:
+  ----------------------------------------------------------------------------
+  - WL#16620: JSON duality views
+  Four new information schema views were added to support JDV.
-static const uint IS_DD_VERSION = 90300;
+static const uint IS_DD_VERSION = 90400;
```

### File: `sql/dd_sql_view.cc`

**Changed lines:**
```diff
+    // Content tree will not be needed here, so we can destroy it right away.
+    if (view->is_json_duality_view() && view->jdv_content_tree != nullptr)
+      jdv::destroy_content_tree(view->jdv_content_tree);
+
```

### File: `sql/item_create.cc`

**Changed lines:**
```diff
+    {"GET_JDV_PROPERTY_KEY_VALUE",
+     SQL_FN_INTERNAL(Item_func_get_jdv_property_key_value, 4)},
```

### File: `sql/item_func.h`

**Changed lines:**
```diff
+    JSON_DUALITY_OBJECT_FUNC,
```

### File: `sql/item_json_func.cc`

**Changed lines:**
```diff
+#include <ankerl/unordered_dense.h>
+#include "sql/parse_tree_nodes.h"
+void calculate_etag(Json_object *obj, std::string &etag_hash) {
+  etag_hash = "";
+  ankerl::unordered_dense::hash<std::string> hash_fn;
+
+  for (auto it = obj->begin(); it != obj->end(); it++) {
+    std::string key = it->first;
+
+    Json_dom *value = (it->second).get();
+    Json_wrapper value_jw(value, true);
+
+    std::string str_rep;
+
+    switch (value_jw.type()) {
+      case enum_json_type::J_INT:
+        str_rep = std::to_string(value_jw.get_int());
+        etag_hash = std::to_string(hash_fn(str_rep + etag_hash));
+        break;
+
+      case enum_json_type::J_DOUBLE:
+        str_rep = std::to_string(value_jw.get_double());
+        etag_hash = std::to_string(hash_fn(str_rep + etag_hash));
+        break;
+
+      case enum_json_type::J_STRING:
+        str_rep = std::string(value_jw.get_data(), value_jw.get_data_length());
+        etag_hash = std::to_string(hash_fn(str_rep + etag_hash));
+        break;
+
+      case enum_json_type::J_OBJECT:
+        calculate_etag(down_cast<Json_object *>(value), etag_hash);
+        break;
+
+      case enum_json_type::J_ARRAY:
+        for (uint i = 0; i < value_jw.length(); i++)
+          calculate_etag(down_cast<Json_object *>(value_jw[i].to_dom()),
+                         etag_hash);
+        break;
+
+      default:
+        break;
+    }
+  }
+}
+
+Item_func_json_duality_object::Item_func_json_duality_object(
+    THD *thd, const POS &pos, int table_tags,
+    PT_jdv_name_value_list *jdv_name_value_list)
+    : super(thd, pos, jdv_name_value_list->name_value_list()),
... (truncated)
```

### File: `sql/item_json_func.h`

**Changed lines:**
```diff
+#include "sql/current_thd.h"         // current_thd
-#include "sql/item_strfunc.h"    // Item_str_func
+#include "sql/item_strfunc.h"  // Item_str_func
+#include "sql/json_duality_view/content_tree.h"
+class PT_jdv_name_value_list;
-class Item_func_json_row_object final : public Item_json_func {
+class Item_func_json_row_object : public Item_json_func {
+/**
+ * @brief Represents the JSON function JSON_DUALITY_OBJECT()
+ */
+class Item_func_json_duality_object final : public Item_func_json_row_object {
+  typedef Item_func_json_row_object super;
+
+  jdv::Duality_view_tags m_table_tags{0};
+  PT_jdv_name_value_list *m_jdv_name_value_list{nullptr};
+  bool m_inject_object_hash{false};
+
+ public:
+  Item_func_json_duality_object(THD *thd, const POS &pos, int table_tags,
+                                PT_jdv_name_value_list *jdv_name_value_list);
+
+  const char *func_name() const override { return "json_duality_object"; }
+  enum Functype functype() const override { return JSON_DUALITY_OBJECT_FUNC; }
+
+  bool resolve_type(THD *thd) override;
+  bool val_json(Json_wrapper *wr) override;
+
+  void print(const THD *thd, String *str,
+             enum_query_type query_type) const override;
+
+  jdv::Duality_view_tags table_tags() const { return m_table_tags; }
+  Mem_root_array<LEX_STRING> *name_list();
+  Mem_root_array<uint> *col_tags_list();
+};
+
```

### File: `sql/item_strfunc.cc`

**Changed lines:**
```diff
+#include "sql/json_duality_view/i_s.h"  // get_json_duality_view_property
+#include "sql/sql_base.h"
+/**
+  @brief
+    This function prepares a string representing the value
+    associated with the logical key that is supplied. The
+    logical key is the name of the I_S view.
+
+    Syntax:
+      string get_jdv_property_key_value(jdv_name, key)
+ */
+String *Item_func_get_jdv_property_key_value::val_str(String *str) {
+  THD *thd = current_thd;
+  if (thd == nullptr) {
+    assert(false);
+    return nullptr;
+  }
+
+  String sch;  // JSON duality view schema.
+  String tab;  // JSON duality view name.
+  String val;  // Validity of the view.
+  String key;  // Key for what info to retrieve - name of the I_S view.
+
+  /*
+    Store arguments, check that they are not null. Also check that the
+    view is valid. No need to emit warning if the view is invalid since
+    this has already been done when checking access to the view.
+  */
+  String *sch_ptr = args[0]->val_str(&sch);
+  String *tab_ptr = args[1]->val_str(&tab);
+  String *val_ptr = args[2]->val_str(&val);
+  String *key_ptr = args[3]->val_str(&key);
+
+  null_value = true;
+  if (sch_ptr == nullptr || tab_ptr == nullptr || val_ptr == nullptr ||
+      key_ptr == nullptr || strcmp(val_ptr->c_ptr_safe(), "1") != 0)
+    return nullptr;
+
+  /*
+    Wih lower-case-table-names == 2 we store the original versions of table
+    and db names in the data dictionary. Hence they need to be lowercased
+    to produce the correct MDL key and for other usages.
+  */
+  char buff_db[NAME_LEN + 1];
+  char buff_tb[NAME_LEN + 1];
+
+  my_stpncpy(buff_db, sch_ptr->c_ptr_safe(), NAME_LEN);
+  my_stpncpy(buff_tb, tab_ptr->c_ptr_safe(), NAME_LEN);
+  if (lower_case_table_names == 2) {
+    my_casedn_str(system_charset_info, buff_db);
... (truncated)
```

### File: `sql/item_strfunc.h`

**Changed lines:**
```diff
-class Item_func_from_base64 final : public Item_str_func {
+class Item_func_from_base64 : public Item_str_func {
+class Item_func_get_jdv_property_key_value final : public Item_str_func {
+ public:
+  Item_func_get_jdv_property_key_value(const POS &pos, Item *a, Item *b,
+                                       Item *c, Item *d)
+      : Item_str_func(pos, a, b, c, d) {}
+
+  enum Functype functype() const override { return DD_INTERNAL_FUNC; }
+  bool resolve_type(THD *) override {
+    set_data_type_string(MAX_BLOB_WIDTH, system_charset_info);
+    set_nullable(true);
+    null_on_null = false;
+
+    return false;
+  }
+
+  const char *func_name() const override {
+    return "get_jdv_property_key_value";
+  }
+
+  String *val_str(String *) override;
+};
+
```

### File: `sql/item_sum.cc`

**Changed lines:**
```diff
-Item_sum_json::Item_sum_json(unique_ptr_destroy_only<Json_wrapper> wrapper,
-                             Args &&...parent_args)
+Item_sum_json::Item_sum_json(
+    unique_ptr_destroy_only<Json_wrapper> wrapper,
+    Json_constructor_null_clause json_constructor_null_clause,
+    Args &&...parent_args)
-      m_wrapper(std::move(wrapper)) {
+      m_wrapper(std::move(wrapper)),
+      m_json_constructor_null_clause(json_constructor_null_clause) {
+bool Item_sum_json::do_itemize(Parse_context *pc, Item **res) {
+  THD *thd = pc->thd;
+  LEX *lex = thd->lex;
+
+  if (m_json_constructor_null_clause ==
+          Json_constructor_null_clause::ABSENT_ON_NULL &&
+      !(lex->create_view_type == enum_view_type::JSON_DUALITY_VIEW ||
+        thd->parsing_json_duality_view)) {
+    my_error(ER_NOT_SUPPORTED_YET, MYF(0),
+             "JSON constructor null clause ABSENT ON NULL in JSON_ARRAYAGG");
+    return true;
+  }
+
+  return super::do_itemize(pc, res);
+}
+
+void Item_sum_json::print(const THD *thd, String *str,
+                          enum_query_type query_type) const {
+  str->append(func_name());
+  str->append('(');
+
+  for (uint i = 0; i < arg_count; i++) {
+    if (i) str->append(',');
+    args[i]->print(thd, str, query_type);
+  }
+  if (m_json_constructor_null_clause ==
+      Json_constructor_null_clause::ABSENT_ON_NULL) {
+    str->append(" ABSENT ON NULL");
+  }
+  str->append(')');
+
+  if (m_window) {
+    str->append(" OVER ");
+    m_window->print(thd, str, query_type, false);
+  }
+}
+
-  if (null_value) return false;
+  if (m_json_constructor_null_clause ==
+      Json_constructor_null_clause::ABSENT_ON_NULL) {
+    null_value = false;
... (truncated)
```

### File: `sql/item_sum.h`

**Changed lines:**
```diff
+enum class Json_constructor_null_clause { NULL_ON_NULL, ABSENT_ON_NULL };
+
+  /// JSON constructor null clause
+  Json_constructor_null_clause m_json_constructor_null_clause{
+      Json_constructor_null_clause::NULL_ON_NULL};
+    @param json_constructor_null_clause Specifies the behavior for
+                                        handling NULL values in JSON
+                                        constructors
+                                        i.e, NULL_ON_NULL and ABSENT_ON_NULL
-  explicit Item_sum_json(unique_ptr_destroy_only<Json_wrapper> wrapper,
-                         Args &&...parent_args);
+  explicit Item_sum_json(
+      unique_ptr_destroy_only<Json_wrapper> wrapper,
+      Json_constructor_null_clause json_constructor_null_clause,
+      Args &&...parent_args);
+  bool do_itemize(Parse_context *pc, Item **res) override;
+
+  void print(const THD *thd, String *str,
+             enum_query_type query_type) const override;
+
-  Item_sum_json_array(const POS &pos, Item *a, PT_window *w,
+  Item_sum_json_array(const POS &pos, Item *a,
+                      Json_constructor_null_clause json_constructor_null_clause,
+                      PT_window *w,
```

### File: `sql/json_duality_view/content_tree.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "content_tree.h"
+
+#include "m_string.h"
+#include "mysql/components/services/log_builtins.h"
+#include "mysql/strings/m_ctype.h"
+#include "mysql_com.h"
+#include "mysqld_error.h"
+#include "option_usage.h"
+#include "utils.h"
+
+#include "sql/field.h"
+#include "sql/item_json_func.h"
+#include "sql/item_sum.h"
+#include "sql/mem_root_array.h"
+#include "sql/sql_lex.h"
+namespace jdv {
+
+const Field *Key_column_info::field() const { return m_field; }
+
+enum_field_types Key_column_info::field_type() const {
+  assert(m_field != nullptr);
+  return m_field->type();
+}
+
+bool Key_column_info::is_generated_column() const {
+  assert(m_field != nullptr);
+  return m_field->is_gcol();
... (truncated)
```

### File: `sql/json_duality_view/content_tree.h`

**Changed lines:**
```diff
+#pragma once
+
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "sql/sql_class.h"
+#include "sql/table.h"
+
+class Field;
+
+namespace jdv {
+
+enum Duality_view_tags : int {
+  DVT_INVALID = 0,
+  DVT_INSERT = 1,
+  DVT_UPDATE = 2,
+  DVT_DELETE = 4,
+  DVT_NOUPDATE = 8
+};
+
+constexpr std::size_t VOID_COLUMN_INDEX =
+    std::numeric_limits<std::size_t>::max();
+
+/**
+ * @brief  Class to represent each key and column information from JSON duality
+ *         object.
+ */
+class Key_column_info {
+ private:
+  /// Base column name.
... (truncated)
```

### File: `sql/json_duality_view/ddl.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "ddl.h"
+
+#include "content_tree.h"
+#include "mysql/components/services/log_builtins.h"
+#include "mysqld_error.h"
+#include "sql/dd/cache/dictionary_client.h"
+#include "sql/dd/dd_view.h"
+#include "sql/dd/types/table.h"
+#include "sql/item_sum.h"
+#include "sql/sql_lex.h"
+#include "sql/sql_parse.h"
+#include "sql/thd_raii.h"
+
+namespace jdv {
+
+/**
+   Performs syntax validation of a given JSON DUALITY VIEW.
+
+    @param [in] thd Current THD object
+    @param [in] qe Root object of metadata tree
+    @param [in] object_name key name for sub-objects, "Root Node" for root node
+    @param [in] root_query does given qe represent root query expression?
+    @retval false in case of success, true in case of failure
+*/
+[[nodiscard]] static bool validate_view_syntax(THD *thd, Query_expression *qe,
+                                               const char *object_name,
+                                               bool root_query) {
... (truncated)
```

### File: `sql/json_duality_view/ddl.h`

**Changed lines:**
```diff
+#pragma once
+
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "sql/sql_lex.h"
+
+namespace jdv {
+/**
+ * @brief Check if duality view prepared is required.
+ *
+ * @param   thd            Thread handle.
+ * @param   table_ref      Table_ref* object for given JSON duality view.
+ *
+ * @return  true           If JDV prepare should be performed.
+ * @return  false          Otherwise.
+ */
+bool is_prepare_required(THD *thd, Table_ref *table_ref);
+
+/**
+   Performs Syntax validation, parepares metadata tree and performs Semantic
+   validation of a given JSON DUALITY VIEW.
+
+   @param [in] thd Current THD object
+   @param [in, out] table_ref Table_ref* object for given JSON DUALITY VIEW
+
+   @retval false in case of success, true in case of failure
+*/
+bool prepare(THD *thd, Table_ref *table_ref);
+}  // namespace jdv
```

### File: `sql/json_duality_view/dml.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "mysqld_error.h"
+
+#include "sql/json_duality_view/content_tree.h"
+#include "sql/json_duality_view/dml.h"
+#include "sql/table.h"  // Table_ref
+
+class THD;
+class Sql_cmd_insert_base;
+
+namespace jdv {
+
+// API
+bool jdv_prepare_insert(THD *, const Table_ref *, Sql_cmd_insert_base *) {
+  my_error(ER_JDV_FEATURE_EDITION_LIMIT, MYF(0));
+  return true;
+}
+
+bool jdv_prepare_update(THD *, const Table_ref *, bool) {
+  // Need to reject in prepare to avoid problems when optimizing - e.g.
+  // multi-table update with jdv and table.
+  my_error(ER_JDV_FEATURE_EDITION_LIMIT, MYF(0));
+  return true;
+}
+
+bool jdv_prepare_delete(THD *, const Table_ref *, bool) {
+  my_error(ER_JDV_FEATURE_EDITION_LIMIT, MYF(0));
+  return true;
... (truncated)
```

### File: `sql/json_duality_view/dml.h`

**Changed lines:**
```diff
+#pragma once
+
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "mem_root_deque.h"
+
+class THD;
+class Table_ref;
+class Sql_cmd_insert_base;
+class Item;
+using List_item = mem_root_deque<Item *>;
+
+namespace jdv {
+
+[[nodiscard]] bool jdv_prepare_insert(THD *, const Table_ref *,
+                                      Sql_cmd_insert_base *);
+
+[[nodiscard]] bool jdv_prepare_update(THD *, const Table_ref *, bool);
+
+[[nodiscard]] bool jdv_prepare_delete(THD *, const Table_ref *, bool);
+
+[[nodiscard]] bool jdv_insert(THD *, const Table_ref *,
+                              const mem_root_deque<List_item *> &);
+
+[[nodiscard]] bool jdv_update(THD *thd, const Table_ref *,
+                              const mem_root_deque<Item *> *,
+                              const mem_root_deque<Item *> *, ulonglong *);
+
+[[nodiscard]] bool jdv_delete(THD *thd, const Table_ref *, ulonglong *);
... (truncated)
```

### File: `sql/json_duality_view/i_s.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "i_s.h"
+#include "content_tree.h"
+#include "my_rapidjson_size_t.h"
+#include "rapidjson/document.h"
+#include "rapidjson/prettywriter.h"
+#include "rapidjson/stringbuffer.h"
+#include "sql/mem_root_array.h"
+
+#include "sql/dd/impl/system_views/json_duality_view_columns.h"
+#include "sql/dd/impl/system_views/json_duality_view_links.h"
+#include "sql/dd/impl/system_views/json_duality_view_tables.h"
+#include "sql/dd/impl/system_views/json_duality_views.h"
+
+#include <stack>
+
+using namespace rapidjson;
+
+namespace {
+
+constexpr char default_catalog[] = "def";
+
+/**
+  Iterative depth first traversal of the tree using a stack. We assign a
+  temporary id to each table based on the order of traversal. This ought
+  to be repeatable as long as the view does not change. The tree nodes cannot
+  be const since we assign tmp ids.
+
... (truncated)
```

### File: `sql/json_duality_view/i_s.h`

**Changed lines:**
```diff
+#pragma once
+
+/* Copyright (c) 2024, 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+class String;
+
+namespace jdv {
+class Content_tree_node;
+/**
+  Get the requested properies for the JSON duality view represented by the
+  submitted content tree root. The i_s_view_name will imply which properties
+  are requested. The properties are filled into a JSON document which is
+  serialized into a string returned to the UDF invoked from the view,
+  and is used there to join with the JSON duality view name retrieved from
+  the DD tables.
+
+ * @param root          Content tree root.
+ * @param i_s_view_name Name of the I_S view.
+ * @param properties    String containing the requested properties.
+ */
+void get_i_s_properties(Content_tree_node *root, const char *i_s_view_name,
+                        String *properties);
+}  // namespace jdv
```

### File: `sql/json_duality_view/option_usage.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+This program is free software; you can redistribute it and/or modify
+it under the terms of the GNU General Public License, version 2.0,
+as published by the Free Software Foundation.
+
+This program is designed to work with certain software (including
+but not limited to OpenSSL) that is licensed under separate terms,
+as designated in a particular file or component or in included license
+documentation.  The authors of MySQL hereby grant you an additional
+permission to link the program and your derivative works with the
+separately licensed software that they have either included with
+the program or referenced in the documentation.
+
+This program is distributed in the hope that it will be useful,
+but WITHOUT ANY WARRANTY; without even the implied warranty of
+MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+GNU General Public License, version 2.0, for more details.
+
+You should have received a copy of the GNU General Public License
+along with this program; if not, write to the Free Software
+Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "sql/json_duality_view/option_usage.h"
+
+#include "mysql/components/library_mysys/option_tracker_usage.h"
+
+#include <string>
+
+static const std::string c_name{"mysql_server"};
+static const std::string o_name{"JSON Duality View"};
+
+unsigned long long option_tracker_json_duality_view_usage_count;
+
+static bool set_json_duality_view_usage_count(unsigned long long new_value) {
+  option_tracker_json_duality_view_usage_count = new_value;
+  return false;
+}
+
+static bool cb_json_duality_view_define_failed = false;
+
+bool jdv_options_usage_init(SERVICE_TYPE(mysql_option_tracker_option) * opt,
+                            SERVICE_TYPE(registry) * srv_registry) {
+  bool error = opt->define(o_name.c_str(), c_name.c_str(), true);
+
+  error |= option_usage_read_counter(
+      o_name.c_str(), &option_tracker_json_duality_view_usage_count,
+      srv_registry);
+
+  cb_json_duality_view_define_failed = option_usage_register_callback(
... (truncated)
```

### File: `sql/json_duality_view/option_usage.h`

**Changed lines:**
```diff
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+This program is free software; you can redistribute it and/or modify
+it under the terms of the GNU General Public License, version 2.0,
+as published by the Free Software Foundation.
+
+This program is designed to work with certain software (including
+but not limited to OpenSSL) that is licensed under separate terms,
+as designated in a particular file or component or in included license
+documentation.  The authors of MySQL hereby grant you an additional
+permission to link the program and your derivative works with the
+separately licensed software that they have either included with
+the program or referenced in the documentation.
+
+This program is distributed in the hope that it will be useful,
+but WITHOUT ANY WARRANTY; without even the implied warranty of
+MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+GNU General Public License, version 2.0, for more details.
+
+You should have received a copy of the GNU General Public License
+along with this program; if not, write to the Free Software
+Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#pragma once
+
+#include "include/mysql/components/component_implementation.h"
+#include "mysql/components/services/mysql_option_tracker.h"
+
+bool jdv_options_usage_init(SERVICE_TYPE(mysql_option_tracker_option) *,
+                            SERVICE_TYPE(registry) *);
+
+bool jdv_options_usage_deinit(SERVICE_TYPE(mysql_option_tracker_option) *,
+                              SERVICE_TYPE(registry) *);
+
+extern unsigned long long option_tracker_json_duality_view_usage_count;
```

### File: `sql/json_duality_view/utils.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include "utils.h"
+
+#include "sql/auth/auth_common.h"  // append_identifier_with_backtick
+#include "sql/sql_const.h"
+#include "sql_string.h"
+
+namespace jdv {
+
+/**
+  Append an identifier to a string using backtick quotes.
+  Pointer to String to use as buffer passed in.
+ */
+void append_identifier(std::string *sbuf, std::string_view id, String *bufp) {
+  assert(sbuf != nullptr);
+  assert(bufp != nullptr);
+  append_identifier_with_backtick(bufp, id.data(), id.length());
+  sbuf->append(bufp->ptr(), bufp->length());
+}
+
+/**
+  Append an identifier to a string using backtick quotes using a String on the
+  stack as buffer.
+ */
+void append_identifier(std::string *sbuf, std::string_view id) {
+  StringBuffer<STRING_BUFFER_USUAL_SIZE> buf;
+  jdv::append_identifier(sbuf, id, &buf);
+}
... (truncated)
```

### File: `sql/json_duality_view/utils.h`

**Changed lines:**
```diff
+#pragma once
+
+/* Copyright (c) 2025, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include <string>
+#include <string_view>
+
+namespace jdv {
+
+/**
+  Append an identifier to a string using backtick quotes using a String on the
+  stack as buffer.
+*/
+void append_identifier(std::string *, std::string_view);
+
+}  // namespace jdv
```

### File: `sql/lex.h`

**Changed lines:**
```diff
+    {SYM("ABSENT", ABSENT_SYM)},
+    {SYM("DUALITY", DUALITY_SYM)},
+    {SYM("RELATIONAL", RELATIONAL_SYM)},
+    {SYM_FN("JSON_DUALITY_OBJECT", JSON_DUALITY_OBJECT_SYM)},
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-#include "sql/item_strfunc.h"  // Item_func_uuid
-#include "sql/keycaches.h"     // get_or_create_key_cache
+#include "sql/item_strfunc.h"                    // Item_func_uuid
+#include "sql/json_duality_view/option_usage.h"  // Option tracker for JDV
+#include "sql/keycaches.h"                       // get_or_create_key_cache
-               optimizer_options_usage_init(opt, srv_registry);
+               optimizer_options_usage_init(opt, srv_registry) ||
+               jdv_options_usage_init(opt, srv_registry);
-               optimizer_options_usage_deinit(opt, srv_registry);
+               optimizer_options_usage_deinit(opt, srv_registry) ||
+               jdv_options_usage_deinit(opt, srv_registry);
+    {"option_tracker_usage:JSON Duality View",
+     reinterpret_cast<char *>(&option_tracker_json_duality_view_usage_count),
+     SHOW_LONGLONG, SHOW_SCOPE_GLOBAL},
```

### File: `sql/opt_explain.cc`

**Changed lines:**
```diff
+  if (query_thd->lex->query_block->get_table_list()->is_json_duality_view()) {
+    my_error(ER_JDV_OPERATION_NOT_SUPPORTED, MYF(0),
+             "EXPLAIN for INSERT/UPDATE/DELETE");
+    return true;
+  }
+
```

### File: `sql/parse_tree_nodes.h`

**Changed lines:**
```diff
+class PT_jdv_name_value : public Parse_tree_node {
+  typedef Parse_tree_node super;
+
+  LEX_STRING m_name{nullptr, 0};
+  Item *m_value{nullptr};
+  uint m_col_tags{0};
+
+ public:
+  explicit PT_jdv_name_value(const POS &pos, LEX_STRING &name, Item *value,
+                             int col_tags)
+      : super(pos), m_name(name), m_value(value), m_col_tags(col_tags) {}
+
+  LEX_STRING name() { return m_name; }
+  Item *value() { return m_value; }
+  uint col_tags() { return m_col_tags; }
+};
+
+class PT_jdv_name_value_list : public Parse_tree_node {
+  typedef Parse_tree_node super;
+
+  THD *m_thd{nullptr};
+  PT_item_list *m_name_value_list{nullptr};
+  Mem_root_array<LEX_STRING> m_name_list;
+  Mem_root_array<uint> m_jdv_col_tags_list;
+
+ public:
+  explicit PT_jdv_name_value_list(const POS &pos, THD *thd)
+      : super(pos),
+        m_thd(thd),
+        m_name_list(thd->mem_root),
+        m_jdv_col_tags_list(thd->mem_root) {}
+
+  bool push_back(PT_jdv_name_value *jdv_name_value) {
+    if (m_name_value_list == nullptr) {
+      m_name_value_list = new (m_thd->mem_root) PT_item_list(m_pos);
+      if (m_name_value_list == nullptr) return true;
+    }
+
+    Item_string *name = new (m_thd->mem_root)
+        Item_string(jdv_name_value->name().str, jdv_name_value->name().length,
+                    m_thd->charset());
+    if (name == nullptr) return true;
+
+    return (m_name_value_list->push_back(name) ||
+            m_name_value_list->push_back(jdv_name_value->value()) ||
+            m_name_list.push_back(jdv_name_value->name()) ||
+            m_jdv_col_tags_list.push_back(jdv_name_value->col_tags()));
+  }
+
+  Mem_root_array<LEX_STRING> *name_list() { return &m_name_list; }
... (truncated)
```

### File: `sql/parser_yystype.h`

**Changed lines:**
```diff
+class PT_jdv_name_value;
+class PT_jdv_name_value_list;
+enum class Json_constructor_null_clause;
+
+  PT_jdv_name_value *jdv_name_value;
+  PT_jdv_name_value_list *jdv_name_value_list;
+
+  Json_constructor_null_clause json_constructor_null_clause;
```

### File: `sql/sql_base.cc`

**Changed lines:**
```diff
+#include "sql/item_json_func.h"
+#include "sql/json_duality_view/ddl.h"
+  for (tables = *start; tables; tables = tables->next_global) {
+    if (!tables->is_view() || !tables->is_json_duality_view()) continue;
+
+    /*
+      This is to block below scenario where a normal view references a JDV.
+    */
+    if (thd->lex->create_view_type == enum_view_type::SQL_VIEW ||
+        tables->top_table() != tables) {
+      if (thd->lex->sql_command == enum_sql_command::SQLCOM_SHOW_CREATE) {
+        push_warning_printf(thd, Sql_condition::SL_WARNING,
+                            ER_JDV_CANNOT_BE_USED_WITH,
+                            tables->get_table_name(), "a normal SQL view.");
+        continue;
+      }
+      my_error(ER_JDV_CANNOT_BE_USED_WITH, MYF(0), tables->get_table_name(),
+               "a normal SQL view");
+      return true;
+    }
+
+    if (jdv::is_prepare_required(thd, tables) && jdv::prepare(thd, tables))
+      return true;
+  }
+
```

### File: `sql/sql_class.h`

**Changed lines:**
```diff
+#define SUB_STMT_DUALITY_VIEW 3
+  // Set while parsing JSON duality view.
+  bool parsing_json_duality_view{false};
```

### File: `sql/sql_delete.cc`

**Changed lines:**
```diff
+#include "sql/json_duality_view/dml.h"  // jdv_delete
+  ulonglong jdv_affected_rows = 0;
+
-      if (DeleteCurrentRowAndProcessTriggers(thd, table, has_before_triggers,
-                                             has_after_triggers,
-                                             &deleted_rows)) {
-        error = 1;
-        break;
-      }
+      if (table_list->is_json_duality_view()) {
+        if (deleted_rows != 0 ||
+            table_list->field_translation->item == nullptr) {
+          my_error(ER_JDV_OPERATION_NOT_SUPPORTED, MYF(0),
+                   "Multiple object delete");
+          error = 1;
+          break;
+        }
+        DBUG_LOG("jdv_dml", "DML-DELETE: "
+                                << " table_list->field_translation->name: "
+                                << table_list->field_translation->name
+                                << " ->type():"
+                                << table_list->field_translation->item->type());
+        if (jdv::jdv_delete(thd, table_list, &jdv_affected_rows)) {
+          assert(thd->is_error());
+          error = 1;
+          break;
+        }
+        deleted_rows++;
+      } else {
+        if (DeleteCurrentRowAndProcessTriggers(thd, table, has_before_triggers,
+                                               has_after_triggers,
+                                               &deleted_rows)) {
+          error = 1;
+          break;
+        }
+      }
+  if (table_list->is_json_duality_view()) {
+    if (error < 0) {
+      my_ok(thd, jdv_affected_rows);
+    }
+    // For JSON duality view, event is already written to binlog.
+    return error > 0;
+  }
+
+  if (table_list->is_json_duality_view() &&
+      jdv::jdv_prepare_delete(thd, table_list, is_single_table_plan())) {
+    return true;
+  }
+
-  return multitable ? Sql_cmd_dml::execute_inner(thd)
... (truncated)
```

### File: `sql/sql_insert.cc`

**Changed lines:**
```diff
+#include "sql/json_duality_view/dml.h"
+
+  if (table_list->is_json_duality_view()) {
+    if (lex->is_explain()) {
+      auto plan = Modification_plan(thd, MT_INSERT,
+                                    jdv_root_base_table(table_list)->table,
+                                    nullptr, false, 0);
+      return explain_single_table_modification(thd, thd, &plan, query_block);
+    }
+
+    return jdv::jdv_insert(thd, table_list, insert_many_values);
+  }
+
+
+    if (table_list->is_json_duality_view()) {
+      // Skipping other checks for JSON duality view top level INSERT operation.
+      if (jdv::jdv_prepare_insert(thd, table_list, this)) {
+        return true;
+      }
+    }
-  if (insert_into_view && column_count == 0) {
+  if (insert_into_view && column_count == 0 &&
+      !table_list->is_json_duality_view()) {
+  TABLE *insert_table = nullptr;
+  table_map map = 0;
+  uint field_count = 1;
+  if (!table_list->is_json_duality_view()) {
+    if (check_insert_fields(thd, table_list, &insert_field_list)) return true;
-  if (check_insert_fields(thd, table_list, &insert_field_list)) return true;
+    lex->insert_table_leaf->set_inserted();
+    if (duplicates == DUP_REPLACE) lex->insert_table_leaf->set_deleted();
+    if (duplicates == DUP_UPDATE) lex->insert_table_leaf->set_updated();
-  lex->insert_table_leaf->set_inserted();
-  if (duplicates == DUP_REPLACE) lex->insert_table_leaf->set_deleted();
-  if (duplicates == DUP_UPDATE) lex->insert_table_leaf->set_updated();
+    insert_table = lex->insert_table_leaf->table;
-  TABLE *const insert_table = lex->insert_table_leaf->table;
-
-  uint field_count = insert_field_list.size();
-  const table_map map = lex->insert_table_leaf->map();
+    field_count = insert_field_list.size();
+    map = lex->insert_table_leaf->map();
+  }
+    if (table_list->is_json_duality_view()) {
+      continue;
+    }
+  if (table_list->is_json_duality_view()) {
+    unit->set_prepared();
+    return false;
+  }
... (truncated)
```

### File: `sql/sql_lex.cc`

**Changed lines:**
```diff
+  create_view_type = enum_view_type::UNDEFINED;
```

### File: `sql/sql_lex.h`

**Changed lines:**
```diff
-#include "sql/key_spec.h"  // KEY_CREATE_INFO
+#include "sql/json_duality_view/content_tree.h"  // destroy
+#include "sql/key_spec.h"                        // KEY_CREATE_INFO
+  enum_view_type create_view_type;
+    if (query_tables != nullptr) {
+      for (Table_ref *tr = query_tables; tr != nullptr; tr = tr->next_global) {
+        if (tr->jdv_content_tree != nullptr) {
+          jdv::destroy_content_tree(tr->jdv_content_tree);
+          tr->jdv_content_tree = nullptr;
+        }
+      }
+    }
```

### File: `sql/sql_load.cc`

**Changed lines:**
```diff
+  if (table_list->is_json_duality_view()) {
+    my_error(ER_JDV_CANNOT_BE_USED_WITH, MYF(0), table_list->alias, "LOAD");
+    return true;
+  }
+
```

### File: `sql/sql_parse.cc`

**Changed lines:**
```diff
+  thd->parsing_json_duality_view = false;
```

### File: `sql/sql_resolver.cc`

**Changed lines:**
```diff
-    if (!hint_table_state(thd, derived_table, DERIVED_MERGE_HINT_ENUM,
-                          merge_heuristic ? OPTIMIZER_SWITCH_DERIVED_MERGE : 0))
+    if (!hint_table_state(
+            thd, derived_table, DERIVED_MERGE_HINT_ENUM,
+            merge_heuristic ? OPTIMIZER_SWITCH_DERIVED_MERGE : 0) &&
+        !derived_table->is_json_duality_view())
```

### File: `sql/sql_show.cc`

**Changed lines:**
```diff
+  if (table->is_json_duality_view()) {
+    buff->append("JSON RELATIONAL DUALITY ");
+  }
-  print_derived_column_names(thd, buff, table->derived_column_names());
+
+  if (!table->is_json_duality_view())
+    print_derived_column_names(thd, buff, table->derived_column_names());
```

### File: `sql/sql_update.cc`

**Changed lines:**
```diff
+#include "sql/json_duality_view/dml.h"
+
-  assert(table->pos_in_table_list == update_table_ref);
+  // When an UPDATE operation on a JSON duality view is part of a Stored Program
+  // or a Prepared Statement, the view query is re-parsed during the execution
+  // of the SP or PS for syntax and semantics validation. The following
+  // condition for update_table_ref, which is obtained from the JSON duality
+  // view Content-tree, will no longer be valid. Hence, skipping assert()
+  // check for JSON duality view.
+  assert(table->pos_in_table_list == update_table_ref ||
+         table_list->is_json_duality_view());
-  if (prepare_partial_update(trace, query_block->fields, *update_value_list))
+  if (!table_list->is_json_duality_view() &&
+      prepare_partial_update(trace, query_block->fields, *update_value_list))
+  ulonglong jdv_affected_rows = 0;
+
+      if (table_list->is_json_duality_view()) {
+        if (found_rows != 0) {
+          my_error(ER_JDV_OPERATION_NOT_SUPPORTED, MYF(0),
+                   "Multiple object update");
+          error = 1;
+          break;
+        }
+
+        found_rows++;
+
+        if (jdv::jdv_update(thd, table_list, &query_block->fields,
+                            update_value_list, &jdv_affected_rows)) {
+          assert(thd->is_error());
+          error = 1;
+          break;
+        }
+        continue;
+      }
+
+  if (table_list->is_json_duality_view()) {
+    if (error < 0) {
+      char buff[MYSQL_ERRMSG_SIZE];
+      snprintf(buff, sizeof(buff), ER_THD(thd, ER_JDV_DML_INFO),
+               static_cast<long>(jdv_affected_rows),
+               (long)thd->get_stmt_da()->current_statement_cond_count());
+      my_ok(thd, jdv_affected_rows, 0, buff);
+      DBUG_PRINT("info", ("%ld records affected",
+                          static_cast<long>(jdv_affected_rows)));
+    }
+    return error >= 0 || thd->is_error();
+  }
+
+  bool is_jdv = table_list->is_json_duality_view();
-
... (truncated)
```

### File: `sql/sql_view.cc`

**Changed lines:**
```diff
+#include "sql/json_duality_view/ddl.h"
+  view->view_type = decoy.view_type;
+
-  if (mode == enum_view_create_mode::VIEW_ALTER &&
-      fill_defined_view_parts(thd, view)) {
-    res = true;
-    goto err;
+  if (mode == enum_view_create_mode::VIEW_ALTER) {
+    if (fill_defined_view_parts(thd, view)) {
+      res = true;
+      goto err;
+    }
+
+    if (view->view_type != lex->create_view_type) {
+      my_error(ER_JDV_ALTER_OR_REPLACE_NOT_SUPPORTED, MYF(0),
+               view->get_db_name(), view->get_table_name(),
+               view->is_json_duality_view() ? "JSON_DUALITY" : "SQL");
+      res = true;
+      goto err;
+    }
+  } else {
+    view->view_type = lex->create_view_type;
+    if (mode == enum_view_create_mode::VIEW_CREATE_OR_REPLACE) {
+      const dd::Abstract_table *at = nullptr;
+      if (current_thd->dd_client()->acquire(view->db, view->table_name, &at)) {
+        res = true;
+        goto err;
+      }
+
+      if (at != nullptr) {
+        dd::String_type str_view_type = "SQL";
+        const dd::Properties *at_options = &at->options();
+        if (at_options->exists("view_type") &&
+            at_options->get("view_type", &str_view_type)) {
+          res = true;
+          goto err;
+        }
+
+        enum_view_type view_type = dd::get_sql_view_type(str_view_type);
+        if (view_type != lex->create_view_type) {
+          my_error(ER_JDV_ALTER_OR_REPLACE_NOT_SUPPORTED, MYF(0),
+                   view->get_db_name(), view->get_table_name(),
+                   str_view_type.c_str());
+          res = true;
+          goto err;
+        }
+      }
+    }
+  if (view->is_json_duality_view() && jdv::prepare(thd, view)) {
+    res = true;
... (truncated)
```

### File: `sql/sql_yacc.yy`

**Changed lines:**
```diff
+
+%token<lexer.keyword> DUALITY_SYM                 1220   /* MYSQL */
+%token<lexer.keyword> RELATIONAL_SYM              1221   /* MYSQL */
+%token<lexer.keyword> JSON_DUALITY_OBJECT_SYM     1222   /* MYSQL */
+
+%token<lexer.keyword> ABSENT_SYM                  1223   /* SQL-2015-R */
+
+        opt_jdv_table_tags jdv_table_tags jdv_table_tag
+%type <json_constructor_null_clause> opt_json_constructor_null_clause
+
+
+%type <jdv_name_value>  jdv_name_value
+%type <jdv_name_value_list> jdv_name_value_list
+        | JSON_DUALITY_OBJECT_SYM '(' opt_jdv_table_tags jdv_name_value_list ')'
+          {
+            /**
+              JSON_DUALITY_OBJECT() is a specialized version of JSON_OBJECT() and
+              used by only JSON duality view. Unlike JSON_OBJECT()'s  standard
+              definition, global attributes are listed at the beginning for
+              JSON_DUALITY_OBJECT(). This distinction is necessary to accommodate
+              attributes such as table annotations for a duality view.
+            */
+            THD *thd = YYTHD;
+            if (!((thd->lex->create_view_type ==
+                   enum_view_type::JSON_DUALITY_VIEW) || 
+                   thd->parsing_json_duality_view)) {
+              my_error(ER_JDV_INVALID_JSON_DUALITY_OBJECT_USAGE, MYF(0));
+              MYSQL_YYABORT;
+            }
+
+            $$= NEW_PTN Item_func_json_duality_object(thd, @$, $3, $4);
+            if ($$ == nullptr)
+              MYSQL_YYABORT;
+          }
+opt_jdv_table_tags:
+          %empty { $$ = 0; }
+        | WITH jdv_table_tag { $$ = $2; }
+        | WITH '(' jdv_table_tags ')' { $$ = $3; }
+        ;
+
+jdv_table_tag:
+          INSERT_SYM           { $$ = jdv::DVT_INSERT; }
+        | UPDATE_SYM           { $$ = jdv::DVT_UPDATE; }
+        | DELETE_SYM           { $$ = jdv::DVT_DELETE; }
+        ;
+
+jdv_table_tags:
+        jdv_table_tag { $$= $1; }
+      | jdv_table_tags ',' jdv_table_tag
+        {
... (truncated)
```

### File: `sql/statement/statement.cc`

**Changed lines:**
```diff
-  Diagnostics_area_handler_raii(THD *thd, bool reset_cond_info = false)
-      : m_thd(thd), m_stmt_da(false) {
+  Diagnostics_area_handler_raii(THD *thd,
+                                bool clear_diagnostics_area_on_success,
+                                bool reset_cond_info = false)
+      : m_thd(thd),
+        m_stmt_da(false),
+        m_clear_diagnostics_area_on_success(clear_diagnostics_area_on_success) {
-      if (!m_thd->is_error()) m_thd->get_stmt_da()->reset_diagnostics_area();
+      if (m_clear_diagnostics_area_on_success && !m_thd->is_error()) {
+        m_thd->get_stmt_da()->reset_diagnostics_area();
+      }
+  bool m_clear_diagnostics_area_on_success;
-  if (m_thd->in_sub_stmt ||
+  if ((m_thd->in_sub_stmt == SUB_STMT_FUNCTION ||
+       m_thd->in_sub_stmt == SUB_STMT_TRIGGER) ||
-    Diagnostics_area_handler_raii da_handler(m_thd);
+    Diagnostics_area_handler_raii da_handler(
+        m_thd, clear_diagnostics_area_on_success());
-  Diagnostics_area_handler_raii da_handler(m_thd, true);
+  Diagnostics_area_handler_raii da_handler(
+      m_thd, clear_diagnostics_area_on_success(), true);
-  // Set multi-result state if statement belongs to SP.
+  // Set multi-result state if statement belongs to Stored procedure.
+      m_thd->sp_runtime_ctx->sp->m_type == enum_sp_type::PROCEDURE &&
-  Diagnostics_area_handler_raii da_handler(m_thd, true);
+  Diagnostics_area_handler_raii da_handler(
+      m_thd, clear_diagnostics_area_on_success(), true);
-  Diagnostics_area_handler_raii da_handler(m_thd, true);
+  Diagnostics_area_handler_raii da_handler(
+      m_thd, clear_diagnostics_area_on_success(), true);
```

### File: `sql/statement/statement.h`

**Changed lines:**
```diff
+  /**
+   * @brief Set the flag to indicate clear diagnostics area on successful
+   *        execution of a statement.
+   *
+   * @param clear_da  If false, the diagnostics area is not cleared on
+   *                  successful execution of a statement. Otherwise, the
+   *                  diagnostics area is cleared.
+   */
+  void set_clear_diagnostics_area_on_success(bool clear_da) {
+    m_clear_diagnostics_area_on_success = clear_da;
+  }
+
+  /**
+   * @brief Get value of a flag which indicates whether diagnostics area should
+   *        be cleared on successful execution of a statement or not.
+   *
+   * @returns Value of a flag.
+   */
+  bool clear_diagnostics_area_on_success() const {
+    return m_clear_diagnostics_area_on_success;
+  }
+
-  // Details about error or warning occured.
+  // Details about error or warning occurred.
+
+  /// Flag to indicate if diagnostics area should be cleared or retained on
+  /// successful execution of a statement.
+  /// If retained, then user of this class should manage diagnostics area.
+  bool m_clear_diagnostics_area_on_success{true};
+
```

### File: `sql/statement/statement_runnable.cc`

**Changed lines:**
```diff
-  // Set multi-result state if statement belongs to SP.
-  if (executing_statement_under_stored_program) {
+  // Set multi-result state if statement belongs to Stored procedure.
+  if (executing_statement_under_stored_program &&
+      thd->sp_runtime_ctx->sp->m_type == enum_sp_type::PROCEDURE) {
```

### File: `sql/table.cc`

**Changed lines:**
```diff
+/**
+  Returns the Table_ref of the root (outermost) base table of the JDV.
+
+  @param view to get base table for
+  @return Table_ref of base table
+ */
+const Table_ref *jdv_root_base_table(const Table_ref *view) {
+  assert(view != nullptr && view->is_json_duality_view() &&
+         view->jdv_content_tree != nullptr);
+  return view->jdv_content_tree->table_ref();
+}
+
```

### File: `sql/table.h`

**Changed lines:**
```diff
+#include "sql/json_duality_view/dml.h"
+namespace jdv {
+class Content_tree_node;
+}  // namespace jdv
+
+[[nodiscard]] const Table_ref *jdv_root_base_table(const Table_ref *);
+
+enum class enum_view_type {
+  UNDEFINED,
+  SQL_VIEW,          // Traditional SQL VIEW
+  JSON_DUALITY_VIEW  // JSON Duality view
+};
+
+    // For JDVs we return the root (outermost) base table
+    if (tbl->is_json_duality_view()) {
+      return jdv_root_base_table(tbl);
+    }
+  /// If view, then type of a view.
+  enum_view_type view_type{enum_view_type::UNDEFINED};
+
+  /// If json duality view, then represents duality view content tree node.
+  jdv::Content_tree_node *jdv_content_tree{nullptr};
+
+  /**
+   * @brief  If view, then check if view is JSON duality view.
+   *
+   * @return true   If view is JSON duality view.
+   * @return false  Otherwise.
+   */
+  bool is_json_duality_view() const {
+    return (view_type == enum_view_type::JSON_DUALITY_VIEW);
+  }
+
```
