# MYSQL-GH-0d7d693275f9 - MySQL GitHub Commit

## Title
Bug #17637970 	ASSERT IN READ_IDENTIFIER

- **SHA**: `0d7d693275f966bab6ef267b07c89110e8c4b8fb`
- **Author**: mayank prasad
- **Date**: 2013-11-26T10:30:27.000+05:30
- **Bug ID**: N/A
- **Search Query**: data race

## Commit Message
```
Bug #17637970 	ASSERT IN READ_IDENTIFIER


Issue:
       There was a race condition between threas where one thread having
       digest data of a statement to be computed to report to PS tables
       is being modified by other thread collecting statistics for a 
       different statement. Other thread start using the buffers which is
       used by previous thread therefore corrupting data of previous thread.

Fix:
       Fix is to make sure that the first thread, which is computing digest
       for a statement, uses the corrct data buffer which is not corrupted
       by some other thread.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/0d7d693275f966bab6ef267b07c89110e8c4b8fb