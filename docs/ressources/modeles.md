---
description: Copie, remplis, envoie.
icon: file-medical
---

# Modèles de documents

![MODÈLES DE DOCUMENTS](../.gitbook/assets/banner-modeles.png)

Clique sur l'icône de copie en haut à droite d'un modèle, colle-le là où la direction l'a prévu, et remplis chaque ligne. Une ligne qui ne te concerne pas reçoit « — », elle ne disparaît pas.

{% tabs %}
{% tab title="Rapport d'intervention" %}
```
RAPPORT D'INTERVENTION — LSMC

Date et heure     :
Indicatif(s)      :
Lieu              :
Origine de l'appel: régulation / alerte / LSPD
Gravité           : vert / jaune / orange / rouge
Patient(s)        : (nom si connu, sinon « inconnu »)
Constat           : (ce que tu as vu en arrivant)
Soins réalisés    :
Évacuation        : sur place / hôpital / refus de soins
LSPD présente     : oui / non — agent(s) :
Remarques         : (menace, corruption, refus, zone rouge…)
Signature         :
```

Obligatoire pour : orange, rouge, décès, agression d'un membre du LSMC, intervention avec la LSPD (`I7`).
{% endtab %}

{% tab title="Fiche patient" %}
```
FICHE PATIENT — LSMC

Nom, prénom          :
Date de naissance    :
Groupe sanguin       :
Allergies, traitements :
Motif de la venue    :
Diagnostic           :
Soins et actes       :
Séquelles à jouer    : (Pain RP, New life rule)
Suivi prescrit       :
Soignant et matricule:
```

Couverte par le secret médical (`D1`). Elle ne sort pas du LSMC.
{% endtab %}

{% tab title="Certificat médical" %}
```
CERTIFICAT MÉDICAL

Je soussigné(e), Dr ........................., médecin au
Los Santos Medical Center, certifie avoir examiné ce jour
M. / Mme .........................

Constat              : .........................
Incapacité           : ......... jours
Remis en main propre à l'intéressé(e), à sa demande.

Fait à Los Santos, le ...................
Signature et matricule :
```

Médecin minimum (`H3`). Jamais sans examen (`M8`).
{% endtab %}

{% tab title="Rapport disciplinaire" %}
```
RAPPORT DISCIPLINAIRE — LSMC

Membre concerné      : (nom, grade, matricule)
Date des faits       :
Article(s)           : (ex. S4, R1)
Faits                :
Témoins, preuves     :
Explications du membre :
Sanction             : N1 / N2 / N3 / N4 / N5
Reste au dossier     : jusqu'au ...................
Décidée par          :
```

Rédigé par un chef de service ou la direction ([procédure](../discipline/sanctions.md)).
{% endtab %}

{% tab title="Absence" %}
```
ABSENCE — [Nom] · [Grade] · [Matricule]

Du    :
Au    :
Motif : (facultatif)
```

À déclarer à l'avance dès que l'absence dépasse 3 jours (`S3`).
{% endtab %}

{% tab title="Candidature" %}
```
CANDIDATURE — LSMC

Nom, prénom       :
Âge               :
Téléphone         :
Expérience        :
Pourquoi le LSMC  :
Disponibilités    : (heures par semaine)
Extrait de casier : joint / à fournir
```

À déposer à l'accueil ou à envoyer par mail en jeu (`F1`).
{% endtab %}
{% endtabs %}
