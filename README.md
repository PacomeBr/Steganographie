# Stéganographie d'Images (LSB)

Un projet Python permettant de **cacher une image à l'intérieur d'une autre** grâce à la technique de stéganographie par les **bits de poids faible (LSB)**. Réalisé à l'origine dans le cadre d'un projet NSI.

## ✨ Principe de fonctionnement

Chaque canal de couleur (`R`, `G`, `B`) d'un pixel est codé sur 8 bits (1 octet)[cite: 2, 3, 4]. La modification des 2 derniers bits (bits de poids faible) d'un pixel étant quasi imperceptible à l'œil nu, ce programme utilise la méthode suivante :

1. **Encodage (`script encodage.py`) :**
   * Ouvre l'image principale et l'image à cacher via une boîte de dialogue (`tkinter`).
   * Convertit les deux images en mode `RGB`[cite: 4].
   * Pour chaque pixel et chaque canal (`R`, `G`, `B`), fusionne les **6 bits de poids fort** de l'image principale avec les **2 bits de poids fort** de l'image à cacher.
   * Sauvegarde le résultat dans **`image_cachee.png`** (format sans perte pour préserver les bits)[cite: 4].

2. **Décodage (`script decodage.py`) :**
   * Ouvre l'image contenant les données cachées.
   * Extrait les **2 derniers bits** de chaque canal (`R`, `G`, `B`) et les replace en position de **bits de poids fort** (en complétant par six `0` : `bits[6:] + "000000"`)[cite: 2, 3].
   * Sauvegarde l'image révélée dans **`image_decodee.png`**[cite: 3].

> **Note sur les pertes :** Comme seuls les 2 bits de poids fort de l'image cachée sont conservés, l'image décodée présente une perte de qualité (effet de postérisation / réduction du nombre de couleurs visibles), mais reste parfaitement reconnaissable[cite: 6].

## 🖼️ Exemple de résultat

| Image principale | Image à cacher | Image générée (cachée) | Image décodée (avec pertes) |
| :---: | :---: | :---: | :---: |
| ![Image principale](imageCouleur1.jpg) | ![Image à cacher](imageCouleur2.jpg) | ![Image cachée](image_cachee.jpg) | ![Image décodée](image_decodee.png) |

## 🛠️ Prérequis et installation

Le projet utilise **Python 3** ainsi que les bibliothèques **Pillow** (manipulation d'images) et **Tkinter** (sélection des fichiers via l'explorateur Windows)[cite: 2, 3, 4].

1. Clonez le dépôt :
   ```bash
   git clone [https://github.com/](https://github.com/)[ton-pseudo]/[nom-du-depot].git
   cd [nom-du-depot]
