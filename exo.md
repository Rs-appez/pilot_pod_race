## 4. Extension : Le Réseau d'Espionnage des Hutts (Architecture Événementielle avec RabbitMQ)

### Contexte de l'extension

Jabba le Hutt ne se contente pas de regarder les courses depuis sa loge : il contrôle le marché noir et veut être informé en temps réel des combines qui se trament sur Tatooine. Tu vas devoir connecter ton API à un **Broker de Messages (RabbitMQ)** pour notifier un service tiers (le *Hutt Information Network*) dès que des événements suspects ou majeurs se produisent.

---

### 1. Configuration de l'Infrastructure (RabbitMQ)

Le producteur (ton API FastAPI) doit publier des messages dans un **Exchange** nommé `podracing_events`.

* **Type d'Exchange :** `topic` (pour permettre de filtrer finement les messages).
* **Format des messages :** JSON.

---

### 2. Les Événements à Publier (Publishers dans FastAPI)

Tu vas devoir modifier tes services existants pour publier un message dans RabbitMQ lors de **3 actions spécifiques** :

#### Événement A : L'Achat au Marché Noir

* **Routing Key :** `market.purchase`
* **Déclencheur :** Succès du `PATCH /parts/{id}`.
* **Payload JSON :**
```json
{
  "event": "PART_PURCHASED",
  "pilot_name": "Anakin Skywalker",
  "part_name": "Propulseur Kessel X-2",
  "price_paid": 450,
  "remaining_credits": 550
}

```



#### Événement B : Alerte de Tricherie / Danger (Gros Pari)

* **Routing Key :** `bets.alert`
* **Déclencheur :** Lors d'un `POST /races/{id}/bets`, si la `Somme_Misée` est **strictement supérieure à 2 000 Crédits**. Jabba flaire le match de catch truqué.
* **Payload JSON :**
```json
{
  "event": "SUSPICIOUS_BET",
  "race_id": 4,
  "bettor": "Watto",
  "amount": 2500,
  "target_pilot_id": 1
}

```



#### Événement C : Rapport d'Accident

* **Routing Key :** `races.accident`
* **Déclencheur :** Lors de la simulation de course (`PATCH /races/{id}` avec statut `"Terminée"`), **uniquement** si le jet de dés a provoqué le statut `"Blessé"` ou `"Mort"` pour le pilote au plus faible blindage.
* **Payload JSON :**
```json
{
  "event": "PILOT_CRASHED",
  "race_name": "Boonta Eve Classic",
  "pilot_name": "Ben Quadinaros",
  "severity": "Mort",
  "cause": "Défaut de blindage"
}

```



---

### 3. Le Consumer : "The Hutt Ledger" (Le Grand Livre de Jabba)

Les étudiants (ou toi, pour leur fournir un mock) doivent écrire un script indépendant (un **Consumer**) dans le langage de leur choix (Python avec `pika`, Node.js, Go...).

Ce service va créer une file d'attente (**Queue**) nommée `jabba_spy_network`, la lier (*bind*) à l'exchange `podracing_events` avec le pattern `*.*` (ou individuellement sur les routing keys ci-dessus) et traiter les messages reçus.

#### Logique du Consumer :

Le script doit simplement lire la file en continu et simuler l'action de Jabba dans la console avec des logs formatés :

* **Si `PART_PURCHASED` :** `[JABBA] "Ah, {pilot_name} s'équipe... Taxez-le un peu plus la prochaine fois."`
* **Si `SUSPICIOUS_BET` :** `[ALERTE TRICHERIE] "{bettor} a misé {amount} sur le pilote {target_pilot_id}. Envoyez des chasseurs de primes surveiller le hangar."`
* **Si `PILOT_CRASHED` :** `[SÉCURITÉ] "Le pilote {pilot_name} est {severity}. Récupérez les débris de son pod avant les ferrailleurs !"`

---