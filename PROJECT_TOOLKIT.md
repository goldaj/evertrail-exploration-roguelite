# Contrôler les quatre modules de combat de la CI

Base de comparaison sur `develop` au commit `eeded402fb7c380730ada31b4d8952b738162012`. Le 26 décembre 2026, capacité `python-game-source-qa` vérifiée sur Agent Toolkit 0.11.1 au commit `523e0e49f1f8b31658f267d4bbf9733318e4a02c`. Contrôle local facultatif avec Git et un clone privé autorisé. Aucun accès privé requis dans la CI publique.

## Reproduire depuis la racine

```powershell
$env:AGENT_TOOLKIT_DIR = 'D:\chemin\agent-toolkit'
python -m py_compile game/combat.py game/units.py game/state.py game/app.py
python -m unittest discover -s tests -q
python -B tools/check_toolkit.py
```

Windows, Python 3.11.1 et Pygame 2.6.1. Les 20 tests historiques passent avant et après. Le contrôle complémentaire lit le module épinglé en mémoire. Les quatre sources du workflow passent la compilation et l’analyse AST. Fichier absent et syntaxe incorrecte échouent dans les deux cas. Un `return` au niveau du module passe l’analyse AST seule. Le test vérifie explicitement cette différence et le refus par le compilateur.

Le compilateur et les tests restent obligatoires pour la CI. Pour revenir au témoin, conserver les deux premières commandes. Aucune formule de combat commune applicable aux tours, au plateau ou aux adversaires. Aucune modification du moteur, du rendu ou de la difficulté. Les 20 tests ne couvrent pas une campagne complète au clavier.

## Maintenance

Le profil reste dans ce dépôt. Aucun changement de l’outil générique. Conserver les deux commandes, vérifier le catalogue, les tests et les écarts avant un changement de SHA. Aucune synchronisation automatique. La réversion de la PR retire uniquement le contrôle optionnel et sa documentation.
