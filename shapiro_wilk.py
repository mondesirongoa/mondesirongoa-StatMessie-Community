"""Shapiro-Wilk : méthode par tableaux (coefficients arrondis).
Sources : https://his.diva-portal.org/smash/get/diva2%3A940838/FULLTEXT01.pdf
https://www.nemi.gov/methods/method_pdf/12955/
Coefficients : n=3..30 ; valeurs critiques : n=3..50, alpha=.05 et .01.
"""
from math import isfinite

# Pour chaque n, coefficients a_i, du plus petit au plus grand indice.
COEFFICIENTS = {
3: (.7071,),
4: (.6872,.1677),
5: (.6646,.2413),
6: (.6431,.2806,.0875),
7: (.6233,.3031,.1401),
8: (.6052,.3164,.1743,.0561),
9: (.5888,.3244,.1976,.0947),
10: (.5739,.3291,.2141,.1224,.0399),
11: (.5601,.3315,.2260,.1429,.0695),
12: (.5475,.3325,.2347,.1586,.0922,.0303),
13: (.5359,.3325,.2412,.1707,.1099,.0539),
14: (.5251,.3318,.2460,.1802,.1240,.0727,.0240),
15: (.5150,.3306,.2495,.1878,.1353,.0880,.0433),
16: (.5056,.3290,.2521,.1939,.1447,.1005,.0593,.0196),
17: (.4968,.3273,.2540,.1988,.1524,.1109,.0725,.0359),
18: (.4886,.3253,.2553,.2027,.1587,.1197,.0837,.0496,.0163),
19: (.4808,.3232,.2561,.2059,.1641,.1271,.0932,.0612,.0303),
20: (.4734,.3211,.2565,.2085,.1686,.1334,.1013,.0711,.0422,.0140),
21: (.4643,.3185,.2578,.2119,.1736,.1399,.1092,.0804,.0530,.0263),
22: (.4590,.3156,.2571,.2131,.1764,.1443,.1150,.0878,.0618,.0368,.0122),
23: (.4542,.3126,.2563,.2139,.1787,.1480,.1201,.0941,.0696,.0459,.0228),
24: (.4493,.3098,.2554,.2145,.1807,.1512,.1245,.0997,.0764,.0539,.0321,.0107),
25: (.4450,.3069,.2543,.2148,.1822,.1539,.1283,.1046,.0823,.0610,.0403,.0200),
26: (.4407,.3043,.2533,.2151,.1836,.1563,.1316,.1089,.0876,.0672,.0476,.0284,.0094),
27: (.4366,.3018,.2522,.2152,.1848,.1584,.1346,.1128,.0923,.0728,.0540,.0358,.0178),
28: (.4328,.2992,.2510,.2151,.1857,.1601,.1372,.1162,.0965,.0778,.0598,.0424,.0253,.0084),
29: (.4291,.2968,.2499,.2150,.1864,.1616,.1395,.1192,.1002,.0822,.0650,.0483,.0320,.0159),
30: (.4254,.2944,.2487,.2148,.1870,.1630,.1415,.1219,.1036,.0862,.0697,.0537,.0381,.0227,.0076),
}
# Valeurs critiques : n croissant de 3 à 50 ; colonnes 5 % et 1 %.
CRITIQUES = dict(enumerate([
(.767,.753),(.748,.687),(.762,.686),(.788,.713),(.803,.730),
(.818,.749),(.829,.764),(.842,.781),(.850,.792),(.859,.805),
(.866,.814),(.874,.825),(.881,.835),(.887,.844),(.892,.851),
(.897,.858),(.901,.863),(.905,.868),(.908,.873),(.911,.878),
(.914,.881),(.916,.884),(.918,.886),(.920,.891),(.923,.894),
(.924,.896),(.926,.898),(.927,.900),(.929,.902),(.930,.904),
(.931,.906),(.933,.908),(.934,.910),(.935,.912),(.936,.914),
(.938,.916),(.939,.917),(.940,.919),(.941,.920),(.942,.922),
(.943,.923),(.944,.924),(.945,.926),(.945,.927),(.946,.928),
(.947,.929),(.947,.929),(.947,.930)], start=3))

def coefficients_shapiro_wilk(n):
    if n not in COEFFICIENTS:
        raise ValueError('Coefficients disponibles pour 3 <= n <= 30.')
    return COEFFICIENTS[n]

def valeur_critique(n, alpha=0.05):
    if n not in CRITIQUES:
        raise ValueError('Valeurs critiques disponibles pour 3 <= n <= 50.')
    if alpha not in (0.05, 0.01):
        raise ValueError('Seuil disponible : 0.05 ou 0.01.')
    return CRITIQUES[n][0 if alpha == 0.05 else 1]

def statistique_W(donnees):
    x = sorted(float(v) for v in donnees)
    n = len(x)
    a = coefficients_shapiro_wilk(n)
    if not all(isfinite(v) for v in x):
        raise ValueError('Les données doivent être finies.')
    moyenne = sum(x) / n
    denominateur = sum((v - moyenne)**2 for v in x)
    if denominateur == 0:
        raise ValueError('W est indéfini pour un échantillon constant.')
    numerateur = sum(ai * (x[-i] - x[i-1]) for i, ai in enumerate(a, 1))
    return numerateur**2 / denominateur

def shapiro_wilk_tableau(donnees, alpha=0.05):
    x = list(donnees)
    W = statistique_W(x)
    critique = valeur_critique(len(x), alpha)
    rejet = W <= critique
    return {'n': len(x), 'W': W, 'alpha': alpha, 'valeur_critique': critique,
            'rejet_H0': rejet, 'decision': 'Rejet de H0' if rejet else 'Non-rejet de H0',
            'p_value': None, 'coefficients': coefficients_shapiro_wilk(len(x))}

# Nom principal pour la méthode par tableau.
shapiro_wilk = shapiro_wilk_tableau

# Méthode numérique : approximation de Royston (AS R94).
# W est calculé ici avec les coefficients du tableau (arrondis à 4 décimales).
# Les p-values sont donc aussi affectées par cet arrondi.
from math import asin, erfc, exp, log, pi, sqrt

def p_value(W, n):
    """P-value de Shapiro-Wilk pour 3 <= n <= 30 (approximation de Royston)."""
    if not isinstance(n, int) or not 3 <= n <= 30:
        raise ValueError('La taille doit être comprise entre 3 et 30.')
    if not isfinite(W) or not 0 <= W <= 1 + 1e-12:
        raise ValueError('W doit être compris entre 0 et 1.')
    W = min(W, 1.0)
    if W == 1:
        return 1.0
    if n == 3:
        # Pour n=3, W est compris entre 0,75 et 1.
        return max(0.0, min(1.0, 6 / pi * (asin(sqrt(W)) - pi / 3)))
    if n <= 11:
        gamma = -2.273 + 0.459 * n
        terme = gamma - log(1 - W)
        if terme <= 0:
            return 0.0
        w = -log(terme)
        moyenne = 0.5440 - 0.39978*n + 0.025054*n**2 - 0.0006714*n**3
        ecart_type = exp(1.3822 - 0.77857*n + 0.062767*n**2 - 0.0020322*n**3)
    else:
        x = log(n)
        w = log(1 - W)
        moyenne = -1.5861 - 0.31082*x - 0.083751*x**2 + 0.0038915*x**3
        ecart_type = exp(-0.4803 - 0.082676*x + 0.0030302*x**2)
    z = (w - moyenne) / ecart_type
    return max(0.0, min(1.0, 0.5 * erfc(z / sqrt(2))))

def shapiro_wilk_p_value(donnees, alpha=0.05):
    """Test par p-value ; alpha peut être tout nombre entre 0 et 1."""
    if not 0 < alpha < 1:
        raise ValueError('alpha doit être strictement compris entre 0 et 1.')
    x = list(donnees)
    W = statistique_W(x)
    p = p_value(W, len(x))
    rejet = p <= alpha
    return {'n': len(x), 'W': W, 'p_value': p, 'alpha': alpha,
            'rejet_H0': rejet, 'decision': 'Rejet de H0' if rejet else 'Non-rejet de H0',
            'methode': 'p-value (Royston, coefficients tabulés)',
            'coefficients': coefficients_shapiro_wilk(len(x))}
