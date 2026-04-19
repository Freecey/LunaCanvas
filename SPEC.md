# LunaCanvas — Spécification Technique

## 1. Overview

**Nom du projet**: LunaCanvas  
**Type**: Outil CLI pour génération d'artwork musical via IA  
**Fonction**: Générer des pochettes d'album et visuels musicaux via l'API MiniMax  
**Utilisateurs cibles**: Artistes sous distribution IA de Cey (projet Freecey)

---

## 2. Architecture

### Stack technique

- **Langage**: Python 3.10+
- **CLI Framework**: Click + Rich (formatage)
- **HTTP Client**: requests (pour curl vers API MiniMax)
- **Image Processing**: Pillow
- **Testing**: pytest

### Structure des modules

```
src/
├── __init__.py              # Package marker
├── artwork_generator.py    # Génération via API MiniMax (curl)
├── style_presets.py         # Définitions des styles (Ambient, Electronic, etc.)
├── prompt_builder.py       # Construction de prompts depuis métadonnées
├── cover_formats.py         # Redimensionnement pour plateformes
└── cli.py                   # Interface CLI principale
```

---

## 3. Spécification des modules

### 3.1 artwork_generator.py

**Responsabilité**: Générer des images via l'API MiniMax Image Generation

**Fonctions**:
- `generate_artwork(prompt: str, output_path: str, size: str = "1024x1024") -> bool`
  - Appelle l'API MiniMax avec le prompt
  - Sauvegarde l'image dans `output_path`
  - Retourne True si succès, False sinon

**Configuration API**:
```python
MINIMAX_API_KEY = os.getenv("MINIMAX_API_KEY")
MINIMAX_API_URL = "https://api.minimax.chat/v1/image_generation"
```

**Process**:
1. Construire le payload JSON avec prompt et paramètres
2. Envoyer requête POST vers API MiniMax
3. Télécharger l'image générée
4. Sauvegarder en local

### 3.2 style_presets.py

**Responsabilité**: Définir les styles visuels prédéfinis

**Styles supportés**:
| Style | Description | Keywords |
|-------|-------------|----------|
| `ambient` | Flou lumineux, mystère | ethereal, soft glow, dreamy, misty |
| `electronic` | Futuriste, néons | neon, futuristic, geometric, cyber |
| `orchestral` | Classique, dramatique | dramatic, cinematic, classical, powerful |
| `lo-fi` | VHS, chaleureux | vintage, warm, grain, nostalgic |
| `synthwave` | Néon rétro | retro, neon sunset, 80s, vibrant |
| `organic` | Peinture, naturel | painterly, natural, textured, earthy |
| `minimalist` | Espaces vides | clean, typography, bold, sparse |

**Fonctions**:
- `get_style(name: str) -> dict`
- `list_styles() -> list[str]`
- `get_style_keywords(name: str) -> list[str]`

### 3.3 prompt_builder.py

**Responsabilité**: Construire des prompts détaillés depuis les métadonnées

**Fonctions**:
- `build_prompt(title: str, mood: str, genre: str, colors: list[str], style: str) -> str`
- `enhance_prompt(base_prompt: str, modifiers: list[str]) -> str`

**Paramètres d'entrée**:
- `title`: Titre de la chanson/album
- `mood`: Mood émotionnel (ethereal, dark, cheerful, melancholic, etc.)
- `genre`: Genre musical (ambient, electronic, classical, etc.)
- `colors`: Liste de couleurs dominantes
- `style`: Style visuel sélectionné

**Sortie**: Prompt optimisé pour génération IA (150-300 mots)

### 3.4 cover_formats.py

**Responsabilité**: Générer les différentes tailles pour chaque plateforme

**Formats supportés**:
| Plateforme | Dimensions | Ratio |
|------------|------------|-------|
| Spotify | 3000x3000 | 1:1 |
| YouTube | 1280x720 | 16:9 |
| Apple Music | 3000x3000 | 1:1 |
| Bandcamp | 3500x3500 | 1:1 |
| Thumbnail | 640x640 | 1:1 |

**Fonctions**:
- `generate_all_formats(input_path: str, output_dir: str) -> dict`
- `resize_image(input_path: str, output_path: str, width: int, height: int)`
- `get_format_spec(platform: str) -> dict`

### 3.5 cli.py

**Responsabilité**: Interface CLI interactive avec Rich

**Commandes**:

| Commande | Description | Options principales |
|----------|-------------|---------------------|
| `generate` | Générer une pochette | `--title`, `--mood`, `--genre`, `--colors`, `--style`, `--output` |
| `styles` | Lister les styles disponibles | `--verbose` |
| `formats` | Voir les spécifications formats | `--platform` |
| `batch` | Génération par lot | `--csv`, `--output-dir` |
| `preview` | Prévisualiser un prompt | `--title`, `--mood`, `--genre`, `--colors`, `--style` |

**Sortie**: Formatage Rich avec emojis, tables, barres de progression

---

## 4. Spécification API MiniMax

### Endpoint
```
POST https://api.minimax.chat/v1/image_generation
```

### Headers
```
Authorization: Bearer {MINIMAX_API_KEY}
Content-Type: application/json
```

### Payload
```json
{
  "model": "image-01",
  "prompt": "...",
  "aspect_ratio": "1:1",
  "response_format": "url"
}
```

### Response
```json
{
  "data": {
    "url": "https://..."
  },
  "status": 0,
  "message": "success"
}
```

---

## 5. Configuration environnementale

Variables d'environnement requises:
- `MINIMAX_API_KEY`: Clé API MiniMax

Optionnel:
- `LUNACANVAS_OUTPUT_DIR`: Répertoire de sortie par défaut
- `LUNACANVAS_DEFAULT_STYLE`: Style par défaut

---

## 6. Tests

**Fichiers**: `tests/test_lunacanvas.py`

**Couverture**:
- `test_style_presets`: Vérifier que tous les styles sont définis
- `test_prompt_builder`: Vérifier construction de prompt
- `test_cover_formats`: Vérifier les dimensions
- `test_generate_artwork_mock`: Mock de l'API

---

## 7. Données

**style_presets.json**: Configuration JSON des styles avec:
- `name`: Identifiant du style
- `description`: Description textuelle
- `keywords`: Liste de mots-clés pour le prompt
- `color_palette`: Palette de couleurs recommandée

---

## 8. Cas d'usage

### Génération simple
```bash
python src/cli.py generate "Ocean Dreams" --mood calm --genre ambient --colors blue,teal
```

### Batch processing
```bash
python src/cli.py batch --csv tracks.csv --output-dir ./output
```

### Preview prompt
```bash
python src/cli.py preview "Battle Theme" --mood epic --style orchestral --colors gold,red
```