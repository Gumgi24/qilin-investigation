# Guide Organisateur — QILIN Investigation (Partie 1)

> **ATTENTION — CONTIENT LA SOLUTION COMPLÈTE.**
> Ne pas partager avec les joueurs.

---

## Résumé du scénario

Les joueurs incarnent une cellule cyber de la Fédération Européenne enquêtant sur NovaCorp,
une corporation sino-orbitale fictive. Ils arrivent sur un portail documentaire corporate et
doivent remonter jusqu'à un sous-domaine caché pointant vers le système suivant :

**Réponse finale attendue :** `lak3r4-qilin.novacorporation.cc`

---

## Durée prévue

- Durée cible : **25 minutes**
- Durée minimale (joueurs expérimentés CTF) : ~10 min
- Durée maximale (débutants) : ~40 min

---

## Chaîne de déduction complète

### Étape 1 — Portail principal (`/`)

Les joueurs atterrissent sur le portail. Ils découvrent NovaCorp, QILIN-7, les annexes.
La phrase _"Aucune donnée classifiée n'est accessible depuis cette interface"_ doit éveiller
la méfiance : elle implique que des données classifiées existent ailleurs.

---

### Étape 2 — Page d'audit (`/audit`)

Deux indices clés :

1. **Lien vers `/robots.txt`** avec le texte "politique d'indexation".
2. **Phrase directrice** : _"Toute mention `PORTAIL=EXTERNE` dans un flux de télémétrie indique une exposition DNS active."_

Ces deux indices orientent vers `robots.txt` et préparent l'interprétation du payload.

---

### Étape 3 — `/robots.txt`

```
User-agent: *
Disallow: /telemetrie/
Disallow: /noyau/
Disallow: /admin/

# NovaCorp Compliance:
# Les journaux de dérive QILIN-7 ne doivent pas être indexés.
# Dernier flux concerné : /telemetrie/qilin-7.log
```

Les joueurs voient la ligne commentée qui révèle directement l'URL `/telemetrie/qilin-7.log`.

---

### Étape 4 — `/telemetrie/qilin-7.log`

```
[QILIN-7 TELEMETRY STREAM]
source=orbital-node
classification=restreint
encoding=rotation
drift=+7
integrity=degraded

payload:
YLSHPZ=SHR3Y4-XPSPU;WVYAHPS=LEALYUL;KVTHPUL=UVCHJVYWVYHAPVU.JJ
```

Le flux indique clairement :
- `encoding=rotation` → un chiffrement par décalage alphabétique
- `drift=+7` → le décalage est +7 (César +7)

---

### Étape 5 — Déchiffrement du payload (ROT-7)

Pour décoder, appliquer **ROT-7** (décalage de -7 sur chaque lettre, les chiffres et la ponctuation restent intacts).

| Lettre encodée | Décalage | Lettre décodée |
|---|---|---|
| Y | -7 | R |
| L | -7 | E |
| S | -7 | L |
| H | -7 | A |
| P | -7 | I |
| Z | -7 | S |

**Payload décodé :**
```
RELAIS=LAK3R4-QILIN;PORTAIL=EXTERNE;DOMAINE=NOVACORPORATION.CC
```

#### Vérification de l'encodage ROT+7

Pour régénérer le payload à partir du texte clair :

```python
def rot_n(text, n):
    result = []
    for c in text:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result.append(chr((ord(c) - base + n) % 26 + base))
        else:
            result.append(c)
    return ''.join(result)

plaintext = "RELAIS=LAK3R4-QILIN;PORTAIL=EXTERNE;DOMAINE=NOVACORPORATION.CC"
print(rot_n(plaintext, 7))
# → YLSHPZ=SHR3Y4-XPSPU;WVYAHPS=LEALYUL;KVTHPUL=UVCHJVYWVYHAPVU.JJ
```

---

### Étape 6 — Application de la convention de relais (`/annexes/relais`)

Le payload décodé donne :
- `RELAIS=LAK3R4-QILIN` → identifiant du relais
- `PORTAIL=EXTERNE` → relais accessible depuis l'extérieur
- `DOMAINE=NOVACORPORATION.CC` → domaine racine

La page `/annexes/relais` explique que :
- L'identifiant est mis en minuscules : `lak3r4-qilin`
- Les séparateurs internes deviennent des tirets (déjà le cas ici)
- Le résultat est publié sous `novacorporation.cc`

**Résultat final :** `lak3r4-qilin.novacorporation.cc`

---

### Étape 7 — Validation sur `/liaison`

Les joueurs soumettent l'une des réponses valides :
- `lak3r4-qilin`
- `LAK3R4-QILIN`
- `lak3r4-qilin.novacorporation.cc`

Le formulaire confirme la liaison et affiche le sous-domaine complet.

---

## Indices cachés supplémentaires (récompenses)

| Endroit | Indice | Pour qui |
|---|---|---|
| Headers HTTP (toutes les pages) | `X-Qilin-Drift: 7` | Joueurs qui inspectent l'onglet Network |
| Commentaire HTML dans `/annexes/architecture` | `<!-- note interne: les dérives QILIN-7 suivent rarement une logique aléatoire -->` | Joueurs qui lisent le source |
| Commentaire JS dans `main.js` | `// rotation stable: génération QILIN-7` | Joueurs qui lisent les scripts |

---

## Niveaux de difficulté estimés

| Segment | Difficulté | Commentaire |
|---|---|---|
| Trouver `robots.txt` | Facile-Moyen | Lien visible sur `/audit` |
| Trouver `/telemetrie/qilin-7.log` | Facile | Mentionné dans `robots.txt` |
| Identifier ROT-7 | Moyen | `encoding=rotation` + `drift=+7` |
| Décoder le payload | Moyen | Connaissance ou outil ROT/César |
| Appliquer la convention | Facile | Page `/annexes/relais` très explicite |

---

## Conseils d'animation

### Si les joueurs bloquent à **10 minutes** (n'ont pas trouvé le log)
> Suggérez : _"Avez-vous vérifié ce que le site autorise à indexer ?"_
> Ou directement : _"Les robots des moteurs de recherche ont des règles..."_

### Si les joueurs bloquent à **18 minutes** (ont le log mais pas décodé)
> Suggérez : _"Regardez les métadonnées du flux. `encoding` et `drift` sont deux mots importants."_
> Ou : _"La génération du programme QILIN est un nombre. Ce nombre a peut-être un rôle dans la rotation."_

### Si les joueurs ont le texte décodé mais pas l'URL finale
> Dites-leur : _"Vous avez `RELAIS` et `DOMAINE`. La page des annexes réseau explique comment construire un sous-domaine à partir d'un identifiant de relais."_

---

## Modification du sous-domaine final

Pour changer la cible vers un autre sous-domaine :

1. Modifier l'identifiant souhaité, ex : `mon-relais-test`
2. Recalculer le payload avec le script Python ci-dessus
3. Mettre à jour `/telemetrie/qilin-7.log` dans `app.py`
4. Mettre à jour `VALID_RESPONSES` dans `app.py`
5. Mettre à jour le texte de confirmation dans `templates/liaison.html`

---

## Architecture technique (pour l'organisateur)

- **Pas de base de données** — tout est statique dans `app.py`
- **Pas d'authentification** — accès libre à toutes les routes
- **Pas d'API externe** — fonctionne sans connexion Internet
- La validation sur `/liaison` est côté serveur (POST), non bypassable par JS
- Les réponses valides sont comparées en minuscules après `.strip().lower()`
