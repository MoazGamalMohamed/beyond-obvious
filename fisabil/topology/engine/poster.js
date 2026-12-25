// node poster.js OUT.jpg [scale] ['{"cam":[..]}'] : the cover picture of the lecture (LEC.poster), 1920 x 1080 times scale; run b.sh first
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const [o, sc = '1', q = '{}'] = process.argv.slice(2), B = process.env.BUILD || '/home/user/work/eng/dist', br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage(); p.on('pageerror', e => console.log('[err]', e.message.slice(0, 500)));
  await p.goto('file://' + B + '/index.html'); await p.addScriptTag({ path: B + '/main.js' }); await p.evaluate(s => LEC.init(s), +sc);
  fs.writeFileSync(o, Buffer.from((await p.evaluate(s => LEC.poster(JSON.parse(s)), q)).split(',')[1], 'base64')); await br.close();
})();
