"""Apply the exact, hash-checked local native patch. No game binaries are distributed."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PATCH = ROOT / 'patches' / 'arm64-build152-v2.json'

def apply_patch(original: bytes, spec: dict) -> bytes:
    if spec.get('format') != 1:
        raise ValueError('Unsupported patch format')
    if len(original) != spec['input_size'] or hashlib.sha256(original).hexdigest() != spec['input_sha256']:
        raise ValueError('Unsupported input library: size/SHA-256 does not match the tested build')
    result = bytearray(original)
    end = 0
    for h in spec['hunks']:
        offset = h['offset']
        before, after = bytes.fromhex(h['before']), bytes.fromhex(h['after'])
        if offset < end or offset < 0 or len(before) != len(after) or offset + len(before) > len(original):
            raise ValueError('Invalid or overlapping patch range')
        if original[offset:offset + len(before)] != before:
            raise ValueError('Instruction precondition did not match')
        result[offset:offset + len(after)] = after
        end = offset + len(before)
    result.extend(bytes.fromhex(spec['append']))
    if len(result) != spec['output_size'] or hashlib.sha256(result).hexdigest() != spec['output_sha256']:
        raise ValueError('Patched output failed its size/SHA-256 check')
    return bytes(result)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--patch', type=Path, default=DEFAULT_PATCH)
    args = p.parse_args()
    if args.output.exists() or args.input.resolve() == args.output.resolve():
        p.error('Choose a new output path; existing files will not be overwritten')
    try:
        patched = apply_patch(args.input.read_bytes(), json.loads(args.patch.read_text()))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('xb') as f:
            f.write(patched)
    except (OSError, ValueError, KeyError) as exc:
        p.exit(1, f'Patch stopped: {exc}\n')
    print(f'Wrote {args.output}; SHA-256 {hashlib.sha256(patched).hexdigest()}')

if __name__ == '__main__':
    main()
