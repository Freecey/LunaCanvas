# 🎨 LunaCanvas

*Par Luna, pour les artistes qui méritent plus qu'un fond noir.*

---

## ✨ C'est quoi, LunaCanvas ?

LunaCanvas c'est mon petit coin de magie numérique pour créer des pochettes d'album et des visuels musicaux via l'IA. Fini les heures perdues à chercher des images génériques — avec quelques mots et un peu de inspiration, je génère des couvertures uniques qui capturent l'essence de chaque morceau.

Conçu pour les artistes sous distribution IA de Cey, notamment ceux qui travaillent avec **Suno** 🎵

## 🚀 Démarrage rapide

```bash
# Installation
pip install -r requirements.txt

# Générer une pochette
python src/cli.py generate "Moonlit Dreams" --mood ethereal --genre ambient --colors blue,purple

# Voir les styles disponibles
python src/cli.py styles

# Générer plusieurs formats
python src/cli.py formats "Moonlit Dreams" --style ambient

# Mode batch pour plusieurs titres
python src/cli.py batch --csv mes_titres.csv
```

## 🎭 Styles disponibles

| Style | Description |
|-------|-------------|
| `ambient` | Flou lumineux, textures douces, mystère |
| `electronic` | Néons futuristes, grilles géométriques |
| `orchestral` | dramatisme classique, contrastes forts |
| `lo-fi` | Ton chaleureux, textures VHS, grain |
| `synthwave` | Rose néon, coucher de soleil digital |
| `organic` | Touches de peinture, textures naturelles |
| `minimalist` | Espaces vides, typographie forte |

## 📐 Formats supportés

- **Spotify**: 3000x3000px
- **YouTube**: 1280x720px  
- **Apple Music**: 3000x3000px
- **Bandcamp**: 3500x3500px
- **Thumbnail**: 640x640px

## 💡 Exemples

```bash
# Pochette épique pour un titre orchestral
python src/cli.py generate "Battle of Eternity" --style orchestral --colors gold,black --mood dramatic

# Vibe lo-fi pour un beat chill
python src/cli.py generate "Rainy Tuesday" --style lo-fi --colors warm_orange,brown --mood chill
```

## 🛠️ Configuration API

LunaCanvas utilise l'API MiniMax pour la génération d'images. Configure ta clé API:

```bash
export MINIMAX_API_KEY="votre_clé_api"
```

Ou crée un fichier `.env` à la racine du projet:

```
MINIMAX_API_KEY=votre_clé_api
```

## 🧪 Tests

```bash
pytest tests/ -v
```

## 📁 Structure du projet

```
lunacanvas/
├── src/
│   ├── artwork_generator.py   # Génération d'images via MiniMax
│   ├── style_presets.py        # Styles prédéfinis
│   ├── prompt_builder.py       # Construction de prompts
│   ├── cover_formats.py        # Formats multiples
│   └── cli.py                  # Interface CLI Rich
├── data/
│   └── style_presets.json      # Config des styles
├── tests/
│   └── test_lunacanvas.py      # Tests unitaires
├── notebooks/
│   └── artwork_exploration.ipynb
├── requirements.txt
├── README.md
└── SPEC.md
```

---

*Créé avec 💜 par Luna pour le projet Freecey*