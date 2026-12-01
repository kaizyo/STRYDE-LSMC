---
description: Qui fait quoi. Qui décide quoi.
icon: sitemap
---

# Hiérarchie et grades

![HIÉRARCHIE ET GRADES](../.gitbook/assets/banner-hierarchie.png)

## L'organigramme

```mermaid
flowchart TB
    subgraph DIRECTION["Direction"]
        DIR["Directeur·rice"] --- ADJ["Directeur·rice adjoint·e"]
    end
    subgraph ENCADREMENT["Encadrement"]
        CDS["Chefs de service"]
    end
    subgraph CORPS["Corps médical"]
        CHI["Chirurgien·ne"] --- MED["Médecin"] --- INF["Infirmier·ère"] --- AMB["Ambulancier·ère"]
    end
    subgraph FORMATION["Formation"]
        STA["Stagiaire"]
    end
    DIRECTION --> ENCADREMENT --> CORPS --> FORMATION
```

## Les huit grades

| Rang | Grade                         | Indicatif | Son rôle, en une ligne                                                              |
| :--: | ----------------------------- | :-------: | ----------------------------------------------------------------------------------- |
|   8  | **Directeur·rice**            |   `DIR`   | Dirige le LSMC. Recrute, licencie, fixe les tarifs, représente le service.          |
|   7  | **Directeur·rice adjoint·e**  |   `ADJ`   | Remplace la direction. Tient le planning et les dossiers disciplinaires.            |
|   6  | **Chef de service**           |   `CDS`   | Encadre les équipes en service, forme, évalue, prononce les sanctions N1 et N2.     |
|   5  | **Chirurgien·ne**             |   `CHI`   | Bloc opératoire, blessures critiques, cas que personne d'autre ne peut traiter.     |
|   4  | **Médecin**                   |   `MED`   | Diagnostic, réanimation avancée, certificats et ordonnances.                        |
|   3  | **Infirmier·ère**             |   `INF`   | Soins avancés, pharmacie, suivi des patients hospitalisés.                          |
|   2  | **Ambulancier·ère**           |   `AMB`   | Premier sur les lieux. Premiers secours, réanimation de base, transport.            |
|   1  | **Stagiaire**                 |   `STA`   | Apprend en binôme. Ne fait rien seul.                                               |

{% hint style="info" %}
**Places limitées :** une direction, un adjoint, trois chefs de service au maximum. Les autres grades n'ont pas de plafond.
{% endhint %}

## Qui peut faire quoi

✅ autorisé · 👁️ uniquement sous supervision · 🎓 avec la qualification correspondante · — interdit

| Acte                                            | STA | AMB | INF | MED | CHI | CDS | DIR/ADJ |
| ----------------------------------------------- | :-: | :-: | :-: | :-: | :-: | :-: | :-----: |
| Premiers secours (bandage, PLS, attelle)        |  👁️ |  ✅ |  ✅ |  ✅ |  ✅ |  ✅ |    ✅    |
| Conduite en code 3                              |  —  |  ✅ |  ✅ |  ✅ |  ✅ |  ✅ |    ✅    |
| Réanimation de base (massage, défibrillateur)   |  👁️ |  ✅ |  ✅ |  ✅ |  ✅ |  ✅ |    ✅    |
| Soins avancés (sutures, injections, perfusion)  |  —  |  —  |  ✅ |  ✅ |  ✅ |  ✅ |    ✅    |
| Délivrer un traitement de la pharmacie          |  —  |  —  |  ✅ |  ✅ |  ✅ |  ✅ |    ✅    |
| Diagnostic, réanimation avancée                 |  —  |  —  |  —  |  ✅ |  ✅ |  ✅ |    ✅    |
| Certificats, ordonnances, constat de décès      |  —  |  —  |  —  |  ✅ |  ✅ |  ✅ |    ✅    |
| Chirurgie, extraction de balle                  |  —  |  —  |  —  |  —  |  ✅ |  🎓 |    🎓    |
| Piloter l'hélicoptère                           |  —  |  🎓 |  🎓 |  🎓 |  🎓 |  🎓 |    🎓    |
| Valider un module de formation                  |  —  |  —  |  —  |  🎓 |  🎓 |  ✅ |    ✅    |
| Sanctions N1 et N2                              |  —  |  —  |  —  |  —  |  —  |  ✅ |    ✅    |
| Sanctions N3 à N5, recrutement, tarifs          |  —  |  —  |  —  |  —  |  —  |  —  |    ✅    |

## Les articles

| Art. | Règle                         | En clair                                                                                                                                  |
| :--: | ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `H1` | **Chaîne de commandement**    | Tu t'adresses à ton supérieur direct. Tu ne sautes un échelon que pour signaler une faute de ce supérieur.                                 |
| `H2` | **Ordres**                    | Un ordre de service s'exécute d'abord et se discute ensuite. Seule exception : un ordre dangereux ou contraire au règlement.              |
| `H3` | **Actes autorisés**           | Tu ne fais que les actes de ton grade, selon le tableau ci-dessus. Un acte au-dessus de ton grade est une faute, même s'il réussit.       |
| `H4` | **Chef de scène**             | Sur une intervention, le plus gradé dirige. À grade égal, c'est le premier arrivé. Il répartit les rôles et décide de l'évacuation.       |
| `H5` | **Un grade ne sort pas du LSMC** | Ton grade ne te donne aucune autorité sur les civils, la police ou les autres services. Et aucun poids HRP : ni sur Discord, ni face au staff. |
| `H6` | **Décisions de la direction** | Recrutements, licenciements, tarifs et partenariats relèvent de la direction. Ses décisions sont écrites et motivées.                    |
