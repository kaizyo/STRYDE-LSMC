# LSMC — Règlement intérieur

Le règlement intérieur du **Los Santos Medical Center** sur Stryde RP, publié sur GitBook par Git Sync.

Ce dépôt est indépendant du règlement du serveur (`kaizyo/STRYDE-RP`) : il ne le modifie pas et ne le remplace pas.

## Organisation

```
gitbook-docs.yaml        ← configuration du site GitBook (Git Sync au niveau du site)
.gitbook.yaml            ← dit à GitBook que le contenu est dans docs/ (Git Sync au niveau d'un espace)
docs/
  README.md              ← page d'accueil
  SUMMARY.md             ← menu de gauche (ordre des pages)
  essentiel.md           ← les 10 règles d'or
  service/               ← chapitres 1 à 3 (H, F, S)
  terrain/               ← chapitres 4 à 6 (I, M, R)
  discipline/            ← chapitres 7 et 8 (D, sanctions)
  ressources/            ← lexique, modèles, versions
  images/                ← logo, couverture, bannières, images des cartes
outils/
  gen_visuals.py         ← régénère tous les visuels
```

> Les images sont dans `docs/images/` et non dans `docs/.gitbook/assets/` : l'envoi par glisser-déposer sur GitHub ignore les fichiers et dossiers dont le nom commence par un point.

## Modifier le règlement

1. Modifie la page concernée dans `docs/` (ou directement dans GitBook : la synchronisation marche dans les deux sens).
2. Ajoute une entrée datée dans `docs/ressources/versions.md`.
3. Si tu ajoutes une page, ajoute-la aussi dans `docs/SUMMARY.md`.

Chaque règle porte un numéro d'article (`H1`, `S4`, `D5`…). Ne renumérote jamais un article existant : les rapports et les sanctions y font référence. Ajoute plutôt un nouveau numéro à la suite.

## Modifier les visuels

Le logo d'origine est dans `outils/source/logo-original.png`. Les bannières et les cartes sont générées à partir de lui (Python 3, Pillow, NumPy, `rsvg-convert`, ImageMagick, police Inter) :

```bash
# 1. détourer le logo (fond blanc -> transparent)
python3 outils/detourer_logo.py outils/source/logo-original.png docs/images/lsmc-logo-transparent.png
# 2. régénérer couverture, bannières, cartes et logos
python3 outils/gen_visuals.py docs/images
```

Les titres, sous-titres et icônes de chaque page sont dans la liste `PAGES` en bas de `gen_visuals.py`. Les couleurs sont en haut du fichier.

## Identité visuelle

Les couleurs sont relevées sur le logo LSMC.

| Élément            | Valeur                                  |
| ------------------ | --------------------------------------- |
| Cyan               | `#3dbdf0`                               |
| Bleu               | `#4f7fff`                               |
| Vert               | `#2cc36b`                               |
| Citron             | `#c2ff6e`                               |
| Fond nuit          | `#03060b` → `#04110f`                   |
| Police             | Inter (ExtraBold pour les titres)       |
| Logo détouré       | `docs/images/lsmc-logo-transparent.png` |
| Icône carrée       | `docs/images/lsmc-logo.png` (favicon, icône du site) |
| Logo horizontal    | `docs/images/lsmc-wordmark-light.png` (fond sombre), `lsmc-wordmark-dark.png` (fond clair) |
