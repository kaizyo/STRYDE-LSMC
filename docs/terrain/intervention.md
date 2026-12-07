---
description: Six lettres pour ne rien oublier, de l'appel au rapport.
icon: truck-medical
---

# Protocole S.A.U.V.E.R.

![PROTOCOLE S.A.U.V.E.R.](../.gitbook/assets/banner-intervention.png)

Chaque intervention suit le même ordre, qu'il s'agisse d'une cheville tordue ou d'une fusillade. Retiens six lettres.

{% stepper %}
{% step %}
### S — Signaler et sécuriser

Chaque membre doit prendre les appels depuis la tablette et annoncer son arrivée par radio avec le code matricules `10-23`. Avant de quitter le véhicule, il doit évaluer les dangers présents sur les lieux : tirs, armes, véhicules en feu ou foule hostile. Au moindre doute sur la sécurité, la zone doit être considérée comme une **zone rouge** et aucune intervention ne doit être engagée.
{% endstep %}

{% step %}
### A — Aborder le patient

À son arrivée, le personnel médical doit se présenter clairement : « LSMC, on est là pour vous aider. ».  si le patient et sur la route il faut le tirer pour le mettre en lieux sur.
{% endstep %}

{% step %}
### U — Urgence : évaluer

À l'arrivée, tu évalues l'état du patient : conscience, respiration et saignements. En présence de plusieurs blessés, tu appliques l'ordre de priorité de prise en charge : **LSPD, Médecin, Gouvernement, Civil, Organisation / Gang**. La prise en charge doit respecter cet ordre de priorité.
{% endstep %}

{% step %}
### V — Vital d'abord

Tu soignes dans l'ordre : respirer, arrêter le saignement, faire repartir le cœur. Chaque geste se joue, au moins trois actions décrites.
{% endstep %}

{% step %}
### E — Évacuer

Une fois le patient pris en charge, tu l'installes correctement sur le brancard et tu annonces ton départ par radio avec le code `10-19`.
{% endstep %}

{% step %}
### R — Rapport

À ton arrivée à l'hôpital, tu conduis le patient vers les examens nécessaires (radiographie, IRM, etc.) selon son état. Après analyse des résultats, tu peux faire appel à un médecin spécialiste si sa prise en charge le nécessite.
{% endstep %}
{% endstepper %}

## La zone rouge

```mermaid
flowchart TD
    A["Appel reçu"] --> B{"Danger sur place ?<br/>tirs, armes, feu, foule hostile"}
    B -- Non --> C["Approche normale : S.A.U.V.E.R."]
    B -- Oui --> D["Tu restes à distance<br/>et annonces « zone rouge »"]
    D --> E["Tu demandes la LSPD"]
    E --> F{"Zone sécurisée<br/>ou scène terminée ?"}
    F -- Non --> D
    F -- Oui --> C
```



## Les articles

| Règle                                              | En clair                                                                                                                                                                                                                                                              |
| -------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| <h5>Régulation d'appel</h5>                        | Les interventions doivent obligatoirement provenir d'un appel, d'une alerte ou d'une demande transmise par radio. Toute intervention sollicitée par SMS privé ou par appel sur un numéro personnel est interdite.                                                     |
| **Zone rouge**                                     | Il est strictement interdit d'entrer dans une zone de combat active. Le personnel médical doit attendre l'autorisation de la LSPD ou la fin confirmée de la scène avant de commencer toute intervention.                                                              |
| **Pas de réanimation au milieu d'un affrontement** | Relever quelqu'un en pleine fusillade, c'est offrir un avantage de jeu à un camp. Un patient réanimé ne retourne pas dans la scène qui l'a mis à terre appelle un papillon.                                                                                           |
| **Neutralité sur scène**                           | Tu ne prends parti pour personne. Tu ne donnes aucune position, tu ne transportes ni arme ni objet pour un patient, tu ne passes aucun message.                                                                                                                       |
| **Deux unités par appel**                          | Toute intervention nécessitant des effectifs supplémentaires doit faire l'objet d'une demande de renfort auprès des haut grader Les autres membres restent disponibles pour assurer les prochains appels et interventions.                                            |
| **Si on te menace**                                | <h4><strong>Comportement en situation dangereuse</strong></h4><p>Chaque membre doit respecter le danger, adopter un comportement réaliste et coopérer face aux menaces. Il est strictement interdit de jouer les héros ou de mettre sa vie en danger inutilement.</p> |
| **Rapport**                                        | Obligatoire pour les cas listés plus haut, avant la fin du service. Il dit ce qui s'est passé, pas ce qui arrange. Un faux rapport : tolérance zéro.                                                                                                                  |
| **Patient sous garde de la LSPD**                  | Les soins passent avant l'interrogatoire : l'agent attend. Les menottes restent, sauf nécessité médicale et accord de l'agent.                                                                                                                                        |
