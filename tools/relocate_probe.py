"""Relocate the intermediate fixed-address wrappers after linking (developer tool)."""
import argparse
import json
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parents[1]

def relocate(elf: bytes, hooks: list) -> bytes:
    if elf[:6] != b'\x7fELF\x02\x01':
        raise ValueError('An ELF64 little-endian probe is required')
    offset = struct.unpack_from('<Q', elf, 40)[0]
    width, count, names_index = struct.unpack_from('<HHH', elf, 58)
    sections = [struct.unpack_from('<IIQQQQIIQQ', elf, offset + i * width) for i in range(count)]
    names = sections[names_index]; strings = elf[names[4]:names[4] + names[5]]
    by_name = {strings[s[0]:strings.find(b'\0', s[0])].decode(): s for s in sections}
    text = by_name['.text']; code = bytearray(elf[text[4]:text[4] + text[5]]); start = text[3]
    symbols = {}
    for s in sections:
        if s[1] != 2:
            continue
        st = sections[s[6]]; table = elf[st[4]:st[4] + st[5]]
        for p in range(s[4], s[4] + s[5], s[9]):
            n, _, _, _, value, _ = struct.unpack_from('<IBBHQQ', elf, p)
            name = table[n:table.find(b'\0', n)].decode()
            symbols[name] = value
    for hook in hooks:
        begin = symbols['hook_' + hook['label']] - start
        # ADD SP, SP, #688 is the single stack-restore instruction in each wrapper.
        restores = [i for i in range(begin, min(begin + 512, len(code)), 4) if struct.unpack_from('<I', code, i)[0] == 0x910ac3ff]
        if not restores:
            raise ValueError('Wrapper stack restore not found')
        is_branch = hook['original'].startswith('b ')
        branch_offset = restores[0] + (4 if is_branch else 8)
        target = int(hook['original'].split('#')[1], 16) if is_branch else hook['address'] + 4
        distance = target - (start + branch_offset)
        if distance % 4 or not -(1 << 27) <= distance < (1 << 27):
            raise ValueError('Return branch is not encodable')
        struct.pack_into('<I', code, branch_offset, 0x14000000 | ((distance // 4) & 0x3ffffff))
    return bytes(code)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--elf', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    if args.output.exists():
        p.error('Output must be a new file')
    code = relocate(args.elf.read_bytes(), json.loads((ROOT / 'src' / 'hooks.json').read_text()))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('xb') as f:
        f.write(code)
    print(f'Wrote {len(code)} relocated probe bytes')

if __name__ == '__main__':
    main()
