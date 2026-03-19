# MYSQL-GH-a7c71dd9afc3 - MySQL GitHub Commit

## Title
WL#16620 - JSON Relation Duality View Version-I

- **SHA**: `a7c71dd9afc32906db5ca1690cd857d1364b6512`
- **Author**: Praveenkumar Hulakund
- **Date**: 2025-06-13T04:26:21.000+02:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
WL#16620 - JSON Relation Duality View Version-I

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

     Authors: Tarang Ranpara <tarang.ranpara@oracle.com>
              Praveenkumar Hulakund <praveenkumar.hulakund@oracle.com>

     Reviewed by: Roy Lyseng <roy.lyseng@oracle.com>
                  Sivert Sørumgård <sivert.sorumgaard@oracle.com>

  *) WL#16618 - Implement INFORMATION_SCHEMA tables for JSON
                Relational Duality View

     This WL introduces the following INFORMATION_SCHEMA tables
     to present metadata related to JSON Relational Duality Views,

      *. JSON_DUALITY_VIEWS: This table lists all JSON Relational
         views that are accessible by the current user.

      *. JSON_DUALITY_VIEW_TABLES: This table lists all tables
         referenced by any JSON Relational Duality view accessible
         by the current user.

      *. JSON_DUALITY_VIEW_COLUMNS: This tables provides list of
         all columns referenced by JSON Relational Duality views
         accessible by the current user.

      *. JSON_DUALITY_VIEW_LINKS: This table provides the properties
         of the relationship between a parent and child tables
         for all JSON Relational Duality views accessibl
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/a7c71dd9afc32906db5ca1690cd857d1364b6512