"""Small binary-XML editor restricted to the hash-checked input manifest."""
import struct

ANDROID = 'http://schemas.android.com/apk/res/android'
ORIGINAL = 'com.studiowildcard.wardrumstudios.ark'
NO = 0xffffffff

def length8(data, p):
    a = data[p]
    return ((((a & 127) << 8) | data[p + 1]), p + 2) if a & 128 else (a, p + 1)

def size8(n):
    if n > 32767:
        raise ValueError('Manifest string too long')
    return bytes([n]) if n < 128 else bytes([128 | (n >> 8), n & 255])

def edit_manifest(data: bytes, package: str, label='ARK Mobile Compat') -> bytes:
    chunks = []; pos = 8; strings = []; pool_index = None; resources = []
    while pos < len(data):
        typ, hs, size = struct.unpack_from('<HHI', data, pos)
        if size < hs or pos + size > len(data):
            raise ValueError('Invalid manifest chunk bounds')
        chunk = bytearray(data[pos:pos + size]); chunks.append((typ, chunk))
        if typ == 1:
            pool_index = len(chunks) - 1
            count, styles, flags, start, _ = struct.unpack_from('<IIIII', chunk, 8)
            if styles:
                raise ValueError('Styled manifest pools are unsupported')
            for i in range(count):
                p = start + struct.unpack_from('<I', chunk, hs + 4 * i)[0]
                if flags & 256:
                    _, p = length8(chunk, p); length, p = length8(chunk, p)
                    value = chunk[p:p + length].decode('utf-8')
                else:
                    length = struct.unpack_from('<H', chunk, p)[0]; p += 2
                    if length & 32768:
                        length = ((length & 32767) << 16) | struct.unpack_from('<H', chunk, p)[0]; p += 2
                    value = chunk[p:p + length * 2].decode('utf-16le')
                strings.append(value)
        elif typ == 0x180:
            resources = list(struct.unpack_from('<' + 'I' * ((len(chunk) - hs) // 4), chunk, hs))
        pos += size
    if pool_index is None:
        raise ValueError('Manifest string pool missing')
    def string(value):
        if value not in strings:
            strings.append(value)
        return strings.index(value)
    ns = string(ANDROID); label_id = string(label)
    debug_name = string('debuggable')
    while len(resources) <= debug_name:
        resources.append(0)
    if resources[debug_name] not in (0, 0x0101000f):
        raise ValueError('Unexpected debuggable resource ID')
    resources[debug_name] = 0x0101000f
    for ci, (typ, chunk) in enumerate(chunks):
        if typ != 0x102:
            continue
        _, tag_id, offset, width, count = struct.unpack_from('<IIHHH', chunk, 16)
        if width != 20:
            raise ValueError('Unexpected attribute width')
        begin = 16 + offset
        attrs = [list(struct.unpack_from('<IIIHBBI', chunk, begin + 20 * i)) for i in range(count)]
        tag = strings[tag_id]
        values = {strings[a[1]]: strings[a[6]] for a in attrs if a[5] == 3}
        def put(name, typ, value, raw=NO):
            for a in attrs:
                if a[1] == string(name):
                    a[2:] = [raw, 8, 0, typ, value]
                    return
            attrs.append([ns, string(name), raw, 8, 0, typ, value])
        if tag == 'manifest':
            put('package', 3, string(package), string(package))
        if tag in ('permission', 'uses-permission') and values.get('name', '').startswith(ORIGINAL + '.'):
            value = package + values['name'][len(ORIGINAL):]
            put('name', 3, string(value), string(value))
        if tag == 'provider' and values.get('authorities', '').startswith(ORIGINAL):
            value = package + values['authorities'][len(ORIGINAL):]
            put('authorities', 3, string(value), string(value))
        if tag == 'application':
            put('debuggable', 0x12, 0xffffffff)
            put('label', 3, label_id, label_id)
        if tag == 'activity' and values.get('name') in ('com.epicgames.ue4.GameActivity', 'com.epicgames.ue4.SplashActivity'):
            put('label', 3, label_id, label_id)
            if values.get('name') == 'com.epicgames.ue4.GameActivity':
                put('resizeableActivity', 0x12, 0xffffffff)
        if tag == 'meta-data' and values.get('name') == 'android.max_aspect':
            put('value', 4, struct.unpack('<I', struct.pack('<f', 4.0))[0])
        # Preserve the three special 1-based attribute indexes if sorting moves them.
        special = struct.unpack_from('<HHH', chunk, 30)
        special_names = [(attrs[i - 1][0], attrs[i - 1][1]) if i else None for i in special]
        def resource_id(a):
            return resources[a[1]] if a[0] == ns and a[1] < len(resources) else 0
        attrs.sort(key=resource_id)
        prefix = chunk[:begin]
        struct.pack_into('<H', prefix, 28, len(attrs))
        new_special = [next((i + 1 for i, a in enumerate(attrs) if (a[0], a[1]) == key), 0) if key else 0 for key in special_names]
        struct.pack_into('<HHH', prefix, 30, *new_special)
        replacement = prefix + b''.join(struct.pack('<IIIHBBI', *a) for a in attrs)
        struct.pack_into('<I', replacement, 4, len(replacement))
        chunks[ci] = (typ, replacement)
    offsets = []; encoded = bytearray()
    for value in strings:
        offsets.append(len(encoded)); raw = value.encode('utf-8')
        units = len(value.encode('utf-16le')) // 2
        encoded += size8(units) + size8(len(raw)) + raw + b'\0'
    encoded += bytes((-len(encoded)) % 4)
    start = 28 + 4 * len(strings)
    pool = struct.pack('<HHIIIIII', 1, 28, start + len(encoded), len(strings), 0, 256, start, 0)
    pool += struct.pack('<' + 'I' * len(offsets), *offsets) + encoded
    chunks[pool_index] = (1, pool)
    for i, (typ, chunk) in enumerate(chunks):
        if typ == 0x180:
            chunks[i] = (typ, struct.pack('<HHI', typ, 8, 8 + 4 * len(resources)) + struct.pack('<' + 'I' * len(resources), *resources))
            break
    else:
        chunks.insert(pool_index + 1, (0x180, struct.pack('<HHI', 0x180, 8, 8 + 4 * len(resources)) + struct.pack('<' + 'I' * len(resources), *resources)))
    result = b''.join(bytes(c) for _, c in chunks)
    return struct.pack('<HHI', 3, 8, len(result) + 8) + result
