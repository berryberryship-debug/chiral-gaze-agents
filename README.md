# chiral-gaze-agents

Simulation multi-agents en 3D : regard, mémoire hebbienne, spin chiral, vulnérabilité spatiale et humeur.

> **Statut : projet exploratoire.** Les sections marquées *(proposé)* ne sont pas encore implémentées ni testées. Les paramètres sont des valeurs de départ, pas des valeurs validées.

## Aperçu

36 agents évoluent sur une grille de 6 × 6 × 3 (108 nœuds). Chaque agent a une position, une orientation du regard, une couleur et une mémoire de ses rencontres. Les interactions dépendent de la distance, de l'orientation et de l'historique.

## Fonctionnalités

- **Dérive synesthésique** : la couleur de chaque agent évolue au cours du temps.
- **Mémoire historique `M_ij`** : matrice de renforcement de type hebbien entre agents.
- **Interactions dépendantes du regard** : l'effet d'un agent sur un autre dépend de son orientation `theta`.
- **Spin chiral à trois états** : harmonique (+1), intrusif (−1), neutre (0).
- **Zones de vulnérabilité** : frontale, latérale, dorsale.
- **Familiarité (immunité)** : une mémoire positive réduit l'effet des intrusions.

## Paramètres principaux

| Paramètre | Rôle |
|---|---|
| `sigma_crit` | rayon critique spatial des interactions |
| `alpha_mem` | taux de renforcement de la mémoire |

*(À compléter avec les valeurs et unités réelles du code.)*

## Couche psychologique *(proposé)*

Remplacer l'humeur discrète par deux variables continues par agent, d'après le modèle circumplexe de l'affect :

- **valence** : agréable ↔ désagréable ;
- **activation** : calme ↔ tendue.

Trois couplages envisagés :

1. contagion de la valence, pondérée par `M_ij` et le regard ;
2. activation augmentée par les intrusions subies, avec décroissance temporelle ;
3. espace personnel dépendant de l'activation.

## Pistes de développement

- Vectorisation du calcul des distances et des interactions (O(n²) actuellement).
- Détection de groupes émergents et analyse de la mémoire collective.
- Visualisation 3D (positions, vecteurs de regard) et métriques (cohésion, entropie spatiale).
- Chocs environnementaux et balayages de paramètres (`sigma_crit`, `alpha_mem`).

## Installation et utilisation

*(À compléter : dépendances, commande de lancement.)*

Dépendances probables d'après les extraits : `numpy`, `scipy`, `matplotlib`.

## Cadre conceptuel

Le projet s'inscrit dans une réflexion phénoménologique sur l'« entre-deux » et la configuration spatiale de l'expérience. La formule de l'auteur :

`1a^4d∇-[0a^1d∈ 0b^2d,(1,2,3)]-1b^3dΨ`

Ce cadre sert d'**analogie** pour structurer le modèle. Il n'est pas une validation empirique des résultats de la simulation.

## Références

- Russell, J. A. (1980). A circumplex model of affect. *Journal of Personality and Social Psychology*, 39(6).
- Hatfield, E., Cacioppo, J. T., & Rapson, R. L. (1994). *Emotional Contagion*. Cambridge University Press.
- Hall, E. T. (1966). *The Hidden Dimension*. Doubleday.
- Hesam, A., Breitwieser, L., Rademakers, F., & Al-Ars, Z. (2021). GPU Acceleration of 3D Agent-Based Biological Simulations. DOI : 10.1109/IPDPSW52791.2021.00040 (pistes de performance).

## Licence

*(À choisir.)*
# chiral-gaze-agents
Simulation multi-agents en 3D (grille 6×6×3) : regard, mémoire hebbienne, spin chiral, vulnérabilité spatiale et humeur (valence/activation).
