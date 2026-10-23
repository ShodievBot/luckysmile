const fs = require('fs');
const path = require('path');
const sharp = require('sharp');

const roots = [
  path.join(process.cwd(), 'public/images/doctors/photo'),
  path.join(process.cwd(), 'public/images/doctors'),
  path.join(process.cwd(), 'photo')
];

const doctors = [
  { key: 'dilmurod', variants: ['dilmurod', 'dilмurod', 'абсаламов', 'absalamov'] },
  { key: 'firdavs', variants: ['firdavs', 'фирдавс', 'djuraev', 'джураев'] },
  { key: 'shaxzod', variants: ['shaxzod', 'shahzod', 'шахзод', 'бахронов', 'baxronov', 'bakhronov'] },
  { key: 'tatyana', variants: ['tatyana', 'tatiana', 'татьяна'] }
];

function walk(dir) {
  if (!fs.existsSync(dir)) return [];
  const result = [];
  for (const item of fs.readdirSync(dir)) {
    const full = path.join(dir, item);
    const stat = fs.statSync(full);
    if (stat.isDirectory()) {
      result.push(...walk(full));
    } else {
      result.push(full);
    }
  }
  return result;
}

async function main() {
  const files = roots.flatMap(walk).filter(file => /\.(png|jpg|jpeg|webp)$/i.test(file));
  const outDir = path.join(process.cwd(), 'public/images/doctors');
  fs.mkdirSync(outDir, { recursive: true });

  console.log('Найденные фото:');
  files.forEach(f => console.log('-', path.relative(process.cwd(), f)));

  for (const doctor of doctors) {
    const found = files.find(file => {
      const name = path.basename(file).toLowerCase();
      return doctor.variants.some(v => name.includes(v.toLowerCase()));
    });

    if (!found) {
      console.log(`Фото не найдено для: ${doctor.key}`);
      continue;
    }

    const out = path.join(outDir, `${doctor.key}.webp`);

    await sharp(found)
      .rotate()
      .resize({
        width: 720,
        height: 900,
        fit: 'cover',
        position: 'top'
      })
      .webp({ quality: 82 })
      .toFile(out);

    console.log(`Готово: ${path.relative(process.cwd(), out)} из ${path.relative(process.cwd(), found)}`);
  }
}

main().catch(err => {
  console.error(err);
  process.exit(1);
});
