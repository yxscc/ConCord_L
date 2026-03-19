# MYSQL-GH-49df160c83a9 - MySQL GitHub Commit

## Title
Bug#32798775 data race in connection handling

- **SHA**: `49df160c83a92ee60363d3a1f8f4124b4a838896`
- **Author**: Jan Kneschke
- **Date**: 2021-04-20T13:15:18.000+02:00
- **Bug ID**: 32798775
- **Search Query**: data race

## Commit Message
```
Bug#32798775 data race in connection handling

Issue
=====

Running routing under valgrind exposed data-race between the acceptor
thread and the io-thread.

The acceptor thread:

A_A. accept() the connection
A_B. creates a connection object
A_C. executes protocol flow until an io-operator would block
A_D. it hands over the continuation to an io-thread
A_E. accepts the next connection

The io-thread waits for io-event and continues the connection flow.

Io_B. wait for IO
Io_C. handle message flow

While the handover between acceptor thread and io-thread synchronized,
the acceptor thread continues using the connection-object to check if
it has to leave. This can overlap with the io-thread that wakes up and
tries to continue with connection flow.

E.g it leads to a data-race on the state() gettor/settor.

Change
======

Handover the connection to its io-thread right after its creation.

The acceptor thread now:

A_A. accept() the connection
A_B. creates a connection object
A_D. it hands over the continuation to an io-thread
A_E. accepts the next connection

The A_C step is moved to the IO-thread as 1st step "Io_A"

Io_A. executes protocol flow until an io-operator would block
Io_B. wait for IO
Io_C. handle message flow

Moving the connection to the io-thread earlier removes the possibility
of concurrent access and therefore the data-race.

Side-effects:

- the accept() loop should be able to handle more accepts and lead to
  less stalls on the listen-queue
- initial connect time may increase a bit as the connect() will be wait
  for the io-thread to be scheduled.

RB: 26263
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/49df160c83a92ee60363d3a1f8f4124b4a838896
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32798775