# Remplace l'icône par défaut par store/icone-512.png
set -e
command -v convert >/dev/null || { sudo apt-get update -qq && sudo apt-get install -y -qq imagemagick >/dev/null; }
res=android/app/src/main/res
rm -rf "$res/mipmap-anydpi-v26"
for d in mdpi:48 hdpi:72 xhdpi:96 xxhdpi:144 xxxhdpi:192; do
  for n in ic_launcher ic_launcher_round; do
    convert store/icone-512.png -resize ${d#*:}x${d#*:} "$res/mipmap-${d%:*}/$n.png"
  done
done
