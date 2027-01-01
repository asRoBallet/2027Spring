"""Pinned STL inputs for the R1 lift (11B) and TRON 2A legs (15A and 15C)."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import http.client
import struct
import time
import urllib.error
import urllib.request
import zlib

_R1_URL = 'https://huggingface.co/datasets/behavior-1k/zipped-datasets/resolve/9f0d57d465726976ed98138d3f8b8ca3e2186775/omnigibson-robot-assets-3.8.2.zip'
_R1_SIZE = 641004353
_TRON_BASE = 'https://raw.githubusercontent.com/limxdynamics/tron2-robot-description/a99cc68640173393c071702f221cda12d7227d94/'

# Member name, local header offset, span, inflated length, CRC-32.
# Offsets are from the pinned ZIP's 3,992-entry central directory. No need
# to fetch the directory each time or keep a signed redirect in the notebook.
_R1 = {
    '76b50cb45612078456fd9b866539795df3e0587a40c55b7907c95c73dcd05ddc': ('models/r1/urdf/meshes/base_link.STL', 275972776, 3635721, 9169784, 2494290060),
    '1d6dd26699ceb4e2cfe9bc464f7f1df45d42ea9cd009e3297d01dbfdf0ee73bb': ('models/r1/urdf/meshes/servo_link1.STL', 286430912, 302841, 854984, 324128966),
    '8f08fd41b5df54886eff4e211c2595b5849738046310219a01fd0877d846538c': ('models/r1/urdf/meshes/servo_link2.STL', 286733753, 299794, 853084, 2164688006),
    '601ae772612912664c09d2d94265f1e3d7193ecf9e4fd3fc59d68293d0decd42': ('models/r1/urdf/meshes/servo_link3.STL', 287033547, 319253, 858584, 3031045336),
    'e8e827b64d11ed995077822a9ac7f8f17e6f0573256318de9e805e34697d7118': ('models/r1/urdf/meshes/torso_link1.STL', 287352800, 456271, 1322184, 3071970939),
    'a390fdf4473774a0272908c6140b4345a9f7792fed3d72a589cc430e7162f3f6': ('models/r1/urdf/meshes/torso_link2.STL', 287809071, 255486, 730034, 700158490),
    '1cdf91657aff55d88891af6ebea3403348aca3b728c7d5dbf6c4a088a44bcca8': ('models/r1/urdf/meshes/torso_link3.STL', 288064557, 27584, 77984, 3301746592),
    '28f55a6bfe3a695e75a9d6cae8a9f4aa7bb150f25853275a6e5dee4ab0e44f65': ('models/r1/urdf/meshes/wheel_link1.STL', 288837505, 3106, 8684, 2286771778),
    'feea2018e53c859db75c243936ee9f6e9cac375d777a45e24213ce987952c364': ('models/r1/urdf/meshes/wheel_link2.STL', 288840611, 3052, 8684, 2778944288),
    '31f5febac1a77a2de586d4983492d80e90999948dc4cedf6f0cd50e3535fd017': ('models/r1/urdf/meshes/wheel_link3.STL', 288843663, 3048, 8684, 1720816963),
}

# Raw file length and pin-relative paths. Some files are common to both supports.
_TRON = {
    'af0a489a76e13223f82bc523f6f16c80922ee9182b2b674e75b41588c40413c8': (7124584, ('tron2a/DASF_TRON2A/meshes/base_Link.STL', 'tron2a/WF_TRON2A/meshes/base_Link.STL')),
    'be0ea384a0d57b3195df01207ac5e51b82fe6cb0177fa19d5b9a0d91b246c43e': (1419184, ('tron2a/DASF_TRON2A/meshes/proximal_pitch_L_Link.STL',)),
    '2be947ac0896e11b6b01d32744ed98ef2027e6b3bbeb0b614df70b426f4e075d': (2280884, ('tron2a/DASF_TRON2A/meshes/proximal_roll_L_Link.STL',)),
    'f8983df76ff32e3311b8e50bb5a1718fb56a382eba9777447acb8bd8bc96bc00': (1977484, ('tron2a/DASF_TRON2A/meshes/proximal_yaw_L_Link.STL',)),
    'd801a4c74adcc014e5393300f5e940a9baa21ba3cd78c9d5590dbebe0ed9ff90': (1787234, ('tron2a/DASF_TRON2A/meshes/knee_L_Link.STL',)),
    '89f27ef3f8e95e7e5f0aeca8ccabe932e45956b1ea093b4dcbbcdd1942739130': (1664484, ('tron2a/DASF_TRON2A/meshes/ankle_pitch_L_Link.STL',)),
    '18d038d6ab285f6ed9caa84cc30575b0289e9da5f99aef2f4be44f96a1d6b501': (1417034, ('tron2a/DASF_TRON2A/meshes/proximal_pitch_R_Link.STL', 'tron2a/WF_TRON2A/meshes/proximal_pitch_R_Link.STL')),
    '16867984ad9595ba6dcb3456621aa06995e9bd399e897df43a4ba57fd6334dc9': (2495684, ('tron2a/DASF_TRON2A/meshes/proximal_roll_R_Link.STL',)),
    'c1052830b360f2135f38edab72caefe716d6e253a5a598cd33cc83ed645f627e': (1986184, ('tron2a/DASF_TRON2A/meshes/proximal_yaw_R_Link.STL',)),
    '4e9d27c1a4501aa5b93f9a39471e2712a72e1a58b740b3eaf51f1c29f44d4d2c': (1808484, ('tron2a/DASF_TRON2A/meshes/knee_R_Link.STL',)),
    '4963b39dcd60b961d3502d94df73254827a9fd363e8d6959dfbfb022f311aa2f': (1687984, ('tron2a/DASF_TRON2A/meshes/ankle_pitch_R_Link.STL',)),
    'a45197fe428ca7a8c706ee750ebe3eea4c102f376709484642850edceade11c2': (1301484, ('tron2a/DASF_TRON2A/meshes/transition_upper_Link.STL',)),
    'e7ec21fce1f8a8a877437df78da1dd44dbee500b6d2bf18ae19e6e0a44fb0e3d': (1419184, ('tron2a/WF_TRON2A/meshes/proximal_pitch_L_Link.STL',)),
    'b393fb46129cb5faca4da07880a7f146a0386f28ae8569b221980d6f08a5cb7d': (2280884, ('tron2a/WF_TRON2A/meshes/proximal_roll_L_Link.STL',)),
    'ea8fe400b5242ae5cef0c192e10b52a438a7cf3140eb3c1cd633692c0ced73c8': (1977484, ('tron2a/WF_TRON2A/meshes/proximal_yaw_L_Link.STL',)),
    '688c03378a2a7c80b47eb82c59dc4da64ffa2335fdb981bedd0666cdfbba9ca9': (2971334, ('tron2a/WF_TRON2A/meshes/knee_L_Link.STL',)),
    'd46ba856d43f16313c7ac4bfcf6d9ff3d67585df19fe907099588f81847dc74b': (5517034, ('tron2a/WF_TRON2A/meshes/wheel_L_Link.STL',)),
    '399f3fcd0e8392e9d1ef8366df32ad1d2dc5a8e3796a0911298335e88ca9b295': (2495684, ('tron2a/WF_TRON2A/meshes/proximal_roll_R_Link.STL',)),
    'ff37bb272dfdd3ef1bf02788b03139f0522de02b91e6502588d7af51e9c6fc1d': (1986184, ('tron2a/WF_TRON2A/meshes/proximal_yaw_R_Link.STL',)),
    'f762b8f5635f39a2d8aee3916aa1e866eac6ca24e87f98dc7b171767d40d3a3f': (2986484, ('tron2a/WF_TRON2A/meshes/knee_R_Link.STL',)),
    '4ef27a449de13ce84f85cecbb6b6e701c0b4db3736eae8aa054bb9ae8ead9e7e': (5517034, ('tron2a/WF_TRON2A/meshes/wheel_R_Link.STL',)),
}


def _fetch(url, size, start=None):
    headers = {'Accept-Encoding': 'identity'}
    if start is not None:
        end = start + size - 1
        headers['Range'] = f'bytes={start}-{end}'
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(request, timeout=40) as response:
                if not response.url.startswith('https://'):
                    raise ValueError('Publisher response is not HTTPS')
                if start is not None:
                    expected = f'bytes {start}-{end}/{_R1_SIZE}'
                    if response.status != 206 or response.headers.get('Content-Range') != expected:
                        # Reject a full-archive response without reading its body.
                        raise ValueError('The R1 publisher did not honor the exact byte range')
                elif response.status != 200:
                    raise ValueError('Unexpected raw mesh response')
                data = response.read(size + 1)
                if len(data) != size:
                    raise OSError('Incomplete or oversized response')
                return data
        except (OSError, http.client.HTTPException) as exc:
            if attempt == 2:
                code = getattr(exc, 'code', type(exc).__name__)
                raise RuntimeError(f'Could not download {url.rsplit("/", 1)[-1]} ({code})') from None
            time.sleep(1 + attempt)


def _checked(data, digest, size):
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('Mesh size or SHA-256 mismatch for ' + digest)
    return data


def _get_tron(digest):
    size, paths = _TRON[digest]
    for index, path in enumerate(paths):
        try:
            data = _fetch(_TRON_BASE + path, size)
        except RuntimeError:
            if index + 1 < len(paths):
                continue
            raise
        return digest, _checked(data, digest, size)


def _r1_record(part, digest):
    name, _, span, size, crc = _R1[digest]
    sig, _, flags, method, _, _, actual_crc, packed, raw, n, extra = struct.unpack_from(
        '<4s5H3I2H', part)
    begin = 30 + n + extra
    if (sig != b'PK\x03\x04' or flags != 0 or method != 8 or raw != size
            or actual_crc != crc or part[30:30+n] != name.encode('ascii')
            or begin + packed != span or len(part) != span):
        raise ValueError('Invalid ZIP header for ' + name)
    inflater = zlib.decompressobj(-15)
    data = inflater.decompress(part[begin:], size + 1)
    if (not inflater.eof or inflater.unused_data or inflater.unconsumed_tail
            or zlib.crc32(data) != crc):
        raise ValueError('Invalid ZIP record for ' + name)
    return _checked(data, digest, size)


def _r1_ranges(wanted):
    # Coalesce adjacent members only. The complete 11B set uses three ranges.
    runs = []
    for digest, (_, offset, span, _, _) in sorted(_R1.items(), key=lambda pair: pair[1][1]):
        if digest not in wanted:
            continue
        if not runs or runs[-1][1] != offset:
            runs.append([offset, offset, []])
        runs[-1][1] += span
        runs[-1][2].append(digest)
    return runs


def _get_r1(run):
    start, stop, keys = run
    block = _fetch(_R1_URL, stop - start, start)
    result = {}
    for digest in keys:
        _, offset, span, _, _ = _R1[digest]
        i = offset - start
        result[digest] = _r1_record(block[i:i+span], digest)
    return result


def get_assets(needed):
    """Return {STL SHA-256: verified bytes} for this lab's support meshes only."""
    wanted = set(needed)
    if not wanted.issubset(_R1.keys() | _TRON.keys()):
        raise ValueError('Unknown R1 or TRON STL digest')
    if not wanted:
        return {}
    with ThreadPoolExecutor(max_workers=4) as pool:
        result = dict(pool.map(_get_tron, sorted(wanted & _TRON.keys())))
        for block in pool.map(_get_r1, _r1_ranges(wanted)):
            result.update(block)
    if result.keys() != wanted:
        raise ValueError('Missing support meshes')
    return result
