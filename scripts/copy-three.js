const fs = require('fs');
fs.copyFileSync('node_modules/three/build/three.module.js', 'www/three.module.js');
console.log('three.js copié dans www/');
