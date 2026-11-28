# Accéder à la domotique de Jean-Claude

## En deux mots

Jean-Claude a deux « tableaux de bord » pour suivre et piloter à distance sa maison et son van. Ils s'ouvrent comme un site web normal, dans un navigateur (Safari, Chrome, Edge…).

## 1. Home — la maison et la serre

C'est le tableau de bord de la **maison** et de la **serre** (température, vanne d'eau, éclairage…).

Dans la barre d'adresse du navigateur, taper :

```
http://192.168.129.57
```

## 2. Lupo — le van

C'est le tableau de bord du **van** (alarme, caméras, capteurs…).

- **Quand le van est garé à la maison :** taper `http://192.168.129.16:8123`
- **Quand le van est en déplacement :** taper `http://100.106.152.118:8123`

## À retenir

- Ces adresses fonctionnent depuis le **réseau de la maison** (l'ordinateur de bureau ou le WiFi).
- Si une page affiche « Unable to connect », c'est en général que l'appareil n'est pas sur le bon réseau, ou que le van est hors de portée — dans ce cas, essayer l'autre adresse de Lupo.
