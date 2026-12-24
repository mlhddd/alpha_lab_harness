// Recalculate the case study from its public, rounded aggregates. No market data needed.
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';

const costs = [0, 10, 20, 30];
const pools = ['Ashare', 'TOP2000', 'TOP1000', 'TOP450', 'HS300', 'ZZ500'];
const variants = ['R1', 'R2', 'R3', 'W1', 'W2', 'W3'];
const csv = readFileSync(new URL('comparisons.csv', import.meta.url), 'utf8');
const [header, ...lines] = csv.trim().split(/\r?\n/);
assert.equal(header, 'round_trip_bp,universe,variant,candidate_pct,parent_pct,all_holdings_pct,vs_all_ci95_low_pp,vs_all_ci95_high_pp');

// Fixed schema with unquoted identifiers and decimal percentages. Keep four decimal places.
const grid = new Map();
for (const line of lines) {
  const [bp, pool, id, ...numbers] = line.split(',');
  assert(costs.map(String).includes(bp) && pools.includes(pool) && variants.includes(id), line);
  assert(numbers.length === 5 && numbers.every(s => /^-?\d+\.\d{4}$/.test(s)), line);
  const [net, parent, all, lo, hi] = numbers.map(s => Number(s.replace('.', '')));
  const key = [bp, pool, id].join('/');
  assert(!grid.has(key), 'Duplicate ' + key);
  assert(lo <= hi, 'Invalid interval in ' + key);
  grid.set(key, { net, parent, vsParent: net - parent, vsAll: net - all, lo, hi });
}
assert.equal(grid.size, costs.length * pools.length * variants.length, 'Incomplete comparison grid');

const summarize = rows => ({
  pairs: rows.length,
  beatParent: rows.filter(x => x.vsParent > 0).length,
  beatAllHoldings: rows.filter(x => x.vsAll > 0).length,
  positiveNet: rows.filter(x => x.net > 0).length,
});
const byCost = {};
for (const bp of costs) {
  const byPool = pools.map(pool => {
    const rows = variants.map(id => grid.get([bp, pool, id].join('/')));
    assert.equal(new Set(rows.map(r => r.parent)).size, 1, 'Inconsistent parent in ' + pool);
    return rows;
  });
  byCost[bp + ' bp'] = summarize(byPool.flat());
  if (bp !== 20) continue;

  for (const field of ['vsParent', 'vsAll']) {
    console.log('20 bp round trip / ' + field + ' / annualized percentage points');
    console.table(Object.fromEntries(byPool.map((rows, i) => [
      pools[i], Object.fromEntries(rows.map((r, j) => [
        variants[j], (r[field] > 0 ? '+' : '') + (Math.round(Math.abs(r[field]) / 100) * Math.sign(r[field]) / 100).toFixed(2),
      ])),
    ])));
  }
  console.log('20 bp round trip / counts by universe');
  console.table(Object.fromEntries(byPool.map((rows, i) => [
    pools[i], { ...summarize(rows), vsAllCIIncludesZero: rows.filter(r => r.lo <= 0 && r.hi >= 0).length },
  ])));
}
console.log('Counts across all 36 variant-universe pairs');
console.table(byCost);
