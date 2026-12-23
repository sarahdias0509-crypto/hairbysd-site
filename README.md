# hairbysd-site

Site de Hair by SD, à Genève : lissages, soins botox, extensions et formations.

`index.html` est la page complète. Les images sont dedans : il suffit de l'ouvrir dans un navigateur. Il faut une connexion pour les polices.

## Dossiers

- `source/construire.py` : le texte, les prix et le style. Ce script fabrique `index.html`.
- `source/images/` : logo, cerises et teintes d'extensions.
- `source/mannequins/` : les mannequins utilisés, fabriqués par `source/mannequins.py`.
- `source/preparation/` : les scripts qui ont servi à découper les images.
- `tests/verifier.js` : ouvre la page et contrôle les prix.
- `anciennes-versions/` : les essais précédents. `muses` et `luxe` servent encore à la construction, ne pas les supprimer.

## Modifier la page

Changer `source/construire.py`, puis lancer :

```
python3 source/construire.py
```

Ne pas modifier `index.html` directement : la prochaine construction l'écraserait.

## Vérifier

Avec Playwright installé (`w` pour ordinateur, `x` pour téléphone) :

```
node tests/verifier.js w 13
node tests/verifier.js x 24
```

Les captures vont dans le dossier temporaire de l'ordinateur.

`source/preparation/nu.py` demande les photos d'origine des teintes et `muse.py` le modèle `isnet.onnx`. Ils ne sont pas dans ce dépôt et ne servent pas à construire la page.
