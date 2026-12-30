# Lab 2 : lire une facture scannée avec LiteParse

À la fin de ce lab, vous saurez extraire le texte d'un PDF scanné sur votre poste, choisir le bon format et contrôler les montants.

**Durée :** 30 minutes. **Niveau :** débutant. **Prérequis :** un terminal, Python 3 et une connexion Internet pour l'installation.

**Scénario.** ARCHIALEARN reçoit une facture scannée d'ARCHIFRIDAYS. Vous devez en récupérer les lignes et les totaux sans envoyer le document à un service en ligne. Utilisez une facture fictive ou un document que vous avez le droit de traiter.

## Étape 1. Installer LiteParse

```
pip install liteparse
lit --version
```

La commande `lit` est aussi disponible avec npm : `npm i -g @llamaindex/liteparse`.

## Étape 2. Savoir si le document est une image

```
lit is-complex facture_scannee.pdf --compact
```

L'outil répond page par page. Pour un scan, il indique `"needs_ocr":true` et la raison `"scanned"`.

Conseil : un PDF numérique contenant peu de texte peut aussi être signalé, avec la raison `sparse-text`. Lisez la raison, pas seulement le verdict.

## Étape 3. Extraire en français, au format texte

```
lit parse facture_scannee.pdf --format text --ocr-language fra -o facture.txt
```

Au premier lancement, LiteParse télécharge le fichier de langue française de Tesseract. Ensuite, la lecture se fait sur votre poste.

Résultat obtenu lors de notre test :

```
Désignation        Quantité    Prix unitaire HT  Total HT
Formation Power BI, 2 jours    1    1 800,00 €    1 800,00 €
Support de cours imprimé       12    25,00 €      300,00 €
Atelier gouvernance des données    1    950,00 €    950,00 €
Total HT     3 050,00 €
TVA 20 %       610,00 €
Total TTC    3 660,00 €
```

## Étape 4. Comparer avec le format Markdown

```
lit parse facture_scannee.pdf --format markdown --ocr-language fra -o facture.md
```

| Point contrôlé | Format texte | Format Markdown |
|---|---|---|
| Montants | Tous justes | Tous justes |
| Colonnes du tableau | Conservées | Perdues |
| Titre avec le numéro de facture | Présent | Absent par défaut |

L'option `--keep-headers-footers` fait réapparaître le titre en Markdown. Elle ne répare pas le tableau.

## Étape 5. Tester l'effet de la langue

Relancez l'étape 3 avec `--ocr-language eng`, puis comparez. Lors de notre test en Markdown, « Power BI » est devenu « Power Bl » et l'échéance a été mélangée.

## Étape 6. Contrôler par le calcul

Enregistrez ce programme sous le nom `controle.py` :

```python
import re, sys

texte = open(sys.argv[1], encoding="utf-8").read()

def euros(s):
    return round(float(re.sub(r"[\s\u00a0\u202f]", "", s).replace(",", ".")), 2)

lignes = [(int(q), euros(p), euros(m)) for q, p, m in re.findall(
    r"\s(\d+)\s{2,}([\d\s]+,\d{2}) €\s+([\d\s]+,\d{2}) €", texte)]

def total(nom):
    return euros(re.search(nom + r"\s+([\d\s]+,\d{2}) €", texte).group(1))

ht, tva, ttc = total("Total HT"), total("TVA 20 %"), total("Total TTC")
ok = (len(lignes) > 0
      and all(abs(q * p - m) < 0.01 for q, p, m in lignes)
      and abs(sum(m for *_, m in lignes) - ht) < 0.01
      and abs(ht * 0.2 - tva) < 0.01
      and abs(ht + tva - ttc) < 0.01)

print(len(lignes), "lignes, HT", ht, "TVA", tva, "TTC", ttc)
print("Contrôle OK" if ok else "À relire par une personne")
sys.exit(not ok)
```

```
python controle.py facture.txt
```

Résultat attendu :

```
3 lignes, HT 3050.0 TVA 610.0 TTC 3660.0
Contrôle OK
```

Modifiez ensuite un montant dans `facture.txt`. Le programme doit répondre « À relire par une personne ».

Ce programme convient à la mise en page de notre facture. Adaptez-le à vos documents.

## Étape 7. Aller plus loin avec OCRia-nano

LiteParse propose un modèle optionnel, conçu pour fonctionner sur processeur :

```
lit models pull ocria-nano
lit parse facture_scannee.pdf --format markdown
```

L'éditeur annonce une meilleure lecture des tableaux. Refaites l'étape 4 et vérifiez-le sur vos propres documents.

## Exercice

Scannez une facture fictive de travers, puis avec une faible résolution. À partir de quel moment le contrôle échoue-t-il ?

**Correction.** Il n'y a pas de seuil universel. Notez la résolution, l'inclinaison et le résultat dans un tableau. Vous obtenez ainsi une consigne de numérisation adaptée à votre matériel.

## Critères de réussite

- Le document est identifié comme un scan avant l'extraction
- Les colonnes sont présentes dans le résultat retenu
- Le contrôle des totaux est positif
- Un montant modifié est bien détecté

## Dépannage

| Symptôme | Cause probable | Action |
|---|---|---|
| `failed to download tessdata` | Réseau filtré | Télécharger `fra.traineddata`, puis utiliser `--tessdata-path` avec son dossier |
| Accents faux | Langue anglaise par défaut | Ajouter `--ocr-language fra` |
| Tableau éclaté | Format Markdown sur un scan | Utiliser `--format text` |
| « 0 lignes » au contrôle | Mise en page différente | Adapter l'expression de `controle.py` |

## Vidéos connexes

- Reel 30, **Confier sa comptabilité à une IA ?** (contrôler les montants et prévoir la sortie)
- Reel 1, **Quelle IA votre PC peut-il faire tourner ?** (mesurer votre machine avant de télécharger un modèle)

**Périmètre du test.** Les étapes 1 à 6 ont été exécutées le 29 décembre 2026 sous Linux, avec LiteParse 2.26.0, sans carte graphique, et avec le fichier de langue française déjà installé. La lecture de la page a pris 0,3 seconde. L'étape 7 n'a pas été exécutée.

**Source :** [dépôt officiel LiteParse](https://github.com/run-llama/liteparse), licence Apache 2.0.
