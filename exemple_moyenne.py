from pedagogie import expliquer_MOY


def afficher(donnees):
    detail = expliquer_MOY(donnees)
    print('Données :', detail['donnees'])
    print('Formule :', detail['formule'])
    print('Somme :', detail['somme'])
    print('Effectif :', detail['n'])
    print('Calcul :', detail['somme'], '/', detail['n'], '=', detail['resultat'])


if __name__ == '__main__':
    donnees = [10, 12, 14, 16, 18]
    afficher(donnees)
    print('\nAprès modification :')
    donnees[0] = 20
    afficher(donnees)
