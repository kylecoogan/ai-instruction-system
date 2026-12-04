"""Evaluation fixture for checking acceptance evidence."""


def count_records(lines):
    return sum(1 for line in lines if line)
