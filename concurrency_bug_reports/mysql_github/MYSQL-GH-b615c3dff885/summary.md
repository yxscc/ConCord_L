# MYSQL-GH-b615c3dff885 - MySQL GitHub Commit

## Title
BUG#25451091:CREATE TABLE DATA DIRECTORY / INDEX DIRECTORY

- **SHA**: `b615c3dff885b1ce44fa2275aec8f04c8963ea75`
- **Author**: Nisha Gopalakrishnan
- **Date**: 2017-05-12T09:47:48.000+05:30
- **Bug ID**: N/A
- **Search Query**: data race

## Commit Message
```
BUG#25451091:CREATE TABLE DATA DIRECTORY / INDEX DIRECTORY
             SYMLINK CHECK RACE CONDITIONS

ANALYSIS:
=========
A potential defect exists in the handling of CREATE
TABLE .. DATA DIRECTORY/ INDEX DIRECTORY which gives way to
the user to gain access to another user table or a system
table.

FIX:
====
The lstat and fstat output of the target files are now
stored which help in determining the identity of the target
files thus preventing the unauthorized access to other
files.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b615c3dff885b1ce44fa2275aec8f04c8963ea75