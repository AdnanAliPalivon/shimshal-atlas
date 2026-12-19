"""Download the catalogue's licensed images once and store small WebP copies for offline use.

Images come from Wikimedia Commons, iNaturalist open data, GBIF's image cache and NASA, each under an
open licence or in the public domain as recorded in data/media/*.json.
Copies are resized only; creator, licence and source stay attached in the app (see src/data).
Raw downloads are kept in .media-cache so re-runs are cheap. Run: npm run media
"""
import json, glob, os, time, urllib.request, urllib.parse, urllib.error
from PIL import Image

ROOT = os.path.join(os.path.dirname(__file__), '..')
DATA = os.path.join(ROOT, '..', 'data', 'media')
CACHE = os.path.join(ROOT, '.media-cache')
OUT = os.path.join(ROOT, 'public', 'media')
UA = 'ShimshalAtlasBuild/0.1 (offline field guide; image resize script)'
SIZES = {'full': (1280, 70), 'thumb': (420, 62)}

os.makedirs(CACHE, exist_ok=True)
for s in SIZES: os.makedirs(os.path.join(OUT, s), exist_ok=True)

def commons_name(m):
    for u in (m.get('source_url') or '', m.get('file_url') or ''):
        if 'commons.wikimedia.org/wiki/File:' in u:
            return urllib.parse.unquote(u.split('File:', 1)[1].split('?')[0])
    u = (m.get('file_url') or '').split('?')[0]
    parts = u.split('/')
    if '/thumb/' in u: return urllib.parse.unquote(parts[-2])
    return urllib.parse.unquote(parts[-1]) if parts else None

def fetch(url):
    for attempt in range(6):
        try:
            return get(url)
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 5: raise
            wait = min(max(int(e.headers.get('Retry-After') or 0), 20 * (attempt + 1)), 900)
            print(f'   429, waiting {wait}s', flush=True); time.sleep(wait)

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r: return r.read()

MAN = os.path.join(OUT, 'manifest.json')
manifest = json.load(open(MAN)) if os.path.exists(MAN) else {}
items = [m for f in sorted(glob.glob(os.path.join(DATA, '*.json'))) for m in json.load(open(f))['media']]
for i, m in enumerate(items):
    mid = m['id']; raw_path = os.path.join(CACHE, mid)
    if mid in manifest and all(os.path.exists(os.path.join(OUT, s, mid + '.webp')) for s in SIZES):
        continue  # already have both copies (new pictures are written straight to WebP, without a raw cache)
    try:
        if not os.path.exists(raw_path):
            # Prefer the standard-size CDN thumbnail recorded in the catalogue (Wikimedia's guidance).
            full_u = m.get('file_url') or ''
            u = full_u.split('?')[0]
            if 'wikimedia.org' not in u: urls = [full_u]  # iNaturalist, GBIF cache, NASA: fetch as recorded
            elif '/thumb/' in u: urls = [u]
            else:
                parts = u.split('/commons/')[1].split('/')  # a/ab/File.jpg
                urls = [f"https://upload.wikimedia.org/wikipedia/commons/thumb/{parts[0]}/{parts[1]}/{parts[2]}/1280px-{parts[2]}" + ('.png' if parts[2].lower().endswith(('.tif', '.tiff')) else ''), u]
            data = None
            for url in urls:
                try:
                    data = fetch(url); break
                except urllib.error.HTTPError as e:
                    if e.code in (400, 404) and url != urls[-1]: continue
                    raise
            open(raw_path, 'wb').write(data); time.sleep(2 if 'wikimedia.org' in urls[0] else 0.4)
        im = Image.open(raw_path); im.load()
        if im.mode not in ('RGB', 'L'): im = im.convert('RGB')
        w0, h0 = im.size
        for s, (w, q) in SIZES.items():
            out = os.path.join(OUT, s, mid + '.webp')
            if os.path.exists(out): continue
            r = im.copy(); r.thumbnail((w, w * 4))
            r.save(out, 'WEBP', quality=q, method=6)
        manifest[mid] = {'w': w0, 'h': h0}
        print(f'{i+1}/{len(items)} {mid} ok', flush=True)
    except Exception as e:
        print(f'{i+1}/{len(items)} {mid} FAILED {e}', flush=True)
json.dump(manifest, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=0, sort_keys=True)
print('done', len(manifest), 'of', len(items))
