// Build step: world map (TopoJSON) with Mongolian country names + vendor scripts for the globe
const fs = require('fs');
const path = require('path');
const topo = require('world-atlas/countries-110m.json');
const countries = require('i18n-iso-countries');
countries.registerLocale(require('i18n-iso-countries/langs/mn.json'));
countries.registerLocale(require('i18n-iso-countries/langs/en.json'));

for (const g of topo.objects.countries.geometries) {
  const id = String(g.id || '').padStart(3, '0');
  const a2 = g.id ? countries.numericToAlpha2(id) : null;
  const mn = a2 ? countries.getName(a2, 'mn') : null;
  const en = a2 ? countries.getName(a2, 'en') : null;
  g.properties = { name: mn || (g.properties && g.properties.name) || '', en: en || (g.properties && g.properties.name) || '' };
  if (id === '496') g.properties.home = 1; // Mongolia
}
const out = path.join('public', 'assets');
fs.mkdirSync(path.join(out, 'vendor'), { recursive: true });
fs.writeFileSync(path.join(out, 'countries.json'), JSON.stringify(topo));
for (const [pkg, file] of [['d3-array', 'd3-array.min.js'], ['d3-geo', 'd3-geo.min.js'], ['topojson-client', 'topojson-client.min.js']]) {
  fs.copyFileSync(path.join('node_modules', pkg, 'dist', file), path.join(out, 'vendor', file));
}
console.log('globe data written:', topo.objects.countries.geometries.length, 'countries');
