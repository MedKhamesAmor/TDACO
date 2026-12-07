# TDACO — Travaux Dirigés : Algorithme de Colonie de Fourmis (ACO)

Énoncé (images manuscrites dans [`images/`](images/)) et correction complète et vérifiée des deux exercices d'ACO, accompagnés du script de vérification Python [`verify_tdaco.py`](verify_tdaco.py).

- Page 1 : [`images/IMG-20241204-WA0000.jpg`](images/IMG-20241204-WA0000.jpg)
- Page 2 : [`images/IMG_20241205_000339.jpg`](images/IMG_20241205_000339.jpg)

---

## Exercice 1 — ACO pour le problème du Voyageur de Commerce ($n = 4$ villes)

### Énoncé
Instance symétrique à $n = 4$ villes ($A, B, C, D$) avec :
$$AB = 6,\quad AC = 5,\quad AD = 8,\quad BC = 4,\quad BD = 4,\quad CD = 5$$

Exécuter les **deux premières itérations** pour chacune des configurations :
- **(a)** $Q = 20,\; \alpha = 1,\; \beta = 1,\; \tau_0 = 1$
- **(b)** $Q = 20,\; \alpha = 1,\; \beta = 5,\; \tau_0 = 1$
- **(c)** $Q = 20,\; \alpha = 5,\; \beta = 1,\; \tau_0 = 1$

avec $\rho \in \{10^{-3},\; 10^{-2},\; 10^{-1}\}$. Que peut-on conclure ?

### 1. Cycles hamiltoniens possibles
Pour $n = 4$ villes, il existe $\frac{(4-1)!}{2} = 3$ cycles distincts :
1. $A - B - D - C - A$ : $L = 6 + 4 + 5 + 5 = \mathbf{20}$ *(optimum global)*
2. $A - C - B - D - A$ : $L = 5 + 4 + 4 + 8 = \mathbf{21}$
3. $A - B - C - D - A$ : $L = 6 + 4 + 5 + 8 = \mathbf{23}$

### 2. Règles de l'ACO
- **Visibilité heuristique :** $\eta_{ij} = \dfrac{1}{d_{ij}}$
- **Probabilité de transition** depuis la ville $i$ vers $j \in \mathcal{N}_i^k$ (villes non visitées) :
  $$p_{ij}^k(t) = \frac{[\tau_{ij}(t)]^\alpha \cdot [\eta_{ij}]^\beta}{\sum_{l \in \mathcal{N}_i^k} [\tau_{il}(t)]^\alpha \cdot [\eta_{il}]^\beta}$$
- **Mise à jour des phéromones** après chaque itération ($m = 4$ fourmis, une par ville de départ $A, B, C, D$) :
  $$\tau_{ij}(t+1) = (1 - \rho)\,\tau_{ij}(t) + \sum_{k=1}^{m} \Delta\tau_{ij}^k, \quad \Delta\tau_{ij}^k = \begin{cases} \dfrac{Q}{L_k} & \text{si } (i,j) \in \text{tour}_k \\ 0 & \text{sinon} \end{cases}$$

### 3. Itération 1 ($\tau_{ij}(0) = \tau_0 = 1$ partout)
Comme $\tau_0 = 1$, on a $\tau_{ij}^\alpha = 1^\alpha = 1$ pour toutes les arêtes : **les configurations (a) et (c) ont exactement les mêmes probabilités à l'itération 1** ($\beta = 1$).

#### Probabilités au 1er pas depuis chaque ville :

| Ville de départ | $\beta = 1$ (configs **a** et **c**) | $\beta = 5$ (config **b**) |
|---|---|---|
| **$A$** | $P(A\to B)=0.3390,\; P(A\to C)=\mathbf{0.4068},\; P(A\to D)=0.2542$ | $P(A\to B)=0.2684,\; P(A\to C)=\mathbf{0.6679},\; P(A\to D)=0.0637$ |
| **$B$** | $P(B\to A)=0.2500,\; P(B\to C)=\mathbf{0.3750},\; P(B\to D)=\mathbf{0.3750}$ | $P(B\to A)=0.0618,\; P(B\to C)=\mathbf{0.4691},\; P(B\to D)=\mathbf{0.4691}$ |
| **$C$** | $P(C\to A)=0.3077,\; P(C\to B)=\mathbf{0.3846},\; P(C\to D)=0.3077$ | $P(C\to A)=0.1980,\; P(C\to B)=\mathbf{0.6041},\; P(C\to D)=0.1980$ |
| **$D$** | $P(D\to A)=0.2174,\; P(D\to B)=\mathbf{0.4348},\; P(D\to C)=0.3478$ | $P(D\to A)=0.0230,\; P(D\to B)=\mathbf{0.7359},\; P(D\to C)=0.2411$ |

#### Tours construits (choix de la probabilité maximale à chaque étape) :
- **Fourmi 1 (depuis $A$)** : $A \to C \to B \to D \to A$, longueur $L_1 = 5 + 4 + 4 + 8 = 21 \implies \Delta\tau^1 = \frac{20}{21} \approx 0.9524$
- **Fourmi 2 (depuis $B$)** : égalité $B \to C$ et $B \to D$ ($d=4$) ; en poursuivant par $B \to D \to C \to A \to B$, longueur $L_2 = 4 + 5 + 5 + 6 = 20 \implies \Delta\tau^2 = \frac{20}{20} = 1.0000$ *(si $B \to C \to A \to D \to B$, $L_2 = 21$)*
- **Fourmi 3 (depuis $C$)** : $C \to B \to D \to A \to C$, longueur $L_3 = 4 + 4 + 8 + 5 = 21 \implies \Delta\tau^3 = \frac{20}{21} \approx 0.9524$
- **Fourmi 4 (depuis $D$)** : $D \to B \to C \to A \to D$, longueur $L_4 = 4 + 4 + 5 + 8 = 21 \implies \Delta\tau^4 = \frac{20}{21} \approx 0.9524$

#### Dépôts totaux $\sum_{k=1}^{4} \Delta\tau_{ij}^k$ par arête :
- $A-B$ : $1.000000$
- $A-C$ : $1 + 3 \times \frac{20}{21} = \frac{81}{21} \approx 3.857143$
- $A-D$ : $3 \times \frac{20}{21} = \frac{60}{21} \approx 2.857143$
- $B-C$ : $3 \times \frac{20}{21} = \frac{60}{21} \approx 2.857143$
- $B-D$ : $1 + 3 \times \frac{20}{21} = \frac{81}{21} \approx 3.857143$
- $C-D$ : $1.000000$

### 4. Phéromones $\tau_{ij}(1)$ et Itération 2

| $\rho$ | $\tau_{AB}, \tau_{CD}$ | $\tau_{AD}, \tau_{BC}$ | $\tau_{AC}, \tau_{BD}$ | Iter 2 depuis $A$ : config **(a)** ($\alpha=1,\beta=1$) | Iter 2 depuis $A$ : config **(b)** ($\alpha=1,\beta=5$) | Iter 2 depuis $A$ : config **(c)** ($\alpha=5,\beta=1$) |
|---|---|---|---|---|---|---|
| **$10^{-3}$** | `1.9990` | `3.8561` | `4.8561` | $P_{AB}=0.1865,\; P_{AC}=\mathbf{0.5437},\; P_{AD}=0.2698$ | $P_{AB}=0.1333,\; P_{AC}=\mathbf{0.8057},\; P_{AD}=0.0610$ | $P_{AB}=0.0082,\; P_{AC}=\mathbf{0.8284},\; P_{AD}=0.1635$ |
| **$10^{-2}$** | `1.9900` | `3.8471` | `4.8471` | $P_{AB}=0.1861,\; P_{AC}=\mathbf{0.5440},\; P_{AD}=0.2699$ | $P_{AB}=0.1330,\; P_{AC}=\mathbf{0.8060},\; P_{AD}=0.0610$ | $P_{AB}=0.0081,\; P_{AC}=\mathbf{0.8288},\; P_{AD}=0.1632$ |
| **$10^{-1}$** | `1.9000` | `3.7571` | `4.7571` | $P_{AB}=0.1822,\; P_{AC}=\mathbf{0.5475},\; P_{AD}=0.2703$ | $P_{AB}=0.1299,\; P_{AC}=\mathbf{0.8092},\; P_{AD}=0.0609$ | $P_{AB}=0.0071,\; P_{AC}=\mathbf{0.8330},\; P_{AD}=0.1600$ |

### 5. Conclusions
1. **Rôle de $\alpha$ (poids des phéromones)** : Quand $\alpha$ est grand (**c**, $\alpha=5$), l'influence des phéromones déposées est amplifiée exponentiellement : dès l'itération 2, $P(A\to B)$ chute de `0.1865` à `0.0082` et $P(A\to C)$ monte à `0.83`, ce qui accélère la **convergence** mais risque une **stagnation prématurée** sur des sous-optima (ici l'arête $A-D$ de longueur $8$ garde $P=0.16$ alors que $A-B$ qui appartient au cycle optimal $A-B-D-C-A$ tombe à $0.008$).
2. **Rôle de $\beta$ (poids de la visibilité $\eta=1/d$)** : Quand $\beta$ est grand (**b**, $\beta=5$), l'algorithme se comporte de manière quasi-**gloutonne** dès la 1ère itération en privilégiant fortement les arêtes courtes ($A-C$, $B-C$, $B-D$), indépendamment des phéromones.
3. **Équilibre $\alpha=1, \beta=1$ (**a**)** : Offre le meilleur compromis entre **exploration** (diversité des chemins) et **exploitation** (renforcement des bons tours).
4. **Rôle de $\rho$ (taux d'évaporation)** : Plus $\rho$ est grand ($10^{-1}$ vs $10^{-3}$), plus les phéromones initiales $\tau_0$ s'effacent vite, ce qui augmente le contraste relatif entre les nouveaux dépôts et l'historique (adaptation plus rapide mais oubli plus fort).

---

## Exercice 2 — Sélection de modules de formation (Sac à dos 0-1 par ACO)

### Données

| Module $i$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Crédit $c_i$ | 8 | 5 | 2 | 7 | 4 |
| Volume horaire $h_i$ | 24 | 20 | 30 | 40 | 12 |

Capacité maximale : $H_{\max} = 50$ heures (modules non fractionnables).

### 1) Type du problème d'optimisation
Il s'agit d'un problème d'**optimisation combinatoire** (et discrète, mono-objectif, sous contrainte) : précisément un **problème du sac à dos binaire (0-1 Knapsack Problem)**.

### 2) Taille de l'espace de recherche
Avec $n = 5$ modules, chaque module est soit choisi ($1$), soit écarté ($0$). L'espace de recherche contient :
$$|\Omega| = 2^5 = \mathbf{32\text{ solutions candidates}}$$
*(dont **11** solutions réalisables respectant $\sum h_i x_i \le 50$ ; l'optimum exact est $\{1, 2\}$ avec $44\text{ h}$ et $\mathbf{13\text{ crédits}}$).*

### 3) Formulation mathématique
- **Variables de décision** : $x_i \in \{0, 1\}$ pour $i \in \{1, 2, 3, 4, 5\}$ ($x_i = 1$ si le module $i$ est sélectionné, $0$ sinon).
- **Fonction objectif** :
  $$\max Z(x) = \sum_{i=1}^{5} c_i x_i = 8x_1 + 5x_2 + 2x_3 + 7x_4 + 4x_5$$
- **Contrainte de capacité** :
  $$\sum_{i=1}^{5} h_i x_i = 24x_1 + 20x_2 + 30x_3 + 40x_4 + 12x_5 \le 50$$
- **Contrainte d'intégrité** : $x_i \in \{0, 1\},\; \forall i \in \{1, \dots, 5\}$.

### 4) Résolution par ACO

#### a) Composantes d'une solution
Les composantes d'une solution sont les **modules** $M_i$ ($i \in \{1, 2, 3, 4, 5\}$) retenus dans la formation ; une solution $x$ est un sous-ensemble valide $S \subseteq \{1, 2, 3, 4, 5\}$ tel que $\sum_{i \in S} h_i \le 50$ (équivalent au vecteur binaire $(x_1, x_2, x_3, x_4, x_5) \in \{0, 1\}^5$).

#### b) Probabilités de choix après le module 1 (1ère itération, $\alpha = \beta = \tau_0 = 2$)
On calcule d'abord le ratio $\frac{h_i}{c_i}$ et la distance $d(1, j) = \left|\frac{h_1}{c_1} - \frac{h_j}{c_j}\right| + 1$ :
- $\frac{h_1}{c_1} = \frac{24}{8} = 3$
- $\frac{h_2}{c_2} = \frac{20}{5} = 4 \implies d(1, 2) = |3 - 4| + 1 = \mathbf{2}$
- $\frac{h_3}{c_3} = \frac{30}{2} = 15 \implies d(1, 3) = |3 - 15| + 1 = \mathbf{13}$
- $\frac{h_4}{c_4} = \frac{40}{7} \implies d(1, 4) = \left|3 - \frac{40}{7}\right| + 1 = \frac{19}{7} + 1 = \mathbf{\frac{26}{7}} \approx 3.7143$
- $\frac{h_5}{c_5} = \frac{12}{4} = 3 \implies d(1, 5) = |3 - 3| + 1 = \mathbf{1}$

**Vérification de la contrainte de capacité ($50 - h_1 = 26\text{ h}$ restantes) :**
- Module 2 ($h_2 = 20 \le 26$) : **réalisable** ($24 + 20 = 44 \le 50$)
- Module 3 ($h_3 = 30 > 26$) : **non réalisable** ($24 + 30 = 54 > 50$) $\implies P(1 \to 3) = \mathbf{0}$
- Module 4 ($h_4 = 40 > 26$) : **non réalisable** ($24 + 40 = 64 > 50$) $\implies P(1 \to 4) = \mathbf{0}$
- Module 5 ($h_5 = 12 \le 26$) : **réalisable** ($24 + 12 = 36 \le 50$)

Avec $\tau_0 = 2$, $\alpha = 2$, $\beta = 2$, les poids sur les candidats réalisables $\{2, 5\}$ sont :
- $w_{12} = \tau_0^\alpha \cdot \left(\frac{1}{d(1,2)}\right)^\beta = 2^2 \cdot \left(\frac{1}{2}\right)^2 = 4 \cdot \frac{1}{4} = 1$
- $w_{15} = \tau_0^\alpha \cdot \left(\frac{1}{d(1,5)}\right)^\beta = 2^2 \cdot \left(\frac{1}{1}\right)^2 = 4 \cdot 1 = 4$

D'où les probabilités exactes :
$$P(1 \to 2) = \frac{1}{1 + 4} = \frac{1}{5} = \mathbf{0.20}\;(20\%),\quad P(1 \to 3) = \mathbf{0},\quad P(1 \to 4) = \mathbf{0},\quad P(1 \to 5) = \frac{4}{5} = \mathbf{0.80}\;(80\%)$$

*(Remarque : si l'on appliquait la formule brute sur les 4 modules $\{2, 3, 4, 5\}$ sans filtrer la capacité, on obtiendrait $P_{12} \approx 0.1882$, $P_{13} \approx 0.0045$, $P_{14} \approx 0.0546$, $P_{15} \approx 0.7528$.)*

#### c) Quantité de phéromone ajoutée à l'arête $(1, 2)$ si la fourmi choisit le module 2
Après le choix des modules $1$ et $2$, le volume horaire cumulé est :
$$h_1 + h_2 = 24 + 20 = 44\text{ h}$$
La capacité restante est $50 - 44 = 6\text{ h}$, ce qui est inférieur au plus petit module restant ($h_5 = 12\text{ h}$). La fourmi **termine donc sa construction** avec la solution complète $S = \{1, 2\}$ de valeur totale :
$$Z(S) = c_1 + c_2 = 8 + 5 = \mathbf{13\text{ crédits}}$$

La quantité de phéromone déposée sur l'arête $(1, 2)$ est donc :
- Selon la formulation standard de **maximisation** pour le sac à dos ($\Delta\tau_{ij}^k = Z(S_k)$ ou $Q \cdot Z(S_k)$) :
  $$\Delta\tau_{12} = \mathbf{13} \quad (\text{ou } 13\,Q \text{ si un facteur d'échelle } Q \text{ est utilisé})$$
- *(Si l'on applique la formule inverse de la distance $\Delta\tau_{12} = \frac{Q}{d(1, 2)}$ avec $d(1, 2) = 2$, on obtient $\frac{Q}{2}$, soit $0.5$ pour $Q = 1$.)*

---

## Vérification par script

```bash
python verify_tdaco.py
```
