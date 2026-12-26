# StatMessie — version 2.0

Bibliothèque pédagogique Python 3, sans dépendance statistique externe. Les modules sont à utiliser depuis le dossier décompressé (ou en ajoutant ce dossier au chemin Python). Ce n'est pas une interface graphique.

## Contenu
- `core.py` : validation, effectifs et sommes.
- `descriptive.py` : moyenne, médiane, mode, variance, écart-type, quartiles, valeurs aberrantes, covariance et corrélation.
- `graphiques.py` : données pour histogramme et boîte à moustaches (pas de tracé).
- `probabilites.py` : probabilités conditionnelles, union, Bayes, dénombrement.
- `lois.py` : Bernoulli, binomiale, Poisson, géométrique, hypergéométrique, uniformes, exponentielle, normale, khi-deux, Student, Fisher.
- `va.py` : variables aléatoires discrètes finies et lois conjointes.
- `est.py` : estimation ponctuelle, moments, maximum de vraisemblance et intervalle normal approché.
- `tests_statistiques/` : paquet regroupant Student, Khi-deux, Fisher, Kolmogorov-Smirnov et Shapiro-Wilk (deux méthodes).
- `distributions.py` : calculs numériques partagés avec les lois ; `tests_statistiques/commun.py` : fonctions communes aux tests.
- `tests/` : tests automatisés, distincts des tests statistiques.

Les modules des premières étapes qui n'étaient pas disponibles dans les archives précédentes ont été reconstitués ; leur API peut différer de tes anciennes versions. Conserve tes anciens fichiers avant de remplacer quoi que ce soit.

## Démarrage
Ouvrir ce dossier dans VS Code. Dans le terminal, lancer :
```sh
python -m unittest discover -v
```
Exemple :
```python
from est import MOY, VARR, erreur_standard
from tests_statistiques.student import student_une_moyenne
from tests_statistiques.shapiro_wilk import shapiro_wilk_tableau, shapiro_wilk_p_value
x = [10, 12, 14, 16, 18]
print(MOY(x), VARR(x), erreur_standard(x))
print(student_une_moyenne(x, moyenne_H0=12))
print(shapiro_wilk_tableau(x, alpha=.05))
print(shapiro_wilk_p_value(x, alpha=.05))
```

## Conventions
`MOY` = moyenne ; `VARR` = variance corrigée (division par n-1). Dans `descriptive.variance`, la valeur par défaut est la variance descriptive (division par n) ; `corrigee=True` donne la variance corrigée. Quartiles : rangs plafond(n/4) et plafond(3n/4), médiane usuelle. `ecart_type` est écrit en entier. Les modules de lois conservent les noms explicites `esperance`, `variance`, `repartition`, etc.

## Tests d'hypothèses
Les résultats comportent statistique, p_value, alpha, décision. Rejet de H0 si p <= alpha ; sinon non-rejet, ce qui ne prouve pas H0.
- Student : une moyenne, paires, deux moyennes indépendantes (Welch), bilatéraux.
- Khi-deux : ajustement (préciser ddl si paramètres estimés), indépendance, variance normale (bilatéral).
- Fisher : comparaison bilatérale de deux variances normales indépendantes.
- Kolmogorov-Smirnov : un échantillon, loi continue entièrement spécifiée, sans ex aequo ; p-value asymptotique approchée. Ne pas utiliser cette calibration si les paramètres sont estimés sur les données.
- Shapiro-Wilk : coefficients tabulés pour n=3 à 30 ; seuils tabulés 5 % et 1 % (table de valeurs critiques jusqu'à 50, mais calcul de W limité à 30). P-value approchée de Royston à partir de W et de coefficients arrondis. La méthode par tableau ne fournit pas de p-value. Les tables sont reprises du module précédent ; elles ne constituent pas une certification des tables du cours.

Les conditions statistiques (indépendance, normalité, effectifs attendus suffisants, etc.) restent à vérifier par l'utilisateur. Les tests automatisés vérifient des cas particuliers, pas toutes les situations numériques. Les p-values très petites peuvent être arrondies à zéro.

## Estimation
`maximum_vraisemblance(x, loi)` accepte bernoulli, poisson, exponentielle et normale. Pour la normale, renvoie (moyenne, variance MV). Pour l'exponentielle, renvoie le taux. `intervalle_confiance` est un intervalle normal approché pour la moyenne, à utiliser lorsque cette approximation est justifiée ; ce n'est pas un intervalle de Student exact.

## Architecture 2.0

Les modules de calcul restent à la racine. Le paquet `tests_statistiques` expose aussi les fonctions principales :

```python
from tests_statistiques import student_une_moyenne, shapiro_wilk_p_value
```

Une future interface peut appeler ces fonctions sans dépendre des détails de calcul. Les résultats sont des dictionnaires ; Shapiro-Wilk fournit notamment `W`, les autres tests `statistique`. Les anciens imports directs `from student import ...` doivent être remplacés par les imports du paquet. Aucun écran graphique n'est inclus dans cette version.

Les p-values sont numériques ou approchées selon le test. Pour Kolmogorov-Smirnov, la loi doit être continue et entièrement spécifiée ; ne pas utiliser cette calibration si ses paramètres ont été estimés sur le même échantillon. Les tables de Shapiro-Wilk couvrent n=3 à 30 pour les coefficients ; la méthode p-value est approchée.

# StatMessie 3.0 — couche pédagogique

Cette version ajoute `pedagogie.py` au moteur de la version précédente. Les appels directs aux fonctions de calcul restent disponibles et leurs résultats ne changent pas. Aucune dépendance statistique externe n'est ajoutée. Ce n'est pas encore une application graphique.

## Utilisation

```python
from descriptive import moyenne, variance
from pedagogie import expliquer

x = [10, 12, 14, 16, 18]
fiche = expliquer(moyenne, x)
print(fiche['formule'])
print(fiche['explication'])
print(fiche['etapes'])
print(fiche['resultat'])
x[0] = 20
nouvelle_fiche = expliquer(moyenne, x)
print(nouvelle_fiche['resultat'])  # 16
print(expliquer(variance, x, corrigee=True))
```

`expliquer` exécute la fonction choisie et renvoie un dictionnaire : `operation`, `module`, `formule` (LaTeX), `explication`, `entrees`, `contexte`, `resultat`, `etapes`. Les fiches sont des instantanés : après modification des données, rappeler `expliquer`. Les erreurs de validation du moteur sont propagées. Les formules sont du texte LaTeX : leur rendu graphique sera à intégrer dans la future interface.

Les notices couvrent les fonctions publiques de statistique descriptive, probabilités, estimation, préparation des graphiques, tests et fonctions numériques de répartition ; les méthodes des lois usuelles et des variables aléatoires sont également prises en charge. Les étapes sont détaillées pour la moyenne, la variance, l'écart-type et les quartiles ; pour les autres opérations elles peuvent rester générales (entrées, formule, résultat), avec des étapes supplémentaires pour les tests. Les paramètres et les conditions d'application restent à vérifier. Les p-values et tables conservent les limites de la version précédente.

Exemple de test :
```python
from tests_statistiques import student_une_moyenne
from pedagogie import expliquer
fiche = expliquer(student_une_moyenne, [10, 12, 14, 16, 18], moyenne_H0=12)
print(fiche['resultat']['decision'])
```

Lancer les exemples : `python exemple_pedagogie.py` ou `python exemple_moyenne.py`.
Vérifier les tests : `python -m unittest discover -v`.
