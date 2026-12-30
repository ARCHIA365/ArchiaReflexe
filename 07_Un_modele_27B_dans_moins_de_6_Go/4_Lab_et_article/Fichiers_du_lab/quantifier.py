import numpy as np
rng = np.random.default_rng(365)
poids = rng.normal(0, 0.02, (1024, 1024)).astype(np.float32)

def ternaire(w, groupe=128):
    g = w.reshape(-1, groupe)
    seuil = 0.6 * np.abs(g).mean(axis=1, keepdims=True)
    signe = np.where(np.abs(g) > seuil, np.sign(g), 0)
    echelle = (g * signe).sum(1, keepdims=True) / np.maximum(np.abs(signe).sum(1, keepdims=True), 1)
    return (signe * echelle).reshape(w.shape)

def quatre_bits(w, groupe=128):
    g = w.reshape(-1, groupe)
    pas = np.abs(g).max(1, keepdims=True) / 7
    return (np.round(g / pas).clip(-7, 7) * pas).reshape(w.shape)

entree = rng.normal(size=1024).astype(np.float32)
juste = poids @ entree
for nom, q, bits in (("16 bits", poids.astype(np.float16).astype(np.float32), 16),
                     ("4 bits", quatre_bits(poids), 4 + 16 / 128),
                     ("Ternaire", ternaire(poids), np.log2(3) + 16 / 128)):
    ecart = np.linalg.norm(q @ entree - juste) / np.linalg.norm(juste)
    print(f"{nom:9} {27e9 * bits / 8 / 1e9:5.1f} Go pour 27 milliards de poids, écart {ecart:.1%}")
