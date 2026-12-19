[简体中文](TOOLS.md) · English

# Optional version check

Use Python 3.10 or later from the extracted tool directory. No third-party packages are needed. Pick a frozen candidate directory separate from private data, history, logs and caches. The tool reads every file recursively. It does not write files or use the network. Never point it at an entire drive.

The builder runs this command and shares the 64-character digest. Replace the sample paths.

```sh
python -B check.py "candidate-directory"
```

The reviewer takes the digest from the original handoff and checks before and after review.

```sh
python -B check.py "candidate-directory" --expect "original-digest"
```

MATCH means relative paths and contents agree (exit 0). MISMATCH means stop and verify the version (exit 1). Input or read errors return 2. Empty candidates, links and reparse points are rejected. Permissions, timestamps and empty folders are excluded. Concurrent edits can invalidate the comparison. A match does not establish origin or correctness. An existing reliable version check can be used instead.

Run `python -B test_check.py` to exercise edits, renames and additions in a temporary directory.
