import os
from pathlib import Path

# The single-narrator apology line, kept verbatim as a module constant
TEXT = "I mistook your wave in my wing mirror for the traffic warden giving me the all-clear to coast past your wet pavement."

# Build the exact entry bytes: the spoken line plus one final newline
content = "".join((TEXT, chr(10)))

# Enforce the hard character budget and that the payload is not whitespace-only
assert 1 <= len(content) <= 280 and content.strip(), "payload failed length / non-blank validation"

# Resolve the target output directory (fixed fallback if env not set)
out_root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_root.mkdir(parents=True, exist_ok=True)
entry_path = out_root / "entry.txt"

# Serialize using explicit UTF-8 to guarantee identical bytes on any runtime
entry_path.write_bytes(content.encode("utf-8"))

# Best-effort mirror to the canonical /output slot when operating elsewhere
try:
    fallback_root = Path("/output")
    fallback_root.mkdir(parents=True, exist_ok=True)
    (fallback_root / "entry.txt").write_bytes(content.encode("utf-8"))
except OSError:
    pass

# Human-readable summary for the session transcript
print(str(entry_path))
print(len(content))