---
description: Une échelle claire. Aucune surprise, aucun passe-droit.
icon: gavel
---

# Sanctions

![SANCTIONS](../.gitbook/assets/banner-sanctions.png)

Les sanctions du LSMC sont **internes au service** et se jouent en RP : convocation, entretien, courrier. Elles ne remplacent pas les sanctions du staff Stryde, qui restent indépendantes. Un comportement de joueur (insulte HRP, triche, abus de bug) relève d'un ticket au staff, pas de la hiérarchie du LSMC.

## L'échelle

| Niveau | Sanction           | Concrètement                                                        | Qui décide      | Reste au dossier |
| :----: | ------------------ | ------------------------------------------------------------------- | --------------- | :--------------: |
| **N1** | Rappel à l'ordre   | Entretien oral, noté au dossier.                                    | Chef de service |     14 jours     |
| **N2** | Avertissement      | Courrier écrit et signé.                                            | Chef de service |     30 jours     |
| **N3** | Mise à pied        | 1 à 7 jours sans service ni salaire. Ancienneté gelée.              | Direction       |     60 jours     |
| **N4** | Rétrogradation     | Perte d'un grade ou plus.                                           | Direction       |     90 jours     |
| **N5** | Licenciement       | Départ immédiat, restitution de la tenue et du matériel.            | Direction       |  —               |

Après un licenciement N5, une nouvelle candidature est possible au bout de 30 jours. Après une faute de tolérance zéro, jamais.

## Le cumul

{% columns %}
{% column width="50%" %}
* **3 N1 actifs** deviennent un N2.
* **2 N2 actifs** deviennent un N3.
* **Une faute pendant un N3 ou un N4 actif** : la direction prononce un N4 ou un N5.
{% endcolumn %}

{% column width="50%" %}
* **Récidive** de la même faute pendant qu'elle est encore au dossier : un niveau de plus.
* **Aveu spontané**, avant que la faute soit découverte : la direction peut descendre d'un niveau. Jamais pour la tolérance zéro.
{% endcolumn %}
{% endcolumns %}

## Le barème

C'est la sanction **de base**. La direction l'applique, puis ajuste selon le cumul, la récidive ou l'aveu.

| Faute                                              |   Art.   | Base |
| -------------------------------------------------- | :------: | :--: |
| Prise de service non annoncée                      |   `S1`   |  N1  |
| Tenue incomplète ou non réglementaire              |   `S2`   |  N1  |
| Plus de 10 min AFK en service                      |   `S4`   |  N1  |
| Gyrophare ou sirène hors code 3, véhicule abandonné |  `S5`   |  N1  |
| Bavardage ou hors jeu sur la radio, parler pendant un `10-99` | `R1` `R2` `R3` |  N1  |
| Statut non annoncé                                 |   `R4`   |  N1  |
| Plus de deux unités sur un appel sans renfort demandé |  `I5`  |  N1  |
| Rapport manquant                                   |   `I7`   |  N1  |
| Civil laissé entrer en zone réservée               |   `S8`   |  N1  |
| Déconnexion en service (abandon de poste)          |  `S10`   |  N1  |
| Absence de plus de 3 jours non déclarée            |   `S3`   |  N2  |
| Hélicoptère sans qualification                     |   `S6`   |  N2  |
| Refus d'un ordre légitime                          |   `H2`   |  N2  |
| Acte au-dessus de son grade                        |   `H3`   |  N2  |
| Entrée en zone rouge                               |   `I2`   |  N2  |
| Réanimation express, soin bâclé ou disproportionné | `M3` `M4` |  N2  |
| Facturation hors grille                            |   `M6`   |  N2  |
| Fréquence communiquée à un tiers                   |   `R5`   |  N2  |
| Insulte ou provocation en tenue                    |   `D7`   |  N2  |
| Se servir de son grade hors du LSMC                |   `H5`   |  N2  |
| Service fantôme                                    |   `S4`   |  N3  |
| Réanimation en plein affrontement                  |   `I3`   |  N3  |
| Refus de soigner, tri par préférence               |   `M1`   |  N3  |
| Prise de parti, faveur à un camp                   | `I4` `D3` |  N3  |
| Document de complaisance                           |   `M8`   |  N3  |
| Couvrir la faute grave d'un collègue               |   `D8`   |  N3  |

{% hint style="danger" icon="skull-crossbones" %}
**Tolérance zéro : N5 immédiat et définitif.** Vente, don ou vol de matériel (`S7`) · violation du secret médical (`D1`) · appartenance à une organisation illégale (`D4`) · soin clandestin (`D5`) · corruption acceptée (`D6`) · fouille ou vol d'un patient (`D9`) · faux rapport (`I7`).
{% endhint %}

## La procédure

```mermaid
flowchart LR
    A["Constat<br/>rapport disciplinaire"] --> B["Convocation RP<br/>sous 48 h"]
    B --> C["Entretien<br/>le membre s'explique"]
    C --> D["Décision écrite<br/>article + niveau"]
    D --> E["Contestation<br/>48 h, une seule fois"]
```

Tes droits, à chaque étape :

* connaître l'article qu'on te reproche ;
* être entendu avant toute sanction N2 ou plus ;
* contester une fois, par écrit, auprès de la direction, dans les 48 h. La décision prise après contestation est définitive.

Le rapport disciplinaire se rédige avec le [modèle prévu](../ressources/modeles.md).
