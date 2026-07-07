# Sujet d'Exercice — API REST : Podracing Championship Manager

## Contexte

Bienvenue sur Tatooine. Vous devez développer l'API de gestion du championnat clandestin de courses de Pods (Podracing). L'application gère les pilotes, l'achat et l'équipement de pièces détachées sur le marché noir, les inscriptions aux courses, les paris et la simulation des résultats.

---

## 1. Modèle de Données (Database Schema)

Votre base de données doit être composée de **5 ressources principales** (tables) interconnectées :

1. **Pilots (`/pilots`) :** ID, Nom, Espèce, Crédits, Statut (Actif, Blessé, Mort), Niveau (Débutant, Confirmé, Légende).
2. **Pods (`/pods`) :** ID, Nom, Vitesse_Base, Maniabilité_Base, Blindage, Pilot_ID (Relation 1:1 avec un Pilote).
3. **Parts (`/parts`) :** ID, Nom, Type (Moteur, Propulseur, Cockpit), Boost_Vitesse, Boost_Maniabilité, Prix, Pod_ID (Clé étrangère optionnelle, `null` si la pièce est encore disponible sur le marché noir).
4. **Races (`/races`) :** ID, Nom_Circuit, Dangerosité (Facile, Modérée, Mortelle), Prix_Inscription, Cashprize, Statut (Inscriptions, En_Cours, Terminée).
5. **Bets (`/bets`) :** ID, Race_ID, Pilot_ID (Le pilote sur lequel on mise), Parieur (Nom), Somme_Misée, Côte_Verrouillée, Statut (En_Attente, Gagné, Perdu).

---

## 2. Spécifications des Endpoints & Logique Métier

### 2.1 Écurie et Marché Noir (Gestion des Pilotes & Équipements)

* **`POST /pilots`** : Crée un nouveau pilote.
* **Règle métier :** Un pilote démarre obligatoirement avec **1 000 Crédits**, le statut **"Actif"** et le niveau **"Débutant"**. Un Pod de base (avec des statistiques au choix) lui est automatiquement associé à la création.


* **`GET /pilots?sort=-credits`** : Retourne la liste des pilotes triés par crédits décroissants (faisant office de Leaderboard).
* **`PATCH /parts/{id}`** : Permet à un pilote d'acheter et d'équiper une pièce détachée disponible sur le marché noir. Le body JSON contient le `pod_id` du Pod qui reçoit la pièce.
* **Règles métier :** * La pièce doit être disponible (`pod_id IS NULL`).
* Le pilote propriétaire du Pod doit posséder un montant de crédits $\ge$ au prix de la pièce. Ce montant est immédiatement déduit de son compte.
* Un Pod ne peut avoir au maximum que **3 pièces** équipées simultanément. Si la limite est atteinte, l'API renvoie une erreur `400 Bad Request`.





> 💡 **Règle de calcul des stats du Pod :** À tout moment, la vitesse réelle d'un Pod est égale à sa `Vitesse_Base` + la somme des `Boost_Vitesse` de toutes ses pièces équipées. (Idem pour la maniabilité).

### 2.2 Phase de Préparation (Inscriptions & Paris)

* **`POST /races`** : Crée une nouvelle course. Le statut initial est obligatoirement **"Inscriptions"** et le `Cashprize` de base est défini à la création.
* **`POST /races/{id}/pilots`** : Inscrit un pilote à une course spécifique (Table d'association). Le body JSON contient le `pilot_id`.
* **Règles métier :**
* La course doit être en statut **"Inscriptions"**.
* Le pilote doit être **"Actif"** (un pilote blessé ou mort ne peut pas s'inscrire $\rightarrow$ `400 Bad Request`).
* Le pilote doit avoir assez de crédits pour payer le `Prix_Inscription`. Ce montant est déduit de ses crédits et **immédiatement ajouté** au `Cashprize` total de la course.
* **Restriction de Niveau :** Si la course possède une dangerosité **"Mortelle"**, l'accès est strictement interdit aux pilotes de niveau **"Débutant"** ($\rightarrow$ `403 Forbidden`).




* **`POST /races/{id}/bets`** : Permet à un parieur d'enregistrer une mise sur un pilote inscrit.
* **Règles métier :**
* Un pari ne peut être placé que si la course est au statut **"Inscriptions"**.
* Le pilote ciblé doit être préalablement inscrit à cette course.
* La côte du pilote est calculée **dynamiquement à l'instant précis du pari** selon la formule suivante :

$$\text{Côte} = 1 + \left( \frac{\text{Somme totale misée sur la course (tous pilotes confondus)}}{\text{Somme misée sur ce pilote} \times 1.5} \right)$$



*(Si c'est le tout premier pari sur ce pilote pour cette course, la côte par défaut est fixée à **2.0**).*
* Cette valeur est définitivement figée dans le champ `Côte_Verrouillée` du pari.





### 2.3 Déroulement et Simulation (Automate d'États)

La progression d'une course s'effectue exclusivement via la modification de son statut.

* **`GET /races/{id}`** : Renvoie les détails complets de la course, la liste des pilotes inscrits, ainsi que les côtes dynamiques actuelles de chaque pilote (visibles avant la fermeture des paris).
* **`PATCH /races/{id}`** : Modifie le statut de la course. Le serveur intercepte la transition demandée dans le body JSON (`{"status": "En_Cours"}` ou `{"status": "Terminée"}`) et exécute les règles suivantes :

#### Transition A : De "Inscriptions" à "En_Cours"

* **Règle métier :** Verrouille la course. Plus aucune inscription (`POST /races/{id}/pilots`) ni aucun pari (`POST /races/{id}/bets`) n'est accepté.

#### Transition B : De "En_Cours" à "Terminée"

* **Règle métier :** Le serveur déclenche l'algorithme de **simulation de la course** :
1. **Calcul du Score de Performance :** Pour chaque pilote inscrit, l'API calcule son score final :

$$\text{Score} = (\text{Vitesse Totale du Pod} \times 0.6) + (\text{Maniabilité Totale du Pod} \times 0.4) + \text{Bonus Niveau}$$



*(Bonus Niveau : Débutant = 0 | Confirmé = 15 | Légende = 30).*
2. **Gestion des Accidents (Le Facteur Danger) :** On identifie le pilote ayant le Pod avec le plus faible `Blindage` sur la ligne de départ :
* Si la course est **"Modérée"** : Ce pilote a 10% de chances de voir son statut passer à **"Blessé"**.
* Si la course est **"Mortelle"** : Ce pilote a 20% de chances de voir son statut passer à **"Mort"**.


3. **Podium & Récompense :** Le pilote obtenant le `Score` le plus élevé est déclaré vainqueur.
* L'intégralité du `Cashprize` accumulé lui est versée (ajoutée à ses crédits).
* Il monte en grade : Débutant $\rightarrow$ Confirmé, ou Confirmé $\rightarrow$ Légende.


4. **Clôture des Paris :** Tous les paris associés au pilote vainqueur passent au statut **"Gagné"**. Tous les autres paris de la course passent au statut **"Perdu"**. Les gains théoriques de chaque parieur gagnant sont calculés via `Somme_Misée * Côte_Verrouillée`.



---

## 3. Contraintes Techniques Obligatoires

* **Frameworks :** FastAPI et SQLAlchemy (2.0 de préférence, style déclaratif moderne).
* **Architecture :** Séparation stricte des responsabilités (Routeurs pour HTTP, Modèles pour la BDD, Schémas Pydantic pour la validation, et une couche Service dédiée pour encapsuler toute la logique métier et les calculs mathématiques).
* **Gestion des Erreurs :** Utilisation rigoureuse des codes HTTP appropriés (`201 Created`, `200 OK`, `400 Bad Request`, `403 Forbidden`, `402 Payment Required`).
* **Base de données & Migrations :** Utilisation d'**Alembic** pour générer et appliquer l'historique des migrations de ton schéma.
* **Tests:** Mettre en place des tests unitaires avec `pytest`.

## 4. Base Data Fixtures

Voici un jeu de données de base (fixtures) cohérent avec l'univers de l'énoncé. Les IDs sont fictifs et correspondront à ceux générés par ta base de données, mais les relations et les prix respectent parfaitement toutes tes règles métier (crédits initiaux, prix abordables, etc.).

Tu peux charger ces données via un script d'initialisation (`seed.py`)

---

### 1. Pilotes (`pilots`)

*Tous les pilotes commencent "Actifs", au rang "Débutant", et possèdent exactement 1 000 Crédits (sauf Sebulba qui est l'exception "Boss" pré-configurée si tu veux tester un pilote déjà Légende).*

| ID | Nom | Espèce | Crédits | Statut | Niveau |
| --- | --- | --- | --- | --- | --- |
| **1** | Anakin Skywalker | Humain | 1000 | Actif | Débutant |
| **2** | Gasgano | Xexto | 1000 | Actif | Débutant |
| **3** | Ben Quadinaros | Toong | 1000 | Actif | Débutant |
| **4** | Sebulba | Dug | 5000 | Actif | Légende |

---

### 2. Pods (`pods`)

*Chaque pod est lié à son pilote respectif via `pilot_id`. Les statistiques représentent la base brute du véhicule avant l'ajout de pièces.*

| ID | Nom | Vitesse_Base | Maniabilité_Base | Blindage | Pilot_ID |
| --- | --- | --- | --- | --- | --- |
| **1** | Radon-Ulzer | 50 | 40 | 15 | 1 (Anakin) |
| **2** | Ord Pedrovia | 45 | 55 | 20 | 2 (Gasgano) |
| **3** | Balta-Tridura | 30 | 30 | 10 | 3 (Ben Q.) |
| **4** | Plug-Gargantu | 70 | 35 | 35 | 4 (Sebulba) |

---

### 3. Pièces Détachées au Marché Noir (`parts`)

*Voici le catalogue disponible. Note que les pièces avec `pod_id = null` sont en vente au marché noir. J'ai pré-équipé une pièce sur le pod d'Anakin et une sur celui de Sebulba pour l'exemple.*

| ID | Nom | Type | Boost_Vitesse | Boost_Maniabilité | Prix | Pod_ID |
| --- | --- | --- | --- | --- | --- | --- |
| **1** | Injecteur d'Hydro-Spanner | Moteur | +15 | 0 | 350 | **1** (Pod Anakin) |
| **2** | Lance-Flammes Illégal | Cockpit | 0 | 0 | 600 | **4** (Pod Sebulba) |
| **3** | Propulseur Kessel X-2 | Propulseur | +25 | -5 | 450 | *null* (À vendre) |
| **4** | Stabilisateur Corellien | Cockpit | 0 | +20 | 300 | *null* (À vendre) |
| **5** | Micro-Turbo à Plasma | Moteur | +35 | -10 | 800 | *null* (À vendre) |
| **6** | Blindage en Beskar Recyclé | Cockpit | -5 | +5 | 500 | *null* (À vendre) |

---
