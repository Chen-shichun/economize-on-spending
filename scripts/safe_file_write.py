#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reference helper for the skill's file-mode safety rule.

The rule is: unique backup -> verify backup -> write temporary file -> verify
-> atomic replace; never overwrite an existing backup. This module implements
that workflow so the rule can be exercised by tests.
"""
import hashlib
import os
import tempfile
import time
from pathlib import Path


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _unique_backup_path(path):
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    path = Path(path)
    candidate = path.with_name(f"{path.name}.{stamp}.bak")
    n = 1
    while candidate.exists():
        candidate = path.with_name(f"{path.name}.{stamp}.{n}.bak")
        n += 1
    return candidate


def write_with_backup(target, new_text, validate=None):
    """Replace target with new_text after creating and verifying a unique backup.

    validate, when given, receives the temporary path before the atomic replace.
    If backup, temporary-file verification, or validate fails, target is left
    untouched and the temporary file is removed. Existing backups are never
    overwritten. Returns the Path of the new backup.
    """
    target = Path(target)
    original = target.read_bytes()
    backup = _unique_backup_path(target)
    with open(backup, "xb") as fh:
        fh.write(original)
        fh.flush()
        os.fsync(fh.fileno())
    if sha256_file(backup) != hashlib.sha256(original).hexdigest():
        raise RuntimeError(f"backup verification failed: {backup}")
    fd, tmp_name = tempfile.mkstemp(
        prefix=target.name + ".", suffix=".tmp", dir=str(target.parent)
    )
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
            fh.write(new_text)
            fh.flush()
            os.fsync(fh.fileno())
        if tmp.read_text(encoding="utf-8") != new_text:
            raise RuntimeError("temporary file verification failed")
        if validate is not None:
            validate(tmp)
        os.replace(str(tmp), str(target))
    except BaseException:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise
    return backup
