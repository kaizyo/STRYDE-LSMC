---
description: Un soin se joue. Il ne se clique pas.
icon: kit-medical
---

# Soins et RP médical

![SOINS ET RP MÉDICAL](../.gitbook/assets/banner-soins.png)

## La grille de gravité

C'est la même grille pour le triage, pour la radio et pour le rapport. Le temps indiqué est la durée **minimale** de la scène de soin.

| Gravité       | Exemples                                               | Où                       | Scène min. | Ce que le patient joue ensuite                                     |
| ------------- | ------------------------------------------------------ | ------------------------ | :--------: | ------------------------------------------------------------------ |
| 🟢 **Vert**   | Coupure, contusion, entorse                            | Sur place                |    2 min   | Une gêne, un bandage visible.                                      |
| 🟡 **Jaune**  | Fracture, brûlure, plaie profonde                      | Sur place ou hôpital     |    5 min   | Attelle ou plâtre. Ni course, ni combat.                           |
| 🟠 **Orange** | Blessure par balle, accident violent, chute de hauteur | Hôpital obligatoire      |   10 min   | Douleur et mobilité réduite pour le reste de la session.           |
| 🔴 **Rouge**  | Inconscience, arrêt cardiaque, hémorragie massive      | Réanimation puis hôpital |   15 min   | Aucun souvenir de la scène (New life rule), hospitalisation jouée. |

## Jouer un soin

Un `/me` dit ce que tu fais, avec quoi et où. « `/me soigne` » ne dit rien. Voici trois scènes types, à adapter.

{% tabs %}
{% tab title="Plaie par balle" %}
```
/me enfile des gants et découpe le vêtement autour de la plaie
/me comprime la plaie avec une compresse et cherche un orifice de sortie
/me pose un garrot au-dessus de la blessure et note l'heure au marqueur
/me pose une voie veineuse et installe le patient sur le brancard
```

À l'hôpital, l'extraction de la balle revient à un chirurgien (`H3`).
{% endtab %}

{% tab title="Fracture" %}
```
/me demande au patient de ne pas bouger et palpe doucement la jambe
/me repère une déformation du tibia et vérifie la sensibilité du pied
/me place une attelle à dépression et immobilise la jambe
/me administre un antidouleur et aide le patient à s'allonger sur le brancard
```

Radio de contrôle à l'hôpital avant le plâtre.
{% endtab %}

{% tab title="Arrêt cardiaque" %}
```
/me vérifie la respiration et le pouls carotidien : rien
/me commence un massage cardiaque, trente compressions, deux insufflations
/me colle les électrodes du défibrillateur et fait reculer tout le monde
/me délivre un choc, reprend le massage et contrôle le pouls
```

Si le cœur repart : oxygène, transport en code 3, et le patient ne garde aucun souvenir de la scène.
{% endtab %}
{% endtabs %}

## Les articles

| Art. | Règle                                  | En clair                                                                                                                                                                                                                                                                          |
| :--: | -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `M1` | **Tu soignes tout le monde**           | Civil, agent, criminel, ennemi : même soin. Seule la l'ordre de priorité fixe l'ordre de passage.                                                                                                                                                                                 |
| `M2` | **Consentement**                       | Un patient conscient peut refuser. Tu expliques les risques, tu notes le refus, tu repars. Inconscient, il est réputé accepter.                                                                                                                                                   |
| `M3` | **Chaque soin se joue**                | Chaque réanimation doit respecter la durée minimale prévue par la grille médicale et être entièrement jouée avec les actions nécessaires. Lancer directement l'animation sans effectuer les soins en amont est considéré comme une réanimation express et constitue une **faute** |
| `M4` | **Le soin correspond à la blessure**   | Pas de guérison miracle. Une balle dans la jambe ne se règle pas avec un pansement, et le patient ne repart pas en courant.                                                                                                                                                       |
| `M5` | **Tu ne décides jamais d'une mort RP** | Le constat de décès n'est fait que si la mort RP est validée, par le joueur concerné ou par le staff. Tant que ce n'est pas le cas, tu soignes.                                                                                                                                   |
| `M6` | **Facturation**                        | Chaque soin se facture par le terminal officiel, au tarif de la grille. Pas de remise pour un ami, pas de supplément pour toi, pas d'argent liquide.                                                                                                                              |
| `M7` | **Pas de sortie de complaisance**      | Tu ne laisses pas partir un patient orange ou rouge avant la fin de ses soins pour lui rendre service. S'il part contre ton avis, tu le notes.                                                                                                                                    |
| `M8` | **Aucun document de complaisance**     | Certificat, arrêt, ordonnance : seulement s'ils sont médicalement justifiés et que tu as examiné le patient.                                                                                                                                                                      |

<figure><img src="../.gitbook/assets/tarif ems.webp" alt=""><figcaption></figcaption></figure>

