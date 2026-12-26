from pedagogie import expliquer
from descriptive import moyenne, variance, quartiles
from tests_statistiques import student_une_moyenne

def afficher(fiche):
    print('\n', fiche['operation'], '—', fiche['explication'])
    print('Formule :', fiche['formule'])
    for i, etape in enumerate(fiche['etapes'], 1):
        print(i, etape)
    print('Résultat :', fiche['resultat'])

for x in ([10, 12, 14, 16, 18], [20, 12, 14, 16, 18]):
    afficher(expliquer(moyenne, x))
    afficher(expliquer(variance, x, corrigee=True))
    afficher(expliquer(quartiles, x))
    afficher(expliquer(student_une_moyenne, x, moyenne_H0=12))
