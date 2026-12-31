# 20: Import contacts from files

## Parts

- CSV import: **ready**
- Excel import: **waiting on premise: the library reads our Excel files**

## Decisions

- **Decided**: both imports use the same `contacts import <file>` command and pick the format by file extension.
- **Decided**: a row without an email address is skipped and listed at the end; the other rows are imported.
- **Decided**: a file that cannot be read prints an error, changes nothing and exits with code 1.

## Premises

- **Unresolved**: `sheetkit`, already used for exports, also reads the Excel files our users send. Ticket 22 checks it.

## Delivery goal

Quickest, then least usage. No usage limit was set.

## Testing Decisions

Run the command on sample files, as the export tests do.
