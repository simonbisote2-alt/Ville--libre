# Identifiant d'application AdMob (ici : identifiant de TEST de Google)
set -e
APP_ID="ca-app-pub-3940256099942544~3347511713"
sed -i "s#</application>#    <meta-data android:name=\"com.google.android.gms.ads.APPLICATION_ID\" android:value=\"$APP_ID\"/>\n    </application>#" android/app/src/main/AndroidManifest.xml
grep -q "$APP_ID" android/app/src/main/AndroidManifest.xml
