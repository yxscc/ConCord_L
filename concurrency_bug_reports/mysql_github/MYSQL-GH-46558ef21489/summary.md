# MYSQL-GH-46558ef21489 - MySQL GitHub Commit

## Title
Bug#20648778 - NDB SUMA SUSPICIOUS HANDLING OF OUT-OF-BUFFER IN SUMA CODE

- **SHA**: `46558ef21489ff7209d21abe787ca64370053dce`
- **Author**: Maitrayi Sabaratnam
- **Date**: 2025-01-29T01:00:04.000+01:00
- **Bug ID**: 20648778
- **Search Query**: concurrent access

## Commit Message
```
Bug#20648778 - NDB SUMA SUSPICIOUS HANDLING OF OUT-OF-BUFFER IN SUMA CODE

The purpose of buffering data changes in Suma is to ensure subscribers
receiving an intact supply of data changes despite a data node
failure. This is achieved by peer nodes from the failed node's group
resending the unacknowledged data changes from the event buffer store,
as well as forwarding newer data changes.

Lack of event buffer space in one bucket when buffering data changes
or GCP complete report starts an out-of-buffer-release (OOBR) process
which ends when all buckets' buffered changes are released.

An out of buffer handling releases the bucket buffers first
before resuming buffering.  Any peer node failure during an OOBR will
affect the resendability due to the data changes needed for resending
are not available in the buffers anymore.

In the current code, the start and end of OOBR process are marked by
setting 2 different non-zero values to the variable
'm_out_of_buffer_gci' : 'm_last_complete_gci - 1' and
Max(m_max_seen_gci, m_last_complete_gci) respectively. If
'm_out_of_buffer_gci' is set, it will be reset back to 0 at the next
epoch boundary.

When set, it prohibits the following buffer access :
a) seizing new pages
b) new out_of_buffer handling
c) starting resending (due to potential holes in the data streams
introduced by released pages)

Problem : If OOBR takes longer time, resetting will be done
prematurely, i.e., before all buffers are released, and thus OOBR
messes up with concurrent a), b) or c) mentioned above.

Solution: Ensure that resuming event buffering takes place only
after OOBR process finishes for all buckets.

In addition to mark the end point of OOBR correctly, this patch also
includes the following:
- Introducing a state machine and defining the states (NORMAL, CLEARING,
  PARTIAL) and transitions
  -- CLEARING : OOBR is going on and resendability is not possible
  -- PARTIAL : OOBR is finished, buffering is resumed, but resendability
     is not possible
  -- NORMAL : Buffering as normal, all unacked epochs are resendable

- Preventing any buffer access during OOBR
- When buffering is resumed, marking the new resend start point of the
  new buffer life for any future resending, by updating the old start
  point noted in each bucket's m_max_acked_gci.
- Establishing resendability : New resend start point will be the
  first fully-buffered epoch, which is also sent to event-API as
  MISSING_DATA, denoting the end of the event_stream gap.
  Any future resending will start from the epoch next to this epoch.
- Defining a criteria to check resendability
  that the buffers contain a continuous event stream over the
  range of epochs that might need re-sent
- Event-API cleaning up partially received epochs due to node failure
  up to the epoch flagged as MISSING_DATA and inform subscribers
  about the gap.

Change-Id: I31dc84bf41e80f9e62fd933cefa3930b6e2c202a
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/46558ef21489ff7209d21abe787ca64370053dce
- MySQL Bug: https://bugs.mysql.com/bug.php?id=20648778