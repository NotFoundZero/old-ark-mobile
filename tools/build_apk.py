"""Build a separate local compatibility app from the exact user-supplied original APK."""
import argparse
import hashlib
import io
import json
import re
import struct
from pathlib import Path
import zipfile
from patch_library import apply_patch, DEFAULT_PATCH, ROOT
from manifest import edit_manifest, ORIGINAL
from signing import sign_apk

DEFAULT_PACKAGE = 'local.arkmobile.compat'

def build(original: bytes, package: str, key: Path) -> bytes:
    info = json.loads((ROOT / 'patches' / 'input.json').read_text())
    if hashlib.sha256(original).hexdigest() != info['apk_sha256']:
        raise ValueError('This APK is not the exact tested 2.0.29 build 152; refusing to patch it')
    if not re.fullmatch(r'[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+', package):
        raise ValueError('Choose a lowercase Android package ID containing at least one dot')
    if package in (ORIGINAL, ORIGINAL + 'diag', ORIGINAL + 'test'):
        raise ValueError('Use a separate package ID; do not replace the original or private diagnostic builds')
    spec = json.loads(DEFAULT_PATCH.read_text())
    output = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(original)) as source, zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as dest:
        for old in source.infolist():
            if old.filename.startswith(('META-INF/', 'lib/armeabi-v7a/')):
                continue
            value = source.read(old)
            if old.filename == 'AndroidManifest.xml':
                value = edit_manifest(value, package)
            elif old.filename == 'lib/arm64-v8a/libUE4.so':
                value = apply_patch(value, spec)
            item = zipfile.ZipInfo(old.filename, (2026, 12, 17, 0, 0, 0))
            item.external_attr = old.external_attr
            item.compress_type = zipfile.ZIP_STORED if item.filename == 'resources.arsc' else zipfile.ZIP_DEFLATED
            if item.compress_type == zipfile.ZIP_STORED:
                pad = (-(dest.fp.tell() + 30 + len(item.filename.encode()) + 4)) % 4
                item.extra = struct.pack('<HH', 0xd935, pad) + bytes(pad)
            dest.writestr(item, value)
    return sign_apk(output.getvalue(), key)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--apk', type=Path, required=True, help='Your unmodified original 2.0.29 build 152 APK')
    p.add_argument('--out', type=Path, required=True, help='A NEW private output APK path')
    p.add_argument('--package', default=DEFAULT_PACKAGE)
    p.add_argument('--key', type=Path, default=ROOT / 'private' / 'signing-key.pem')
    args = p.parse_args()
    if args.out.exists() or args.apk.resolve() == args.out.resolve():
        p.error('Output already exists or equals input; choose a new file')
    try:
        result = build(args.apk.read_bytes(), args.package, args.key)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open('xb') as f:
            f.write(result)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        p.exit(1, f'Build stopped: {exc}\n')
    print(f'Built separate app {args.package}: {args.out}')
    print(f'SHA-256: {hashlib.sha256(result).hexdigest()}')
    print(f'Keep your own signing key/certificate privately for future updates: {args.key}')
    print('Do not upload the generated APK, key, OBBs or saves to this source repository.')

if __name__ == '__main__':
    main()
