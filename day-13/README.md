# Day 13: Set Operations

Compare two groups of items with Python sets:

- **Union** (`|`): items in either group.
- **Intersection** (`&`): items in both groups.
- **Difference** (`-`): items in one group but not the other.
- **Symmetric difference** (`^`): items in exactly one group.

Sets remove duplicates automatically, so converting lists to sets first
makes each comparison a one-liner. `common_items` extends the idea to
any number of groups by repeatedly intersecting.

## Run

```bash
python3 day-13/set_operations.py
```

The script runs a few `assert` self-tests before printing an example.
