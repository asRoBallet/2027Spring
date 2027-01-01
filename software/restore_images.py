def restore_images(lab, rounding: bytes) -> dict[str, bytes]:
    """Rebuild the lab's exact JPEGs privately from Jonathan Matthis, FreeMoCap Test Data v1.

    https://doi.org/10.6084/m9.figshare.24188454.v1 · https://creativecommons.org/licenses/by/4.0/
    04B selects and JPEG-encodes synchronized frames. 05B crops and labels hand–board views.
    The recording and images stay in this runtime. Keep notebook outputs private.
    """
    import hashlib
    import os
    from pathlib import Path
    import subprocess
    import sys
    from tempfile import TemporaryDirectory
    from urllib.request import urlopen

    manifest = {
        '04b': '9380f93ab0242359aa79d2a769da5a40ccddee1f6b233e9015b955f9633ad8f3',
        '05b': 'cefff77740fb21c8b4056084bd821f856163fa5de4442696e27e37815867db2a',
    }
    if lab not in manifest:
        raise ValueError("Select 04b or 05b")
    rounding_sha256 = {
        '04b': 'cbf9a5aa75c364b8e3932ff9a52703d115d1b89652756b6eab06129a479e5e99',
        '05b': '645108df128261ddc6675c8274d4c2df446761329d4c9ba5df7ae3c824d2f238',
    }
    if hashlib.sha256(rounding).hexdigest() != rounding_sha256[lab]:
        raise ValueError("Incorrect FreeMoCap rounding table")
    size = 37_863_810
    digest = '9dde77c60eb70d7463d3ed7fe647730b3ada5540a792513d7671af110725cc37'
    url = 'https://ndownloader.figshare.com/files/42440664'
    print("Reading FreeMoCap Test Data v1 from Figshare (37.9 MB)…", flush=True)
    with urlopen(url, timeout=120) as response:
        archive = response.read(size + 1)
    if len(archive) != size or hashlib.sha256(archive).hexdigest() != digest:
        raise ValueError("Unexpected FreeMoCap archive. Do not use these images.")
    # A fresh Python process keeps Colab's NumPy and OpenCV untouched.
    worker = r"""
from pathlib import Path
import sys, zipfile
sys.path.insert(0, 'deps')
import cv2 as cv
import numpy as np
import av, io, json, lzma, hashlib
cv.setUseOptimized(False)
if hasattr(cv, 'ipp'):
    cv.ipp.setUseIPP(False)
rounding = json.loads(lzma.decompress(Path('rounding.xz').read_bytes()))

lab = sys.argv[1]
if cv.__version__ != '5.1.0' or np.__version__ != '2.5.5' or av.__version__ != '19.1.0':
    raise ValueError('Incorrect image decoder')
def write_jpeg(name, pixels, settings):
    ok, jpg = cv.imencode('.jpg', pixels, settings)
    if not ok:
        raise ValueError('Could not encode ' + name)
    Path(name).write_bytes(jpg.tobytes())

def original_bgr(frame, key):
    # The native FFmpeg YUV-to-RGB conversion rounds differently on ARM and x86.
    # Convert 4:2:0 studio-range BT.601 planes explicitly, retaining the fixed-point
    # rounding used by the original AArch64 libswscale export (Q13 coefficients).
    if (frame.format.name, frame.width, frame.height) != ('yuv420p', 720, 1280):
        raise ValueError('Unexpected FreeMoCap video format')
    # The original ARM decoder rounded a few MPEG-4 inverse-DCT samples down
    # one level. The table stores just the gaps between those indices and
    # paired hashes. No video, pixels or JPEGs are bundled with this notebook.
    planes = frame.to_ndarray(format='yuv420p').ravel().copy()
    source_hash, original_hash, gaps = rounding[key]
    if hashlib.sha256(planes).hexdigest() != source_hash:
        raise ValueError('Unexpected MPEG-4 decoding at ' + key)
    if gaps:
        if set(gaps) != {'-1'}:
            raise ValueError('Unexpected MPEG-4 rounding adjustment')
        indices = np.cumsum(gaps['-1'], dtype=np.int64)
        planes[indices] -= 1
    if hashlib.sha256(planes).hexdigest() != original_hash:
        raise ValueError('Unexpected original YUV planes at ' + key)
    y, u, v = np.split(planes.astype(np.int32), [720 * 1280, 720 * 1280 + 360 * 640])
    y, u, v = y.reshape(1280, 720), u.reshape(640, 360), v.reshape(640, 360)
    y = ((y - 16) * 9539) >> 12
    u, v = u - 128, v - 128
    offsets = (u * 16525 >> 12, (u * -3209 >> 12) + (v * -6660 >> 12), v * 13075 >> 12)
    def channel(offset):
        samples = (y + offset.repeat(2, 0).repeat(2, 1) + 1) >> 1
        return samples.clip(0, 255).astype(np.uint8)
    return np.stack([channel(a) for a in offsets], axis=2)

# 05B palm centers, in frame order, from source/marks.json arm_px[view][6:8].
palms = [(278,600),(294,547),(308,498),(313,450),(321,411),
         (340,360),(363,310),(383,259),(393,227),(373,250),
         (294,350),(190,451),(100,518),(174,748),(188,746)]
tiles = []
with zipfile.ZipFile('recording.zip') as original:
    for cam in ([1, 2, 3] if lab == '04b' else [3, 1]):
        name = f'synchronized_videos/sesh_2022-09-19_16_16_50_in_class_jsm_synced_Cam{cam}.mp4'
        with av.open(io.BytesIO(original.read(name))) as movie:
            movie.streams.video[0].codec_context.options = {'idct': 'simple'}
            start, end = (125, 145) if lab == '04b' else ((58, 70) if cam == 3 else (71, 72))
            for frame, video in enumerate(movie.decode(video=0)):
                if frame < start:
                    continue
                if frame > end:
                    break
                bgr = original_bgr(video, f'{cam}-{frame}')
                if lab == '04b':
                    write_jpeg(f'cam{cam}-{frame}.jpg', bgr,
                               [cv.IMWRITE_JPEG_QUALITY, 73, cv.IMWRITE_JPEG_OPTIMIZE, 1])
                else:
                    x, y = palms[frame - 58]
                    a, b = max(0, min(420, x - 85)), max(0, min(980, y - 115))
                    tile = cv.resize(bgr[b:b+300, a:a+300], (200,200), interpolation=cv.INTER_AREA)
                    tile = cv.copyMakeBorder(tile, 23, 0, 0, 0, cv.BORDER_CONSTANT, value=(50,41,20))
                    cv.putText(tile, f'Frame {frame}  /  Cam {cam}', (8,16), cv.FONT_HERSHEY_SIMPLEX,
                               .44, (233,242,248), 1, cv.LINE_AA)
                    tiles.append(tile)
if lab == '05b':
    sheet = np.vstack([np.hstack(tiles[i:i+5]) for i in (0,5,10)])
    write_jpeg('carry.jpg', sheet, [cv.IMWRITE_JPEG_QUALITY, 92])
"""
    folder = 'labs/class04/visibility/source/' if lab == '04b' else 'labs/class05/contact/source/'
    with TemporaryDirectory(prefix='freemocap-') as tmp:
        tmp = Path(tmp).resolve()
        (tmp / 'recording.zip').write_bytes(archive)
        (tmp / 'rounding.xz').write_bytes(rounding)
        subprocess.run([sys.executable, '-m', 'pip', 'install', '--disable-pip-version-check',
                        '--no-warn-script-location', '--only-binary=:all:', '--no-deps', '-q',
                        '--target', str(tmp / 'deps'), 'opencv-contrib-python==5.1.0.95', 'numpy==2.5.5', 'av==19.1.0'],
                       check=True, timeout=300)
        subprocess.run([sys.executable, '-I', '-S', '-B', '-c', worker, lab], cwd=tmp,
                       env={**os.environ, 'OPENBLAS_NUM_THREADS': '1', 'JSIMD_FORCENONE': '1'}, check=True, timeout=180)
        images = {folder + p.name: p.read_bytes() for p in sorted(tmp.glob('*.jpg'))}
    checksums = ''.join(hashlib.sha256(data).hexdigest() + '  ' + key + '\n'
                        for key, data in images.items())
    observed = hashlib.sha256(checksums.encode()).hexdigest()
    if observed != manifest[lab]:
        raise ValueError(f"FreeMoCap {lab} JPEGs differ from the original inputs ({observed}).")
    print(f"Checked {len(images)} local JPEGs against the original {lab.upper()} inputs.")
    return images
