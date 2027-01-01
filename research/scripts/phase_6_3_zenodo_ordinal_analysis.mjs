import fs from 'node:fs';
import path from 'node:path';

const inputPath = process.argv[2];
const outputDir = process.argv[3];
if (!inputPath || !outputDir) {
  throw new Error('Usage: node phase_6_3_zenodo_ordinal_analysis.mjs <responses.csv> <output-dir>');
}

const source = fs.readFileSync(inputPath, 'utf8').replace(/^\uFEFF/, '');
const lines = source.split(/\r?\n/).filter((line, index, all) => line.length > 0 || index < all.length - 1);
function parseSemicolonLine(line) {
  const cells = [];
  let cell = '';
  let quoted = false;
  for (let i = 0; i < line.length; i += 1) {
    const ch = line[i];
    if (ch === '"') {
      if (quoted && line[i + 1] === '"') { cell += '"'; i += 1; }
      else quoted = !quoted;
    } else if (ch === ';' && !quoted) {
      cells.push(cell); cell = '';
    } else cell += ch;
  }
  if (quoted) throw new Error('Unclosed quoted field in source CSV');
  cells.push(cell);
  return cells;
}

const matrix = lines.map(parseSemicolonLine);
const headers = matrix[0];
const body = matrix.slice(1).filter(row => row.some(cell => cell !== ''));
const micIndex = headers.indexOf('MIC4');
const piIndex = headers.indexOf('PI1');
if (micIndex < 0 || piIndex < 0) throw new Error('Required MIC4 or PI1 header not found');

const values = body.map((row, rowIndex) => {
  const xRaw = row[micIndex] ?? '';
  const yRaw = row[piIndex] ?? '';
  const parse = raw => raw.trim() === '' ? null : Number(raw);
  return { rowIndex: rowIndex + 2, row, xRaw, yRaw, x: parse(xRaw), y: parse(yRaw) };
});
const missingMic = values.filter(r => r.x === null).length;
const missingPi = values.filter(r => r.y === null).length;
const missingEither = values.filter(r => r.x === null || r.y === null).length;
const invalidMic = values.filter(r => r.x !== null && (!Number.isInteger(r.x) || r.x < 1 || r.x > 5)).length;
const invalidPi = values.filter(r => r.y !== null && (!Number.isInteger(r.y) || r.y < 1 || r.y > 5)).length;
const valid = values.filter(r => r.x !== null && r.y !== null && Number.isInteger(r.x) && Number.isInteger(r.y) && r.x >= 1 && r.x <= 5 && r.y >= 1 && r.y <= 5);

const categories = [1, 2, 3, 4, 5];
function freq(key) {
  return categories.map(category => ({ category, n: valid.filter(r => r[key] === category).length, percent: valid.length ? valid.filter(r => r[key] === category).length / valid.length * 100 : null }));
}
function table(rows) {
  const colTotals = categories.map(y => rows.filter(r => r.y === y).length);
  return categories.map(x => {
    const cells = categories.map(y => rows.filter(r => r.x === x && r.y === y).length);
    const rowN = cells.reduce((a, b) => a + b, 0);
    return { MIC4: x, counts: cells, rowN, rowPercent: cells.map(n => rowN ? n / rowN * 100 : null), colPercent: cells.map((n, i) => colTotals[i] ? n / colTotals[i] * 100 : null) };
  });
}
function averageRanks(data, key) {
  const sorted = data.map((r, i) => ({ value: r[key], i })).sort((a, b) => a.value - b.value);
  const ranks = Array(data.length);
  let i = 0;
  while (i < sorted.length) {
    let j = i + 1;
    while (j < sorted.length && sorted[j].value === sorted[i].value) j += 1;
    const rank = ((i + 1) + j) / 2;
    for (let k = i; k < j; k += 1) ranks[sorted[k].i] = rank;
    i = j;
  }
  return ranks;
}
function spearman(data) {
  const rx = averageRanks(data, 'x');
  const ry = averageRanks(data, 'y');
  const mx = rx.reduce((a, b) => a + b, 0) / rx.length;
  const my = ry.reduce((a, b) => a + b, 0) / ry.length;
  let numerator = 0, xx = 0, yy = 0;
  for (let i = 0; i < rx.length; i += 1) {
    const dx = rx[i] - mx, dy = ry[i] - my;
    numerator += dx * dy; xx += dx * dx; yy += dy * dy;
  }
  return numerator / Math.sqrt(xx * yy);
}
function kendallTauB(data) {
  let concordant = 0, discordant = 0, tieXOnly = 0, tieYOnly = 0;
  for (let i = 0; i < data.length; i += 1) {
    for (let j = i + 1; j < data.length; j += 1) {
      const dx = Math.sign(data[i].x - data[j].x);
      const dy = Math.sign(data[i].y - data[j].y);
      if (dx === 0 && dy === 0) continue;
      if (dx === 0) tieXOnly += 1;
      else if (dy === 0) tieYOnly += 1;
      else if (dx === dy) concordant += 1;
      else discordant += 1;
    }
  }
  return {
    value: (concordant - discordant) / Math.sqrt((concordant + discordant + tieXOnly) * (concordant + discordant + tieYOnly)),
    concordantPairs: concordant,
    discordantPairs: discordant,
    tiedOnlyOnMIC4: tieXOnly,
    tiedOnlyOnPI1: tieYOnly,
    tiedOnBoth: data.length * (data.length - 1) / 2 - concordant - discordant - tieXOnly - tieYOnly,
  };
}
function countExactRows(rows) {
  const counts = new Map();
  for (const row of rows) {
    const key = row.join(';');
    counts.set(key, (counts.get(key) ?? 0) + 1);
  }
  return [...counts.values()].sort((a, b) => b - a);
}
function repeatedPatternSummary(rows) {
  const groups = new Map();
  for (const row of rows) {
    const key = row.join(';');
    const current = groups.get(key) ?? { count: 0, mic4: Number(row[micIndex]), pi1: Number(row[piIndex]), allSameCode: row.every(value => value === row[0]), repeatedCode: row[0] };
    current.count += 1;
    groups.set(key, current);
  }
  return [...groups.values()].filter(group => group.count > 1);
}

const exactMultiplicity = countExactRows(body);
const deduplicated = [...new Map(body.map(row => [row.join(';'), row])).values()].map(row => ({
  x: Number(row[micIndex]), y: Number(row[piIndex]),
})).filter(r => Number.isInteger(r.x) && Number.isInteger(r.y) && r.x >= 1 && r.x <= 5 && r.y >= 1 && r.y <= 5);
const results = {
  source: { filename: path.basename(inputPath), format: 'semicolon-delimited CSV', columns: headers.length, dataRows: body.length },
  quality: { micMissing: missingMic, piMissing: missingPi, eitherMissing: missingEither, micInvalidOrOutOfRange: invalidMic, piInvalidOrOutOfRange: invalidPi, usablePairs: valid.length, rowsWithAnyOtherWidthThanHeader: body.filter(row => row.length !== headers.length).length, distinctFullResponseRows: new Set(body.map(r => r.join(';'))).size, duplicateExcessRows: body.length - new Set(body.map(r => r.join(';'))).size, exactRowMultiplicityCounts: exactMultiplicity },
  categories: { MIC4: freq('x'), PI1: freq('y') },
  contingency: table(valid),
  repeatedFullResponsePatterns: repeatedPatternSummary(body),
  association: { spearmanRho: spearman(valid), kendallTauB: kendallTauB(valid), uncertaintyInterval: null, pValue: null, reasonNoSamplingInference: 'Respondent sampling and row independence are undocumented; conventional inferential uncertainty is not reported.' },
  exactResponsePatternSensitivity: { method: 'Collapse identical full 31-item response rows to one copy for descriptive sensitivity only; this is not a claim that repeated rows are duplicate participants.', uniqueFullRows: deduplicated.length, spearmanRho: spearman(deduplicated), kendallTauB: kendallTauB(deduplicated) },
  sparseCategorySensitivity: (() => {
    const collapsed = valid.map(r => ({ x: r.x <= 2 ? 2 : r.x, y: r.y <= 2 ? 2 : r.y }));
    return { method: 'Collapse codes 1 and 2 into one lower ordered category for each item; retain all valid pairs.', spearmanRho: spearman(collapsed), kendallTauB: kendallTauB(collapsed) };
  })(),
};

fs.mkdirSync(outputDir, { recursive: true });
fs.writeFileSync(path.join(outputDir, 'phase_6_3_aggregate_results.json'), `${JSON.stringify(results, null, 2)}\n`, 'utf8');
function csvLine(fields) { return fields.map(v => String(v)).join(','); }
const freqLines = ['variable,category,n,percent_of_valid_pairs'];
for (const variable of ['MIC4', 'PI1']) for (const row of results.categories[variable]) freqLines.push(csvLine([variable, row.category, row.n, row.percent.toFixed(6)]));
fs.writeFileSync(path.join(outputDir, 'phase_6_3_marginal_frequencies.csv'), `${freqLines.join('\n')}\n`, 'utf8');
const tableLines = ['MIC4_category,PI1_category,n,row_percent_within_MIC4,column_percent_within_PI1'];
for (const row of results.contingency) for (let j = 0; j < categories.length; j += 1) tableLines.push(csvLine([row.MIC4, categories[j], row.counts[j], row.rowPercent[j]?.toFixed(6) ?? '', row.colPercent[j]?.toFixed(6) ?? '']));
fs.writeFileSync(path.join(outputDir, 'phase_6_3_contingency_table.csv'), `${tableLines.join('\n')}\n`, 'utf8');
console.log(JSON.stringify(results, null, 2));
