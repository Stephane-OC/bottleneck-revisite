[English (US)](README.md) • **Français** • [Portfolio](https://portfolio.stephane-dev.com/projets/bottleneck-revisite)

![BottleNeck • Fine wine spirit • Du vignoble aux données de vente](assets/bottleneck.png)

# BottleNeck • Ventes en ligne et qualité du catalogue

Une bouteille à 9,90 € s’est vendue à 36 exemplaires. Son prix passe inaperçu, mais son volume de ventes se distingue de celui des vins de prix comparable. Une promotion, une commande groupée ou une erreur de saisie pourrait-elle expliquer cet écart ?

Ce projet rapproche le catalogue d’un marchand de vins de ses ventes en ligne. L’équipe catalogue peut retrouver les données à corriger à la source. L’équipe commerciale dispose de son côté d’une sélection de produits à examiner en priorité.

[Rapport métier](https://stephane-oc.github.io/bottleneck-revisite/rapport_ventes_bottleneck.html) • [Rapport avec le code Python](https://stephane-oc.github.io/bottleneck-revisite/) • [Télécharger les résultats Excel](outputs/analyse_revisee.xlsx?raw=true) • [Notebook](analyse_ventes_bottleneck.ipynb) • [Démarche et tests](documentation_bottleneck.pdf)

Pour une lecture hors connexion, télécharger le dépôt puis ouvrir [la version technique](docs/index.html) ou [la version métier](docs/rapport_ventes_bottleneck.html) dans un navigateur.

## Quels enseignements pour les équipes ?

| Résultat | Décision proposée |
| --- | --- |
| **714 produits rapprochés sur 825** | 91 produits n’ont pas d’identifiant web et 20 autres ont un identifiant sans fiche correspondante. Conserver ces 111 lignes dans le suivi. Leurs ventes restent inconnues. |
| **5 751 unités** • **143 680,10 €** | L’estimation repose sur les prix du catalogue. Vérifier les factures, les remises et les retours avant tout rapprochement comptable. |
| **435 produits** représentent 80 % du chiffre d’affaires estimé | Le compteur initial en indiquait 590. Le calcul corrigé trie les produits par contribution décroissante et inclut celui qui fait franchir le seuil. |
| **24 produits** à examiner en premier | Ils représentent 12 203,30 € de ventes estimées. Les conserver dans le total et vérifier les commandes et les promotions. |

## Comment les priorités ont-elles été établies ?

**Python 3.12 • pandas • Pandera • scikit-learn • Matplotlib**

1. **Contrôler les sources.** Pandera signale neuf violations de règles sur sept lignes. Deux fiches web cumulent chacune deux erreurs. Pour répartir les corrections, il faut donc compter les lignes concernées.
2. **Éviter le double comptage.** La recherche explicite de doublons et la validation des jointures dans pandas passent les huit mêmes scénarios. La jointure impose une relation un à un et le contrôle explicite aide à retrouver la clé en cause.
3. **Croiser prix et ventes.** Les seuils de prix fondés sur l’écart interquartile et le Z-score servent de point de comparaison. Isolation Forest et Local Outlier Factor (LOF) examinent le prix et les unités vendues après mise à l’échelle par la médiane et l’écart interquartile. Le chiffre d’affaires, produit de ces deux variables, ferait double emploi.

![Prix et unités vendues des 714 produits selon la méthode de détection](outputs/03_profils.png)

Avec 20 voisins, LOF signale 30 produits, tous également repérés par Isolation Forest. En répétant le calcul avec 10 et 30 voisins, **24 références restent communes aux trois réglages**. Les six autres passent en seconde lecture. Cette comparaison mesure la stabilité des alertes. Il faudrait des erreurs confirmées pour évaluer la précision des modèles.

[16 tests de jointure](outputs/tests_variantes.csv) • [6 tests de validation](outputs/tests_pandera.csv) • [Pilotage du projet](suivi/pilotage.csv) • [Journal des essais](suivi/journal_ia.csv)

## Exécuter le projet

### Refaire l’analyse avec trois classeurs

Les rapports et le notebook exécuté se consultent sans les fichiers Excel. Pour refaire les calculs, placer les trois exports du projet BottleNeck initial dans le dossier `data/`, à la racine du projet. Utiliser les copies autorisées du même extrait, dans leur ordre d’origine. Les données sources sont conservées en local.

| Fichier local | Contenu |
| --- | --- |
| `data/erp.xlsx` | Catalogue, prix, coûts d’achat et stocks |
| `data/liaison.xlsx` | Correspondance entre identifiants ERP et web |
| `data/web.xlsx` | Fiches produits et volumes de ventes |

Le notebook rejoue les règles du P6 et vérifie le résultat avec une empreinte SHA-256 calculée sur l’ancien tableau. Le contrôle porte sur les en-têtes et les valeurs dans leur ordre d’origine, après normalisation des nombres à huit décimales. Un nouvel extrait nécessite un nouveau témoin validé séparément.

Le classeur révisé est disponible dans ce dépôt. Pour retrouver les 24 produits à contrôler en premier, filtrer la colonne `revue_prioritaire` sur `VRAI`. Chaque exécution complète génère deux classeurs.

| Fichier généré | Usage |
| --- | --- |
| `outputs/df_final_analyse.xlsx` | Reconstitution du P6 initial, 714 lignes et 23 colonnes |
| `outputs/analyse_revisee.xlsx` | Analyse révisée, 714 lignes et 31 colonnes, avec les alertes et les priorités |

### Windows • PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Ouvrir `analyse_ventes_bottleneck.ipynb` dans VS Code ou Jupyter, sélectionner l’environnement virtuel et exécuter toutes les cellules depuis la racine du projet. Les sections 8 et 9 peuvent aussi être exécutées avec les deux CSV de suivi seuls. Chaque tâche réalisée a le même poids dans la barre de progression.

### Générer les rapports

Enregistrer le notebook exécuté, puis lancer la commande suivante.

```powershell
python exporter_pages.py
```

Le script convertit les résultats enregistrés sans relancer les calculs. Il produit deux pages reliées entre elles dans `docs/`. Les deux présentent les mêmes résultats. Seule la page `index.html` affiche le code Python. Après une modification, refaire l’export pour actualiser les pages.

**Stephane-OC** • [Portfolio](https://portfolio.stephane-dev.com/) • [Veille technologique](https://portfolio.stephane-dev.com/veille)
