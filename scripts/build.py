#!/usr/bin/env python3
"""Build a standalone static website using Python's standard library."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
trips = json.loads((ROOT / 'data/trips.json').read_text(encoding='utf-8'))
wishes = json.loads((ROOT / 'data/wishes.json').read_text(encoding='utf-8'))
world = (ROOT / 'data/world.svg').read_text(encoding='utf-8')
template = (ROOT / 'src/index.template.html').read_text(encoding='utf-8')
output = template.replace('__WISHES_JSON__', json.dumps(wishes, ensure_ascii=False)).replace('__TRIPS_JSON__', json.dumps(trips, ensure_ascii=False)).replace('__WORLD_SVG_JSON__', json.dumps(world))
(ROOT / 'index.html').write_text(output, encoding='utf-8')
print('Built index.html with', len(trips), 'planned trips and embedded map.')
