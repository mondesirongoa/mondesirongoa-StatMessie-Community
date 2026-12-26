"""Couche pédagogique indépendante : les calculs restent dans les modules d'origine.
Les traces sont des instantanés ; rappeler expliquer après chaque modification.
"""
from copy import deepcopy
import core, descriptive as d, probabilites as p, est, graphiques as g, lois, va
import tests_statistiques as tests

# Formules et interprétations générales, sans remplacer les fonctions de calcul.
NOTICES = {}
def _ajouter(module, noms, formules, textes):
    for nom, formule, texte in zip(noms.split(), formules, textes):
        NOTICES[(module.__name__, nom)] = (formule, texte)

_ajouter(core,'effectif somme somme_carres', ['n=|X|',r'\sum x_i',r'\sum x_i^2'], ['Nombre d’observations.','Additionner les observations.','Additionner les carrés des observations.'])
_ajouter(d,'moyenne mediane frequences mode variance ecart_type minimum maximum etendue quartiles ecart_interquartile bornes_aberrantes valeurs_aberrantes resume_quartiles covariance correlation_pearson',
 [r'\bar x=\sum x_i/n',r'Q_2=\mathrm{mediane}',r'f_i=\#\{x_j=x_i\}',r'M=\arg\max f_i',r'V=\sum(x_i-\bar x)^2/n',r's=\sqrt{V}',r'\min x_i',r'\max x_i',r'E=\max x_i-\min x_i',r'Q_1=x_{\lceil n/4\rceil},\ Q_3=x_{\lceil3n/4\rceil}',r'EIQ=Q_3-Q_1',r'[Q_1-1.5 EIQ,Q_3+1.5 EIQ]',r'x_i<Q_1-1.5 EIQ\ \mathrm{ou}\ x_i>Q_3+1.5 EIQ',r'EIQ=Q_3-Q_1',r'\mathrm{Cov}(X,Y)=\sum(x_i-\bar x)(y_i-\bar y)/n',r'r=\mathrm{Cov}(X,Y)/(s_x s_y)'],
 ['La moyenne est le centre arithmétique.','Trier puis prendre la valeur centrale, ou la moyenne des deux valeurs centrales.','Compter les occurrences de chaque valeur.','Retenir toutes les valeurs les plus fréquentes.','Mesure la dispersion autour de la moyenne.','Exprime la dispersion dans l’unité des données.','Plus petite observation.','Plus grande observation.','Écart entre les extrêmes.','Rangs calculés sur la série triée, sans interpolation pour Q1 et Q3.','Dispersion des 50 % centraux.','Les valeurs hors des bornes sont signalées.','Les bornes elles-mêmes ne sont pas signalées.','Résumé des quartiles et des valeurs hors bornes.','Mesure la variation conjointe de deux séries.','Mesure le sens et la force de la liaison linéaire.'])
_ajouter(p,'proba conditionnelle union bayes comb arrangements', [r'P(A)=n_A/n',r'P(A|B)=P(A\cap B)/P(B)',r'P(A\cup B)=P(A)+P(B)-P(A\cap B)',r'P(A|B)=P(B|A)P(A)/P(B)',r'\binom nk=n!/(k!(n-k)!)',r'A_n^k=n!/(n-k)!'], ['Cas favorables sur cas possibles.','Probabilité conditionnelle.','Probabilité de l’union.','Inverser le conditionnement.','Choix sans ordre.','Choix ordonnés.'])
_ajouter(est,'VARR erreur_standard moment maximum_vraisemblance intervalle_confiance',[r's^2=\sum(x_i-\bar x)^2/(n-1)',r'SE=s/\sqrt n',r'm_r=\sum x_i^r/n',r'\hat\theta=\arg\max L(\theta)',r'\bar x\pm z_{(1+c)/2}s/\sqrt n'],['Variance corrigée.','Incertitude estimée sur la moyenne.','Moment empirique non centré.','Paramètres maximisant la vraisemblance selon la loi choisie.','Intervalle normal approché, pour grand échantillon.'])
_ajouter(g,'histogramme boite_moustaches',[r'n_j=\#\{x_i\in C_j\}',r'[Q_1-1.5 EIQ,Q_3+1.5 EIQ]'],['Compter les observations dans chaque classe.','Les moustaches vont aux observations non aberrantes extrêmes.'])
_ajouter(tests,'student_une_moyenne student_apparie student_welch khi_deux_ajustement khi_deux_independance khi_deux_variance fisher_variances kolmogorov_smirnov shapiro_wilk_tableau shapiro_wilk_p_value',
 [r't=(\bar x-\mu_0)/(s/\sqrt n)',r't=\bar d/(s_d/\sqrt n)',r't=(\bar x-\bar y)/\sqrt{s_x^2/n+s_y^2/m}',r'\chi^2=\sum(O_i-E_i)^2/E_i',r'\chi^2=\sum(O_{ij}-E_{ij})^2/E_{ij}',r'\chi^2=(n-1)s^2/\sigma_0^2',r'F=s_x^2/s_y^2',r'D=\max_i\{i/n-F_0(x_i),F_0(x_i)-(i-1)/n\}',r'W=(\sum_i a_i(x_{(n+1-i)}-x_{(i)}))^2/\sum_i(x_i-\bar x)^2',r'W=(\sum_i a_i(x_{(n+1-i)}-x_{(i)}))^2/\sum_i(x_i-\bar x)^2'],
 ['Comparer une moyenne à une valeur de référence.','Tester la moyenne des différences appariées.','Comparer deux moyennes sans supposer les variances égales.','Comparer les effectifs observés et attendus.','Tester l’indépendance de deux variables.','Comparer une variance à une valeur de référence, sous normalité.','Comparer deux variances sous normalité.','Comparer la répartition empirique à une loi continue entièrement spécifiée ; p-value asymptotique.','Comparer W au seuil tabulé.','Évaluer la normalité par p-value approchée ; coefficients arrondis.'])

# Notices des méthodes des lois et des variables aléatoires.
_METHODES = {
 'probabilite': (r'P(X=k)', 'Probabilité ponctuelle.'),
 'densite': (r'f_X(x)', 'Densité au point demandé ; ce n’est pas une probabilité ponctuelle.'),
 'repartition': (r'F_X(x)=P(X\le x)', 'Probabilité cumulée jusqu’à x.'),
 'rep': (r'F_X(x)=\sum_{v\le x}p(v)', 'Somme des probabilités jusqu’à x.'),
 'proba': (r'P(X=x)', 'Probabilité ponctuelle.'),
 'esperance': (r'E(X)=\sum_x x p(x)\ \text{(discret)}', 'Valeur moyenne théorique ; la formule dépend de la loi.'),
 'esp': (r'E(X)=\sum_x x p(x)', 'Espérance de la variable discrète.'),
 'variance': (r'V(X)=E(X^2)-E(X)^2', 'Dispersion théorique autour de l’espérance.'),
 'var': (r'V(X)=E(X^2)-E(X)^2', 'Variance de la variable discrète.'),
 'ecart_type': (r'\sigma=\sqrt{V(X)}', 'Racine carrée de la variance.'),
 'moment': (r'E(X^r)', 'Moment non centré d’ordre r.'),
 'moment_centre': (r'E[(X-E(X))^r]', 'Moment centré d’ordre r.'),
 'fonction_generatrice': (r'E(e^{tX})', 'Fonction génératrice des moments.'),
 'transformation': (r'P(g(X)=y)=\sum_{x:g(x)=y}P(X=x)', 'Regrouper les probabilités des valeurs ayant la même image.'),
 'marginales': (r'P(X=x)=\sum_y P(X=x,Y=y)', 'Sommer sur l’autre variable pour obtenir les lois marginales.'),
 'covariance': (r'\operatorname{Cov}(X,Y)=E(XY)-E(X)E(Y)', 'Mesure de variation conjointe.'),
 'correlation': (r'\rho=\operatorname{Cov}(X,Y)/(\sigma_X\sigma_Y)', 'Liaison linéaire entre deux variables.'),
 'combinaison': (r'Z=aX+bY', 'Construire la loi de la combinaison linéaire.'),
}

def _copie(v):
    if callable(v): return getattr(v, '__name__', 'fonction fournie')
    return deepcopy(v)

def expliquer(fonction, *args, **kwargs):
    """Exécute une fonction publique et fournit une fiche pédagogique.

    Accepte les fonctions des modules et les méthodes liées des objets lois/VA.
    Les étapes génériques exposent les entrées et le résultat ; certaines opérations
    fournissent en plus des calculs intermédiaires détaillés.
    """
    nom = fonction.__name__
    objet = getattr(fonction, '__self__', None)
    if objet is not None and not isinstance(objet, type):
        formule, texte = _METHODES.get(nom, ('', 'Consulter la méthode de la loi.'))
        module = type(objet).__module__
        if nom == 'proba' and module == 'va': formule = r'P(X=x)=p(x)'
        contexte = dict(vars(objet))
        cle = ('lois.'+type(objet).__name__, nom)
        if cle in NOTICES:
            formule, texte = NOTICES[cle]
        elif module == 'va' and nom == 'proba': formule = r'P(X=x)=p(x)'
        elif module == 'va' and nom == 'rep': formule = r'F(x)=\sum_{v\le x}p(v)'
        elif module == 'va' and nom == 'esp': formule = r'E(X)=\sum_x xp(x)'
        elif module == 'va' and nom == 'var': formule = r'V(X)=\sum_x (x-E(X))^2p(x)'
    else:
        module = fonction.__module__
        if module.startswith('tests_statistiques.'):
            module = 'tests_statistiques'
        if (module, nom) not in NOTICES:
            raise ValueError('Fonction sans notice pédagogique : '+module+'.'+nom)
        formule, texte = NOTICES[module, nom]
        contexte = {}
    resultat = fonction(*args, **kwargs)
    if nom in ('variance','ecart_type','covariance') and module == 'descriptive' and kwargs.get('corrigee'):
        formule = formule.replace('/n', '/(n-1)')
    if module == 'est' and nom == 'maximum_vraisemblance':
        loi = args[1] if len(args)>1 else kwargs.get('loi')
        formule = {'bernoulli': r'\hat p=\bar x', 'poisson': r'\hat\lambda=\bar x',
                   'exponentielle': r'\hat\lambda=1/\bar x',
                   'normale': r'\hat\mu=\bar x,\ \hat\sigma^2=\sum(x_i-\bar x)^2/n'}[loi]
    if module == 'tests_statistiques' and nom == 'shapiro_wilk_tableau':
        texte = 'Comparer W au seuil critique tabulé ; cette méthode ne calcule pas de p-value.'
    entrees = {'args': [_copie(a) for a in args], 'kwargs': {k:_copie(v) for k,v in kwargs.items()}}
    etapes = [{'titre':'Identifier les données et paramètres', 'valeurs':entrees},
              {'titre':'Appliquer la formule', 'formule':formule},
              {'titre':'Résultat', 'resultat':deepcopy(resultat)}]
    if module == 'descriptive' and args and nom in ('moyenne','variance','ecart_type','quartiles','ecart_interquartile','bornes_aberrantes','valeurs_aberrantes','resume_quartiles'):
        x=args[0]; n=len(x); m=d.moyenne(x)
        if nom == 'moyenne':
            etapes = [{'titre':'Additionner les observations','valeurs':list(x),'resultat':core.somme(x)},
                      {'titre':'Compter les observations','resultat':n},
                      {'titre':'Diviser la somme par l’effectif','numerateur':core.somme(x),'denominateur':n,'resultat':resultat}]
        elif nom in ('variance','ecart_type'):
            ecarts=[(v-m)**2 for v in x]; denom=n-1 if kwargs.get('corrigee',False) else n
            v=sum(ecarts)/denom
            etapes=[{'titre':'Calculer la moyenne','resultat':m},
                    {'titre':'Calculer les écarts au carré','valeurs':ecarts,'resultat':sum(ecarts)},
                    {'titre':'Diviser par le dénominateur','numerateur':sum(ecarts),'denominateur':denom,'resultat':v}]
            if nom=='ecart_type': etapes.append({'titre':'Prendre la racine carrée','resultat':resultat})
        else:
            q1,q2,q3=d.quartiles(x); bas,haut=d.bornes_aberrantes(x)
            etapes=[{'titre':'Trier les observations','valeurs':sorted(x)},
                    {'titre':'Calculer les quartiles','resultat':(q1,q2,q3)},
                    {'titre':'Calculer l’écart interquartile','resultat':q3-q1},
                    {'titre':'Calculer les bornes','resultat':(bas,haut)},
                    {'titre':'Repérer les valeurs hors bornes','resultat':d.valeurs_aberrantes(x)}]
            etapes.append({'titre':'Résultat demandé','resultat':deepcopy(resultat)})
    if module == 'probabilites':
        etapes.insert(2, {'titre':'Calculer avec les probabilités ou les effectifs fournis', 'resultat':resultat})
    if module == 'est' and nom == 'maximum_vraisemblance':
        etapes.insert(2, {'titre':'Identifier la loi et ses paramètres estimés', 'loi':args[1] if len(args)>1 else kwargs.get('loi'), 'resultat':resultat})
    if module == 'est' and nom == 'intervalle_confiance':
        x=args[0] if args else kwargs['x']
        etapes.insert(2, {'titre':'Calculer la moyenne et l’erreur standard', 'moyenne':d.moyenne(x), 'erreur_standard':est.erreur_standard(x)})
    if module == 'graphiques' and nom == 'histogramme':
        etapes.insert(2, {'titre':'Compter les observations par classe', 'effectifs':deepcopy(resultat)})
    if module == 'graphiques' and nom == 'boite_moustaches':
        etapes.insert(2, {'titre':'Identifier les quartiles et les moustaches', 'resume':deepcopy(resultat)})
    if module == 'tests_statistiques' and isinstance(resultat,dict):
        etapes[2:2] = _etapes_test(nom, args, kwargs, resultat)
        etapes.append({'titre':'Comparer au seuil','p_value':resultat.get('p_value'),
                       'alpha':resultat.get('alpha'), 'decision':resultat.get('decision')})
    return {'operation':nom,'module':module,'formule':formule,'explication':texte,
            'entrees':entrees,'contexte':_copie(contexte),'resultat':resultat,'etapes':etapes}


def expliquer_MOY(donnees):
    """Compatibilité avec le prototype précédent."""
    fiche=expliquer(d.moyenne, donnees)
    return dict(fiche, operation='MOY', donnees=list(donnees), somme=core.somme(donnees), n=core.effectif(donnees))


# Extension 3.0 : notices spécialisées et calculs intermédiaires.
import inspect

_FORMULES_LOIS = {
 'Bernoulli': (r'P(X=1)=p,\ P(X=0)=1-p', r'E(X)=p', r'V(X)=p(1-p)'),
 'Binomiale': (r'P(X=k)=\binom nk p^k(1-p)^{n-k}', r'E(X)=np', r'V(X)=np(1-p)'),
 'Poisson': (r'P(X=k)=e^{-\lambda}\lambda^k/k!', r'E(X)=\lambda', r'V(X)=\lambda'),
 'Geometrique': (r'P(X=k)=(1-p)^{k-1}p', r'E(X)=1/p', r'V(X)=(1-p)/p^2'),
 'Hypergeometrique': (r'P(X=k)=\binom Kk\binom{N-K}{n-k}/\binom Nn', r'E(X)=nK/N', r'V(X)=n(K/N)(1-K/N)(N-n)/(N-1)'),
 'UniformeDiscrete': (r'P(X=k)=1/(b-a+1)', r'E(X)=(a+b)/2', r'V(X)=((b-a+1)^2-1)/12'),
 'Uniforme': (r'f(x)=1/(b-a)\quad(a\le x\le b)', r'E(X)=(a+b)/2', r'V(X)=(b-a)^2/12'),
 'Exponentielle': (r'f(x)=\lambda e^{-\lambda x}\quad(x\ge0)', r'E(X)=1/\lambda', r'V(X)=1/\lambda^2'),
 'Normale': (r'f(x)=e^{-\frac12((x-\mu)/\sigma)^2}/(\sigma\sqrt{2\pi})', r'E(X)=\mu', r'V(X)=\sigma^2'),
 'KhiDeux': (r'f(x)=x^{d/2-1}e^{-x/2}/(2^{d/2}\Gamma(d/2))', r'E(X)=d', r'V(X)=2d'),
 'Student': (r'f(x)=\Gamma((d+1)/2)(1+x^2/d)^{-(d+1)/2}/(\sqrt{d\pi}\Gamma(d/2))', r'E(X)=0\ (d>1)', r'V(X)=d/(d-2)\ (d>2)'),
 'Fisher': (r'f(x)=\frac{(d_1/d_2)^{d_1/2}x^{d_1/2-1}}{B(d_1/2,d_2/2)(1+d_1x/d_2)^{(d_1+d_2)/2}}', r'E(X)=d_2/(d_2-2)\ (d_2>2)', r'V(X)=\frac{2d_2^2(d_1+d_2-2)}{d_1(d_2-2)^2(d_2-4)}\ (d_2>4)'),
}

# Les notices génériques des méthodes de lois sont remplacées par celles de la loi réelle.
for _nom in _FORMULES_LOIS:
    _classe = getattr(lois, _nom)
    _f, _e, _v = _FORMULES_LOIS[_nom]
    for _m in ('probabilite', 'densite', 'repartition', 'esperance', 'variance', 'ecart_type'):
        if not hasattr(_classe, _m): continue
        if _m in ('probabilite','densite'): _form = _f
        elif _m == 'esperance': _form = _e
        elif _m == 'variance': _form = _v
        elif _m == 'ecart_type': _form = r'\sigma=\sqrt{V(X)}'
        else: _form = r'F(x)=P(X\le x)'
        NOTICES[('lois.'+_nom,_m)] = (_form, 'Appliquer la formule de la loi '+_nom+' avec ses paramètres ; respecter son support.')

# Méthodes des variables aléatoires et lois conjointes.
for _nom in ('proba','rep','esp','var','ecart_type','moment','moment_centre','fonction_generatrice','transformation','marginales','covariance','correlation','combinaison'):
    if _nom in _METHODES:
        NOTICES[('va',_nom)] = _METHODES[_nom]

# Compléments : fonctions numériques et raccourcis publics.
_ajouter(est,'MOY',[r'\bar x=\sum x_i/n'],['Moyenne arithmétique.'])
_ajouter(tests,'coefficients_shapiro_wilk valeur_critique',[r'a_i\ (\text{table})',r'W_{crit}(n,\alpha)'],['Lire les coefficients du tableau pour n.','Lire le seuil critique dans la table.'])
from tests_statistiques.shapiro_wilk import statistique_W, p_value
NOTICES[('tests_statistiques','statistique_W')] = (r'W=(\sum_i a_i(x_{(n+1-i)}-x_{(i)}))^2/\sum_i(x_i-\bar x)^2','Calculer W sur les données triées, avec les coefficients tabulés.')
NOTICES[('tests_statistiques','p_value')] = (r'p=P(W\le W_{obs}\mid H_0)','Approximation de Royston ; coefficients et domaine limités.')

# Étapes propres aux tests : les résultats et degrés de liberté viennent du moteur.
def _etapes_test(nom, args, kwargs, resultat):
    import tests_statistiques.commun as c
    from descriptive import moyenne, variance
    x = args[0] if args else kwargs.get('x', kwargs.get('donnees'))
    et = []
    if nom.startswith('student') and x is not None:
        if nom == 'student_apparie':
            y = args[1] if len(args)>1 else kwargs['y']
            x = [a-b for a,b in zip(x,y)]
            et.append({'titre':'Former les différences appariées','valeurs':x})
        if nom != 'student_welch':
            et.append({'titre':'Calculer moyenne et variance corrigée','moyenne':moyenne(x),'variance':variance(x,corrigee=True),'n':len(x)})
        else:
            y = args[1] if len(args)>1 else kwargs['y']
            et.append({'titre':'Résumer les deux séries','moyennes':(moyenne(x),moyenne(y)), 'variances':(variance(x,corrigee=True),variance(y,corrigee=True)), 'effectifs':(len(x),len(y))})
    if nom in ('fisher_variances','khi_deux_variance') and x is not None:
        et.append({'titre':'Calculer la variance corrigée','variance':variance(x,corrigee=True),'n':len(x)})
        if nom=='fisher_variances':
            y=args[1] if len(args)>1 else kwargs['y']
            et.append({'titre':'Variance de la seconde série','variance':variance(y,corrigee=True),'n':len(y)})
    if nom=='khi_deux_ajustement':
        o=args[0] if args else kwargs['observe']; e=args[1] if len(args)>1 else kwargs['attendu']
        et.append({'titre':'Contributions au khi-deux','valeurs':[(a-b)**2/b for a,b in zip(o,e)]})
    if nom=='khi_deux_independance':
        et.append({'titre':'Calculer les effectifs attendus','resultat':resultat.get('attendus')})
    if nom=='kolmogorov_smirnov':
        et.append({'titre':'Comparer les répartitions empirique et théorique','statistique':resultat.get('statistique')})
    if nom.startswith('shapiro_wilk'):
        et.append({'titre':'Calculer W avec les coefficients tabulés','W':resultat.get('W'),'coefficients':resultat.get('coefficients')})
        if nom=='shapiro_wilk_tableau':
            et.append({'titre':'Comparer W au seuil critique','seuil':resultat.get('valeur_critique')})
    return et

# Les fonctions numériques de répartition sont aussi accessibles en mode expliqué.
import distributions as _dist
_ajouter(_dist, 'beta_reg gamma_survie student_bilaterale fisher_survie normal_repartition',
         [r'I_x(a,b)',r'Q(a,x)=\\Gamma(a,x)/\\Gamma(a)',r'P(|T_{\\nu}|\\ge |t|)',r'P(F_{d_1,d_2}\\ge f)',r'\\Phi(x)=P(Z\\le x)'],
         ['Bêta incomplète régularisée, calcul numérique.', 'Fonction de survie gamma régularisée.', 'Probabilité bilatérale de Student.', 'Probabilité de dépassement de Fisher.', 'Répartition de la loi normale centrée réduite.'])

# Formules dépendant des paramètres de l'estimation et du test.
