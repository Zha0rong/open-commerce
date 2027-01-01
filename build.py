"""Build Open Commerce from a local, unmodified CK3 installation."""
import argparse
import json
import re
import zipfile
from pathlib import Path
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('game', type=Path, help='Path to the CK3 game directory containing common')
game = parser.parse_args().game
src = Path(__file__).resolve().parent
if json.loads((game.parent / 'launcher/launcher-settings.json').read_text(encoding='utf-8-sig'))['rawVersion'] != '1.21.2':
    parser.error('This build targets CK3 1.21.2 only.')
name = 'open_commerce'
desc = (src / name / 'descriptor.mod').read_bytes()
files = {name + '.mod': desc + b'path="mod/open_commerce"\n', name + '/descriptor.mod': desc}
for folder in ('common/game_rules', 'common/modifiers', 'localization'):
    for asset in sorted((src / name / folder).rglob('*')):
        if asset.is_file():
            files[asset.relative_to(src).as_posix()] = asset.read_bytes()

files[name + '/thumbnail.png'] = (src / name / 'thumbnail.png').read_bytes()

def add(f, s):
    assert s.count('{') == s.count('}')
    files[name + '/' + f.relative_to(game).as_posix()] = s.encode()

def read(f):
    return f.read_bytes().decode()

def rule(m):
    b = m[0]
    key = 'government_has_trade_posts' if m[1] == 'flags' else 'trade_post = yes'
    return b if key in b else b.replace('{', '{\n' + ('\t' if m[1].startswith('title_type') else '\t\t') + key, 1)
for f in [*(game / 'common/governments').glob('*.txt'), game / 'common/title_types/00_title_types.txt']:
    s = read(f)
    if f.name == '00_government_types.txt':
        for gov in ('feudal_government', 'administrative_government'):
            pattern = rf'(?m)(^{gov} = \{{[^\n]*\n\tgovernment_rules = \{{\n)(.*?)(^\t\}})'
            def enable_routes(match):
                rules = match[2]
                for mode in ('distribution_trade_routes', 'profit_trade_routes'):
                    if mode not in rules:
                        rules += f'\t\t{mode} = yes\n'
                    assert rules.count(mode + ' = yes') == 1
                return match[1] + rules + match[3]
            s, count = re.subn(pattern, enable_routes, s, flags=re.S)
            assert count == 1, gov
    t = re.sub('(?m)^[ \\t]*(government_rules|flags|title_type_\\w+) = \\{[^}]*\\}', rule, s)
    if 'title_types' in f.name:
        assert t.count('trade_post = yes') == 11
    else:
        assert t.count('trade_post = yes') == t.count('government_has_trade_posts') == t.count('government_rules =')
        assert t.count('profit_trade_routes') == s.count('profit_trade_routes')
    add(f, t)
f = game / 'common/districts/great_districts.txt'
(a, b) = read(f).split('republic_great_plaza_district = {')
assert b.count('government_has_flag = government_is_republic') == 1
add(f, a + 'republic_great_plaza_district = {' + b.replace('government_has_flag = government_is_republic', 'always = yes'))
f = game / 'common/great_projects/types/00_republic_projects.txt'
s = read(f)
def plaza_project(match):
    project = match[0]
    head = 'gdp_is_assembly_head_trigger = yes'
    law = 'NOT = { has_realm_law = republic_tier_county }'
    assert project.count(head) == project.count(law) == 1
    # Administrative rulers do not progress through republican tier laws.
    gate = ('OR = {\n'
            '\t\t\t\tgovernment_has_flag = government_is_administrative\n'
            '\t\t\t\t' + law + '\n'
            '\t\t\t}')
    if '\r\n' in project:
        gate = gate.replace('\n', '\r\n')
    return project.replace(head, 'is_landed = yes').replace(law + ' # I.e. you have the duchy law or higher', gate)

t, count = re.subn(r'(?ms)^gdp_republic_(?:expand_)?great_plaza\w* = \{.*?^\}', plaza_project, s)
assert count == 15 and t.count('gdp_is_assembly_head_trigger = yes') == 1
assert t.count('government_has_flag = government_is_administrative') - s.count('government_has_flag = government_is_administrative') == count
add(f, t)
assert len(files) == 20
out = src / 'Open-Commerce-v0.7.2.zip'
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as archive:
    for (path, body) in files.items():
        archive.writestr(path, body)
with zipfile.ZipFile(out) as archive:
    assert archive.testzip() is None
print(out)
