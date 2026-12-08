"""Streaming reader for GRID event feeds (`.jsonl.zst`).

`zstandard.open(path, "rt")` -- the recipe the GRID starter README itself
recommends -- raises ``UnicodeDecodeError`` on real files: its internal read
buffer can split a multi-byte UTF-8 character across two decompression
chunks, and the text wrapper does not stitch the halves back together.
Confirmed against four real series in this project's session (2748746,
2775953, 2773188, 2815380) before writing this module -- not a hypothetical.

This reader decodes at the line level instead: it buffers raw bytes, splits
on ``\\n``, and decodes each complete line on its own, so a multi-byte
character split across chunks is simply carried into the next chunk's buffer
and never decoded half-formed.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import zstandard

_CHUNK_SIZE = 1 << 20  # 1 MiB


def iter_envelopes(path: Path | str) -> Iterator[dict[str, Any]]:
    """Yield each JSON envelope (one GRID feed line) from a `.jsonl.zst` file."""
    decompressor = zstandard.ZstdDecompressor()
    with open(path, "rb") as fh, decompressor.stream_reader(fh) as reader:
        buffer = b""
        while True:
            chunk = reader.read(_CHUNK_SIZE)
            if not chunk:
                break
            buffer += chunk
            *complete_lines, buffer = buffer.split(b"\n")
            for line in complete_lines:
                if line:
                    yield json.loads(line)
        tail = buffer.strip()
        if tail:
            yield json.loads(tail)


def iter_events(path: Path | str) -> Iterator[dict[str, Any]]:
    """Yield each event, annotated with its envelope's `occurredAt` and `sequenceNumber`.

    GRID groups events that happened at the same instant into one envelope;
    callers that need per-event ordering or timing use these two annotations
    rather than the envelope's own fields.
    """
    for envelope in iter_envelopes(path):
        occurred_at = envelope["occurredAt"]
        sequence_number = envelope["sequenceNumber"]
        series_id = envelope["seriesId"]
        for event in envelope["events"]:
            event["_occurredAt"] = occurred_at
            event["_sequenceNumber"] = sequence_number
            event["_seriesId"] = series_id
            yield event
