"""Verify the downloaded laboratory collection with Python 3.10+ and no network."""
import csv
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def require(test, what):
    if not test:
        raise ValueError(str(what))


def check(path, expected):
    require(path.is_file() and not path.is_symlink(), path)
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == expected, 'Changed file ' + path.name)
    return data


def main():
    meta = json.loads((ROOT/'experiments.json').read_bytes())
    shared = meta['shared']
    labs = meta['labs']
    require(len(labs) == 83 and meta['engine'] == 'MuJoCo 4.2.0', 'Edition')
    index = ROOT/'notebooks'
    with (index/'lab-index.csv').open(encoding='utf-8', newline='') as f:
        table = {row['Lab'].replace(' · ', '-').lower(): row for row in csv.DictReader(f)}
    require(table.keys() == labs.keys(), 'Index')
    guide = (index/'README.md').read_text(encoding='utf-8')
    sources = (ROOT/'SOURCES.md').read_text(encoding='utf-8')
    archives = ROOT/'inputs'
    seen, shared_used = set(), set()
    for name, digest in shared.items():
        check(archives/name, digest)
    for key, record in labs.items():
        title = record['notebook']
        row = table[key]
        check(ROOT/'credits'/(key+'.txt'), record['credits_sha256'])
        data = check(index/title, record['notebook_sha256'])
        doc = json.loads(data)
        cells = [c for c in doc['cells'] if c['cell_type'] == 'code']
        require(len(cells) == record['code_cells'] and not any(
            c.get('outputs') or c.get('execution_count') is not None for c in cells), key)
        require(not any(c.get('attachments') for c in doc['cells']), key)
        tail = 'asRoBallet/2027Spring/blob/main/notebooks/' + title
        require(row['Colab'] == 'https://colab.research.google.com/github/'+tail
                and row['File'] == 'https://github.com/'+tail and row['Colab'] in guide
                and 'notebooks/' + title in sources, key)
        pack = record['pack']
        require(row['Input'] == (pack or ''), key)
        if pack:
            url = 'https://raw.githubusercontent.com/asRoBallet/2027Spring/'+meta['input_revision']+'/inputs/'
            require(data.count(url.encode()) == 1, 'Input URL '+key)
        if not pack:
            require(key == '02a', key)
            continue
        seen.add(pack)
        require(pack.encode() in data and record['pack_sha256'].encode() in data, key)
        check(archives/pack, record['pack_sha256'])
        with zipfile.ZipFile(archives/pack) as z:
            recipe = json.loads(z.read('recipe.json'))
            require(recipe['id'] == key and z.read('CREDITS.txt') ==
                    (ROOT/'credits'/(key+'.txt')).read_bytes(), key)
            for name, length, digest in recipe['shared']:
                require(shared.get(name) == digest and (archives/name).stat().st_size == length, name)
                shared_used.add(name)
    require(shared_used == shared.keys(), 'Unexpected shared input')
    require(seen | shared_used == {p.name for p in archives.glob('*.zip')}, 'Input list')
    require({x['notebook'] for x in labs.values()} == {p.relative_to(index).as_posix() for p in index.rglob('*.ipynb')}, 'Notebook list')
    print(f'Checked {len(labs)} notebooks, {len(labs)} credit files, {len(seen)} lab packs and {len(shared)} shared packs.')


if __name__ == '__main__':
    main()
