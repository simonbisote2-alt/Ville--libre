# Ville Libre pour Android

Il faut un ordinateur avec Node.js 22 ou plus et Android Studio (récent).

1. Avant tout, remplacez `com.exemple.villelibre` dans `capacitor.config.json`
   par votre identifiant (ex. `com.votrenom.villelibre`). Il ne peut plus changer après publication.
2. Dans ce dossier :

       npm install
       npm run prepare-web
       npx cap add android
       npm run sync
       npx cap open android

3. Dans Android Studio : vérifiez que targetSdkVersion vaut 36 (fichier `android/variables.gradle`).
4. Testez sur votre téléphone avec le bouton Run.
5. Menu Build > Generate Signed App Bundle > Android App Bundle.
   Gardez précieusement le fichier de clé et ses mots de passe.
6. Envoyez le fichier `.aab` dans Play Console (test fermé d'abord).

Il reste à fournir : icône 512x512, image de présentation 1024x500, captures d'écran,
description et politique de confidentialité (une page web publique).
