const fs = require('fs');
fs.copyFileSync('node_modules/three/build/three.module.js', 'www/three.module.js');
for (const f of ['loaders/GLTFLoader.js', 'utils/BufferGeometryUtils.js']) {
  fs.mkdirSync('www/addons/' + f.split('/')[0], { recursive: true });
  fs.copyFileSync('node_modules/three/examples/jsm/' + f, 'www/addons/' + f);
}
console.log('three.js copié dans www/');
