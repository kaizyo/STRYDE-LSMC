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

Tu prends l'appel à la radio (`10-4` + ton indicatif) et tu annonces ton arrivée (`10-23`). Avant de descendre du véhicule, tu regardes : tirs, armes, véhicule en feu, foule hostile ? Au moindre doute, c'est une **zone rouge** (voir plus bas).
{% endstep %}

{% step %}
### A — Aborder le patient

Tu te présentes : « LSMC, on est là pour vous aider. » Un patient conscient peut refuser les soins (`M2`). Un patient inconscient est réputé les accepter.
{% endstep %}

{% step %}
### U — Urgence : évaluer

Conscience, respiration, saignement. Tu classes le patient sur la [grille de gravité](soins.md) : vert, jaune, orange ou rouge. Plusieurs blessés ? Tu tries : le rouge d'abord, le vert attend.
{% endstep %}

{% step %}
### V — Vital d'abord

Tu soignes dans l'ordre : respirer, arrêter le saignement, faire repartir le cœur. Chaque geste se joue, au moins trois actions décrites (`M3`).
{% endstep %}

{% step %}
### E — Évacuer

Vert et jaune : soins sur place possibles. Orange et rouge : **hôpital obligatoire**, en ambulance, jamais dans un véhicule personnel. Tu annonces `10-19`.
{% endstep %}

{% step %}
### R — Rapport

Orange, rouge, décès, agression d'un membre du LSMC ou intervention avec la LSPD : rapport avant ta fin de service ([modèle](../ressources/modeles.md)).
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

{% hint style="warning" icon="triangle-exclamation" %}
**Un patient qui meurt pendant que tu attends la LSPD, ce n'est pas ta faute. Un soignant qui fonce sous les balles, si.** Un membre du LSMC à terre, c'est une ambulance de moins pour tout le monde.
{% endhint %}

## Les articles

| Art. | Règle                              | En clair                                                                                                                                                       |
| :--: | ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `I1` | **Tout passe par la régulation**   | On intervient sur un appel, une alerte ou une demande radio. Jamais sur un SMS privé ou un coup de fil à ton numéro personnel.                                  |
| `I2` | **Zone rouge**                     | Tu n'entres pas dans une zone de combat active. Tu attends le feu vert de la LSPD ou la fin évidente de la scène.                                              |
| `I3` | **Pas de réanimation au milieu d'un affrontement** | Relever quelqu'un en pleine fusillade, c'est offrir un avantage de jeu à un camp. Un patient réanimé ne retourne pas dans la scène qui l'a mis à terre. |
| `I4` | **Neutralité sur scène**           | Tu ne prends parti pour personne. Tu ne donnes aucune position, tu ne transportes ni arme ni objet pour un patient, tu ne passes aucun message.                 |
| `I5` | **Deux unités par appel**          | Au-delà, il faut une demande de renfort du chef de scène. Les autres restent disponibles pour le prochain appel.                                               |
| `I6` | **Si on te menace**                | Tu joues la peur, tu coopères, tu ne joues pas les héros. Dès que tu peux, tu lances un `10-99`.                                                                |
| `I7` | **Rapport**                        | Obligatoire pour les cas listés plus haut, avant la fin du service. Il dit ce qui s'est passé, pas ce qui arrange. Un faux rapport : tolérance zéro.           |
| `I8` | **Patient sous garde de la LSPD**  | Les soins passent avant l'interrogatoire : l'agent attend. Les menottes restent, sauf nécessité médicale et accord de l'agent.                                  |
