# Design decisions

## Scope
StudyTrack is a single-user local CLI. Runtime code uses only the Python standard library.
This keeps setup small and allows the same behavior to be tested on Windows and Linux.

## Persistence
One JSON document stores a tasks array and next_id counter. Strings are UTF-8 and are
written without ASCII escaping. Writes use a temporary file in the same directory and
os.replace, avoiding a half-written destination if a write fails before replacement.
Atomic replacement is not a lock for coordinating simultaneous processes.

## Identifier regression
The first implementation computed max(existing IDs) + 1. Deleting the highest ID then
allowed that identifier to be reused. A regression test reproduced the problem across
a reload. The fix uses the persisted next_id counter and increments it only on addition.

## Validation
Empty titles and non-ISO deadlines are rejected before saving. Saved JSON must have
the expected structure, distinct positive IDs and a next_id greater than existing IDs.
Malformed files are reported rather than replaced with an empty list.

## Verification
Tests check user-visible outcomes: saved records survive reloads, filters select the
right tasks, invalid operations preserve data, and exported content retains Chinese.
CLI tests run real subprocesses. Site tests verify escaping and that the sample input
is unchanged. GitHub Actions runs the suite on two operating systems and two Python versions.

## Publication
The Pages site is generated from examples/demo.json and labeled as sample data.
The ZIP archived through Zenodo identifies a particular tagged source version.
The wiki is a separate Git repository and is not automatically included in that ZIP.
