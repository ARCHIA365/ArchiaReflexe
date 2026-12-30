from tarifs import TAUX

def total(ht):
    return round(ht * (1 + TAUX), 2)
