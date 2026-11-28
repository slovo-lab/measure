// Ask the JavaScript libraries what each reference unit is in SI.
// Input: a JSON file with the candidate names and the exact values (made by
// sweep_python's tables). Output: JSON, one block per library.
// Run from bench/adapters/node so that the pinned libraries are found.
// Written by Claude (AI).
'use strict';
const fs = require('fs');
const input = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const SI = { 'm': 'm', 'm^2': 'm^2', 'm^3': 'm^3', 'kg': 'kg', 'N': 'N', 'Pa': 'Pa',
             'J': 'J', 'W': 'W', 'm/s': 'm/s', 's': 's' };
const CU = { 'm': 'm', 'm^2': 'm2', 'm^3': 'm3', 'kg': 'kg', 'N': null, 'Pa': 'Pa',
             'J': 'J', 'W': 'W', 'm/s': 'm/s', 's': 's' };

function version(name) {
  const path = require('path');
  let folder = path.dirname(require.resolve(name));
  for (;;) {
    const file = path.join(folder, 'package.json');
    if (fs.existsSync(file)) {
      const found = JSON.parse(fs.readFileSync(file, 'utf8'));
      if (found.name === name) return found.version;
    }
    folder = path.dirname(folder);
  }
}

const libraries = [
  ['mathjs', (name, si) => require('mathjs').unit(1, name).toNumber(SI[si]),
             (name) => require('mathjs').unit(1, name).formatUnits()],
  ['js-quantities', (name, si) => require('js-quantities')(1, name).to(SI[si]).scalar,
                    (name) => require('js-quantities')(1, name).units()],
  ['convert-units', (name, si) => { if (!CU[si]) throw new Error('no SI unit'); return require('convert-units')(1).from(name).to(CU[si]); },
                    (name) => { const d = require('convert-units')().describe(name); return d.plural + ' (' + d.system + ')'; }],
];

const out = [];
for (const [lib, value, label] of libraries) {
  const rows = [];
  for (const [uid, si, exact] of input.units) {
    const row = { unit: uid, si: si, name: null, value: null, label: null };
    for (const name of input.cand[uid]) {
      let got;
      try { got = value(name, si); } catch (e) { continue; }
      if (typeof got !== 'number' || !isFinite(got)) continue;
      row.name = name; row.value = got;
      try { row.label = label(name); } catch (e) { /* none */ }
      row.relative_difference = (got - exact) / exact;
      break;
    }
    rows.push(row);
  }
  out.push({ library: lib + ' ' + version(lib), rows: rows });
}
process.stdout.write(JSON.stringify(out, null, 1));
