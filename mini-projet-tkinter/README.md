# Mini projet 1 – Simulation de 3 processus avec Tkinter

Petit programme Python (Tkinter) qui ouvre **3 fenêtres** indépendantes, chacune simulant un « processus » :

| Fenêtre | Rôle |
|---------|------|
| **procces A** | Compteur qui s'incrémente chaque seconde |
| **p2_text_aletoire** | Texte aléatoire (8 à 10 lettres) régénéré toutes les 1,5 s |
| **p3_ligne_contenu** | Ligne qui se déplace en continu sur un canvas |

Fermer une fenêtre ne ferme pas les autres ; quand les 3 sont fermées, le programme s'arrête.

## Prérequis

- Python 3.x avec Tkinter (inclus par défaut sur Windows/macOS ; sous Linux : `sudo apt install python3-tk`)

## Lancer

```bash
python main.py
```

## Notions utilisées

- `Tk`, `Toplevel`, `Label`, `Canvas`
- `after()` pour les tâches périodiques
- `protocol("WM_DELETE_WINDOW", ...)` pour gérer la fermeture
- module `random` et `string`
