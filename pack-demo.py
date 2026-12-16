"""Attach the compiled Fairy-Stockfish engine to the browser demo."""
import argparse
from base64 import b64encode
from pathlib import Path
import re

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("engine_prefix", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
template = Path(__file__).with_name("shogimon-demo-template.html").read_text(encoding="utf-8")
module = args.engine_prefix.with_suffix(".mjs").read_text(encoding="utf-8")
module, exports = re.subn(
    r"^export default (\w+);$",
    r"const createEmbeddedEngine = \1;",
    module,
    flags=re.MULTILINE,
)
if exports != 1:
    raise ValueError("Expected one Emscripten engine factory export.")
if "</script" in module.lower():
    raise ValueError("The engine module is unsafe to embed in a script element.")
wasm = b64encode(args.engine_prefix.with_suffix(".wasm").read_bytes()).decode("ascii")
for marker, text in (("__ENGINE_MODULE__", module), ("__ENGINE_WASM__", wasm)):
    if template.count(marker) != 1:
        raise ValueError(f"Expected a single {marker} placeholder.")
    template = template.replace(marker, text)
args.output.write_text(template, encoding="utf-8")
