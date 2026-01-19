# Guide Data Analyst - UX & Storytelling du Rapport Tenancy Schedule

> **Document de Référence pour les Analystes de Données**
>
> Ce guide synthétise les objectifs de reporting, les bonnes pratiques UX et les recommandations de storytelling pour garantir que les rapports Power BI répondent efficacement aux besoins métiers.
>
> **Version** : 1.0
> **Date** : 15 janvier 2026
> **Auteur** : Claude AI Assistant pour ACS DataSolutions

---

## Table des Matières

1. [Vue d'Ensemble du Projet](#1-vue-densemble-du-projet)
2. [Architecture des Pages de Rapport](#2-architecture-des-pages-de-rapport)
3. [Analyse Détaillée par Page](#3-analyse-détaillée-par-page)
4. [Principes de Design UX](#4-principes-de-design-ux)
5. [Framework de Data Storytelling](#5-framework-de-data-storytelling)
6. [KPIs et Mesures Critiques](#6-kpis-et-mesures-critiques)
7. [Formatage Conditionnel et Seuils](#7-formatage-conditionnel-et-seuils)
8. [Recommandations pour les Analystes](#8-recommandations-pour-les-analystes)
9. [Checklist de Validation](#9-checklist-de-validation)
10. [Annexes](#10-annexes)

---

## 1. Vue d'Ensemble du Projet

### 1.1 Contexte Métier

Le **Tenancy Schedule** (État Locatif) est un rapport stratégique pour la gestion de portefeuilles immobiliers commerciaux. Il transforme les données du système Yardi en tableaux de bord analytiques conformes aux standards institutionnels (EPRA, INREV, RICS).

**Utilisateurs Cibles** :
| Rôle | Besoins Principaux | Fréquence d'Usage |
|------|---------------------|-------------------|
| Asset Manager | Suivi quotidien des baux, revenus, vacance | Quotidien/Hebdomadaire |
| Investment Committee | Analyse stratégique du portefeuille | Mensuel/Trimestriel |
| Risk Manager | Évaluation concentration locataires | Mensuel |
| Valuateur | Données pour valorisation | Trimestriel |
| Comptable/Finance | Reconciliation des loyers | Mensuel |

### 1.2 Objectifs de Reporting

Le rapport doit répondre à **7 questions métiers fondamentales** :

1. **Vue d'ensemble** : Quelle est la composition et la performance globale du portefeuille ?
2. **Échéances** : Quels baux arrivent à échéance et quel est le risque de non-renouvellement ?
3. **Vacance** : Quel est le taux d'occupation et le potentiel de revenus perdus ?
4. **Revenus** : Comment les loyers se comparent-ils au marché et quelle est l'évolution attendue ?
5. **Concentration** : Quelle est l'exposition aux principaux locataires ?
6. **Qualité** : Les données sont-elles fiables et complètes ?
7. **Référentiel** : Où trouver les définitions des données ?

### 1.3 Standards de Référence

Le rapport s'aligne sur les standards suivants :

- **EPRA** (European Public Real Estate Association) : Métriques de performance
- **INREV** (European Association for Investors in Non-Listed Real Estate Vehicles) : Reporting risque
- **RICS Red Book** : Standards de valorisation
- **Benchmarks JLL/CBRE** : Pratiques de marché

---

## 2. Architecture des Pages de Rapport

### 2.1 Structure Actuelle

Le rapport contient **7 pages** organisées comme suit :

```
┌─────────────────────────────────────────────────────────────────┐
│                    STRUCTURE DU RAPPORT                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Page 1: Tenancy Schedule Overview (Page d'accueil)            │
│  ├── Vue synthétique du portefeuille                           │
│  └── Navigation vers les pages détaillées                      │
│                                                                 │
│  Page 2: Lease Expiry Profile (Profil d'Échéances)             │
│  ├── Analyse WALT/WALB                                         │
│  └── Calendrier des expirations                                │
│                                                                 │
│  Page 3: Vacancy & Occupancy (Vacance et Occupation)           │
│  ├── Taux d'occupation par actif                               │
│  └── Analyse des surfaces vacantes                             │
│                                                                 │
│  Page 4: Rental Income (Revenus Locatifs)                      │
│  ├── Structure des loyers                                      │
│  └── Analyse PSM (€/m²)                                        │
│                                                                 │
│  Page 5: Tenant Concentration (Concentration Locataires)       │
│  ├── Analyse Top 10 locataires                                 │
│  └── Indice HHI de concentration                               │
│                                                                 │
│  Page 6: check area (Page technique - développement)           │
│  └── Contrôle qualité des surfaces                             │
│                                                                 │
│  Page 7: Data Dictionary (Dictionnaire de Données)             │
│  └── Référentiel des définitions                               │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 Dimensions Standard

Toutes les pages utilisent le format suivant :
- **Résolution** : 1280 × 720 pixels (16:9)
- **Mode d'affichage** : "FitToPage" (ajustement automatique)
- **Couleur de fond** : Blanc (#FFFFFF)

### 2.3 Hiérarchie de Navigation Recommandée

```
                    ┌──────────────────┐
                    │    OVERVIEW      │  ← Point d'entrée
                    │    (Page 1)      │
                    └────────┬─────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
         ▼                   ▼                   ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│  Lease Expiry   │ │    Vacancy      │ │  Rental Income  │
│   (Page 2)      │ │   (Page 3)      │ │   (Page 4)      │
└────────┬────────┘ └────────┬────────┘ └────────┬────────┘
         │                   │                   │
         └───────────────────┼───────────────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │   Tenant Conc.   │
                    │    (Page 5)      │
                    └──────────────────┘
```

---

## 3. Analyse Détaillée par Page

### 3.1 Page 1 : Tenancy Schedule Overview

#### Objectif
Fournir une **photographie instantanée** du portefeuille permettant d'identifier rapidement les points d'attention.

#### KPIs Héros (6 cartes)

| # | KPI | Mesure DAX | Format | Seuil Alerte |
|---|-----|------------|--------|--------------|
| 1 | Loyer Annuel Total | `[Annual Rent (€/year)]` | €#,##0 | - |
| 2 | Loyer Moyen PSM | `[Annual Rent (€/sqm/year)]` | €#,##0.00 | <€200 ou >€400 |
| 3 | Taux d'Occupation | `[Occupancy Rate (%)]` | 0.0% | <90% |
| 4 | WALT | `[Compound WALT]` | 0.0 ans | <3 ans |
| 5 | Loyers Expiration 12M | `[Rent Expiring 12 Months]` | €#,##0 | >25% du total |
| 6 | Nombre de Baux | `[Count Active Leases]` | #,##0 | - |

#### Visuels Principaux

1. **Top 10 Actifs par Loyer** (Bar Chart horizontal)
   - Axe Y : Nom de l'actif
   - Valeur : Loyer annuel (€)
   - Couleur : Dégradé par rang (Navy → Slate)

2. **Répartition par Type d'Usage** (Donut Chart)
   - Segments : Office, Retail, Warehouse, Hotel, Parking, Other
   - Centre : Total loyer

3. **Répartition par Pays** (Donut Chart)
   - Segments : France, Germany, Luxembourg, Spain
   - Centre : Total loyer

4. **Matrice Récapitulative** (Matrix)
   - Lignes : Entité juridique, Actif
   - Colonnes : Surface, Loyer, PSM, Occupation, WALT

#### Storytelling - Questions à Répondre

> "Aujourd'hui, le portefeuille représente **€X.XM** de loyers annuels sur **XX** baux actifs.
> Le taux d'occupation est de **XX.X%** avec un WALT moyen de **X.X ans**.
> **XX%** des loyers arrivent à échéance dans les 12 prochains mois."

---

### 3.2 Page 2 : Lease Expiry Profile

#### Objectif
Analyser le **profil d'échéances** pour anticiper les risques de vacance et planifier les renégociations.

#### KPIs Héros

| # | KPI | Mesure | Format | Seuil |
|---|-----|--------|--------|-------|
| 1 | WALT Portfolio | `[Compound WALT]` | 0.0 Y | <3Y: Rouge |
| 2 | WALB Portfolio | `[Compound WALB]` | 0.0 Y | <2Y: Rouge |
| 3 | Expirations 12M | `[Rent Expiring 12 Months]` | €#,##0 | >30%: Alerte |
| 4 | Options Break 12M | `[Break Options 12 Months]` | #,##0 | >10: Surveiller |
| 5 | Taux Renouvellement | `[Renewal Rate %]` | 0.0% | <70%: Risque |
| 6 | Durée Résiduelle Moy | `[Avg Remaining Term]` | 0.0 Y | - |

#### Visuels Principaux

1. **Waterfall Expirations par Année** (Stacked Column)
   - Axe X : Années (Année en cours → +10 ans)
   - Valeurs empilées : Par type d'usage
   - Ligne cumulative : % cumulé du portfolio

2. **WALT par Actif** (Bar Chart)
   - Barres : WALT par actif
   - Ligne référence : Moyenne portfolio
   - Couleurs : Rouge (<3Y), Ambre (3-5Y), Vert (>5Y)

3. **Heatmap Échéances** (Matrix avec formatage)
   - Lignes : Actifs
   - Colonnes : Années
   - Valeurs : Loyer expirant (€)
   - Couleur : Intensité par montant

4. **Timeline Options Break** (Gantt simplifié)
   - Visualisation des prochaines options de break
   - Filtrage par période (30/60/90 jours)

#### Storytelling - Arc Narratif

```
┌─────────────────────────────────────────────────────────────────┐
│ DÉBUT → MILIEU → FIN                                            │
├─────────────────────────────────────────────────────────────────┤
│ 1. Position Actuelle                                            │
│    "Le WALT du portfolio est de X.X ans, {meilleur/comparable/  │
│    inférieur} à la moyenne du marché de X.X ans."               │
│                                                                 │
│ 2. Risque Immédiat                                              │
│    "€X.XM (XX%) de loyers expirent dans les 12 prochains mois, │
│    concentrés sur X actifs/locataires."                         │
│                                                                 │
│ 3. Actions Recommandées                                         │
│    "Priorité : renégocier les baux de [Top 3 actifs] qui       │
│    représentent XX% du risque d'expiration."                    │
└─────────────────────────────────────────────────────────────────┘
```

---

### 3.3 Page 3 : Vacancy & Occupancy

#### Objectif
Quantifier la **vacance** et identifier les opportunités de relocation ou réduction de charges.

#### KPIs Héros

| # | KPI | Mesure | Format | Seuil |
|---|-----|--------|--------|-------|
| 1 | Taux Occupation | `[Occupancy Rate (%)]` | 0.0% | <90%: Ambre, <85%: Rouge |
| 2 | Surface Vacante | `[Vacant Area (sqm)]` | #,##0 m² | - |
| 3 | Loyer Potentiel Perdu | `[Potential Rent Loss (€)]` | €#,##0 | - |
| 4 | PSM Moyen Vacance | `[Avg PSM Vacant]` | €#,##0/m² | - |
| 5 | Durée Vacance Moy | `[Avg Vacancy Duration]` | #,##0 jours | >180: Rouge |
| 6 | Unités Vacantes | `[Count Vacant Units]` | #,##0 | - |

#### Visuels Principaux

1. **Occupation par Actif** (Stacked Bar 100%)
   - Segment 1 : Loué (Vert)
   - Segment 2 : Vacant (Rouge)
   - Ligne : Objectif 95%

2. **Vieillissement Vacance** (Donut Chart)
   - <30 jours : Vert
   - 30-90 jours : Ambre
   - 90-180 jours : Orange
   - >180 jours : Rouge

3. **Évolution Taux Occupation** (Line Chart)
   - Axe X : Mois/Trimestres
   - Ligne 1 : Taux réel
   - Ligne 2 : Objectif
   - Zone : Écart

4. **Carte Détail Vacance** (Table)
   - Colonnes : Actif, Unité, Surface, PSM Estimé, Durée Vacance, Statut Marketing

#### Formule de Calcul - Loyer Potentiel Perdu

```dax
Potential Rent Loss (€) =
VAR _VacantArea = [Vacant Area (sqm)]
VAR _AvgPSM =
    CALCULATE(
        [Annual Rent (€/sqm/year)],
        Ref_Leases[Lease Name] <> "VACANCY"
    )
RETURN
_VacantArea * _AvgPSM
```

#### Storytelling - Insight Automatique

> **Si occupation < 90%** :
> "⚠ Le taux d'occupation de XX.X% est inférieur à l'objectif de 95%.
> La vacance de X,XXX m² représente un manque à gagner potentiel de €XXX,XXX/an.
> X unités sont vacantes depuis plus de 6 mois et nécessitent une action marketing renforcée."

---

### 3.4 Page 4 : Rental Income

#### Objectif
Analyser la **structure des revenus locatifs**, comparer aux valeurs de marché et anticiper les impacts d'indexation.

#### KPIs Héros

| # | KPI | Mesure | Format | Seuil |
|---|-----|--------|--------|-------|
| 1 | Loyer Passant | `[Annual Rent (€/year)]` | €#,##0 | - |
| 2 | PSM Moyen | `[Annual Rent (€/sqm/year)]` | €#,##0.00 | Benchmark marché |
| 3 | Charges Locatives | `[Annual Service Charges (€)]` | €#,##0 | - |
| 4 | Loyer Brut | `[Annual Gross Rent (€)]` | €#,##0 | - |
| 5 | Indexations à Venir | `[Count Upcoming Indexations]` | #,##0 | >50: Info |
| 6 | Hausse Attendue | `[Expected Indexation Uplift €]` | €#,##0 | - |

#### Visuels Principaux

1. **Treemap Loyers par Actif**
   - Taille : Loyer annuel
   - Couleur : PSM (gradient bleu → orange)
   - Labels : Nom actif, Montant, PSM

2. **Répartition par Type d'Usage** (Donut)
   - Office, Retail, Warehouse, etc.
   - Centre : Total

3. **Benchmark PSM** (Bullet Chart)
   - Barre : PSM réel
   - Ligne : PSM marché (référence)
   - Couleur : Écart (vert si > marché, rouge si <)

4. **Calendrier Indexation** (Timeline/Gantt)
   - Mois/Trimestres à venir
   - Indicateurs par date d'indexation

#### Mesures d'Analyse Réversionnaire

```dax
// Écart PSM vs Marché
Rent PSM Variance % =
VAR _Actual = [Annual Rent (€/sqm/year)]
VAR _Market = [Market Rent PSM]
RETURN
DIVIDE(_Actual - _Market, _Market, BLANK())

// Statut Réversionnaire
Rent PSM Variance Status =
SWITCH(
    TRUE(),
    [Rent PSM Variance %] > 0.05, "Sur-loué",
    [Rent PSM Variance %] >= -0.05, "Au marché",
    [Rent PSM Variance %] >= -0.15, "Légèrement sous-loué",
    "Significativement sous-loué"
)
```

---

### 3.5 Page 5 : Tenant Concentration

#### Objectif
Évaluer le **risque de concentration** locataires et la qualité des garanties.

#### KPIs Héros

| # | KPI | Mesure | Format | Seuil |
|---|-----|--------|--------|-------|
| 1 | Top 1 Locataire | `[Top 1 Tenant %]` | 0.0% | >15%: Rouge, 10-15%: Ambre |
| 2 | Top 5 Locataires | `[Top 5 Tenants %]` | 0.0% | >40%: Rouge |
| 3 | Top 10 Locataires | `[Top 10 Tenants %]` | 0.0% | >60%: Rouge |
| 4 | Couverture Sécurité | `[Avg Security Coverage]` | 0.0 M | <3M: Rouge |
| 5 | Nb Locataires | `[Count Distinct Tenants]` | #,##0 | - |
| 6 | Indice HHI | `[HHI Concentration]` | #,##0 | >2500: Rouge |

#### Interprétation Indice HHI

```
┌─────────────────────────────────────────────────────────────────┐
│                    INTERPRÉTATION HHI                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  HHI < 1500    │  DIVERSIFIÉ         │  Risque faible          │
│  1500 ≤ HHI < 2500 │ MODÉRÉMENT CONCENTRÉ │ Surveiller         │
│  HHI ≥ 2500    │  TRÈS CONCENTRÉ      │  Risque élevé          │
│                                                                 │
│  Formule : HHI = Σ (Part de marché en %)²                      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Visuels Principaux

1. **Pareto Top 10** (Combo Chart)
   - Barres : Loyer par locataire
   - Ligne : % cumulé
   - Seuils : 50%, 80%

2. **Scatter Sécurité/Exposition** (Bubble Chart)
   - X : Loyer annuel
   - Y : Couverture sécurité (mois)
   - Taille : Surface
   - Couleur : Niveau de risque

3. **Diversification Sectorielle** (Donut)
   - Secteurs d'activité des locataires

4. **Alertes Dépendance** (Cards)
   - Locataires mono-actif avec >5% du portfolio

---

### 3.6 Page 6 : Check Area (Développement)

**Note** : Cette page est destinée au contrôle qualité des surfaces. Elle devrait être masquée en production ou convertie en rapport séparé.

---

### 3.7 Page 7 : Data Dictionary

#### Objectif
Fournir un **référentiel** de toutes les définitions de données pour assurer une compréhension commune.

#### Contenu Recommandé

- Liste des tables et leur rôle
- Définition de chaque mesure
- Règles de calcul métier
- Sources de données
- Fréquence de rafraîchissement

---

## 4. Principes de Design UX

### 4.1 Charte Graphique Real Estate

```
PALETTE PRINCIPALE
├── Slate Gray (#5D6468)      → Graphiques, textes secondaires
├── Corporate Black (#1A1A1A) → Titres, valeurs clés
├── White (#FFFFFF)           → Fond, cartes

PALETTE SÉMANTIQUE (États)
├── Emerald (#059669)         → Positif, cible atteinte
├── Amber (#D97706)           → Attention, surveillance
├── Crimson (#DC2626)         → Négatif, action requise
├── Royal Blue (#2563EB)      → Informatif, neutre

PALETTE SECTEURS
├── Navy Blue (#1E3A5F)       → Office
├── Teal (#0891B2)            → Retail
├── Amber (#D97706)           → Industrial/Logistics
├── Purple (#7C3AED)          → Hospitality
├── Emerald (#059669)         → Residential
└── Slate Gray (#5D6468)      → Other
```

### 4.2 Hiérarchie Visuelle

```
┌─────────────────────────────────────────────────────────────────┐
│  ZONE 1 : HEADER (64px)                                         │
│  Logo + Titre + Sélecteur Date                                  │
├─────────────────────────────────────────────────────────────────┤
│  ZONE 2 : FILTRES (48px)                                        │
│  Slicers horizontaux                                            │
├─────────────────────────────────────────────────────────────────┤
│  ZONE 3 : KPIs HÉROS (100px)                                    │
│  6 cartes KPI principales                                       │
├─────────────────────────────────────────────────────────────────┤
│  ZONE 4 : VISUELS PRIMAIRES (280-300px)                         │
│  Graphiques principaux                                          │
├─────────────────────────────────────────────────────────────────┤
│  ZONE 5 : VISUELS SECONDAIRES (150px)                           │
│  Graphiques complémentaires (2-3 côte à côte)                   │
├─────────────────────────────────────────────────────────────────┤
│  ZONE 6 : INSIGHTS (40px)                                       │
│  Bandeau narratif contextuel                                    │
├─────────────────────────────────────────────────────────────────┤
│  ZONE 7 : DÉTAILS (variable)                                    │
│  Matrice détaillée avec scroll                                  │
├─────────────────────────────────────────────────────────────────┤
│  ZONE 8 : FOOTER (32px)                                         │
│  Date rafraîchissement + Source + Pagination                    │
└─────────────────────────────────────────────────────────────────┘
```

### 4.3 Design des Cartes KPI

```
┌───────────────────────────────────────────────────┐
│  ▲ +3.2% YoY                              📊      │  ← Tendance + Icône
│                                                   │
│              €2,400,000                           │  ← Valeur (32px Bold)
│                                                   │
│          Loyer Annuel (EUR)                       │  ← Label (12px Gray)
│  ─────────────────────────────────────────────── │  ← Accent (3px)
│  Budget: €2.32M | Écart: +3.4%                   │  ← Comparaison (10px)
└───────────────────────────────────────────────────┘

FORMATAGE CONDITIONNEL :
- Fond vert (#DCFCE7) si cible atteinte
- Fond ambre (#FEF3C7) si surveillance
- Fond rouge (#FEE2E2) si alerte
```

### 4.4 Règles d'Accessibilité

- **Contraste** : Minimum 4.5:1 pour texte normal, 3:1 pour grands titres
- **Taille police** : Minimum 11px pour données, 14px pour labels
- **Daltonisme** : Ne pas utiliser uniquement la couleur pour encoder l'information
- **Navigation clavier** : Tab order logique défini
- **Alt text** : Descriptions pour les visuels complexes

---

## 5. Framework de Data Storytelling

### 5.1 Structure Narrative

Chaque page doit suivre la structure **"Contexte → Insight → Action"** :

```
┌─────────────────────────────────────────────────────────────────┐
│                    ARC NARRATIF                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. CONTEXTE (KPIs)                                             │
│     "Voici notre situation actuelle..."                         │
│     Réponse aux questions : Quoi ? Combien ?                    │
│                                                                 │
│  2. INSIGHT (Graphiques + Patterns)                             │
│     "Ce qui est significatif, c'est que..."                     │
│     Réponse aux questions : Pourquoi ? Comment ?                │
│                                                                 │
│  3. ACTION (Bandeau + Alertes)                                  │
│     "En conséquence, il faut..."                                │
│     Réponse aux questions : Que faire ? Quand ?                 │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 5.2 Modèles de Phrases Narratives

#### Overview
```
"Le portefeuille génère €{TOTAL_RENT}M de loyers annuels sur {NB_LEASES} baux actifs,
avec un taux d'occupation de {OCCUPANCY}% et un WALT de {WALT} ans."
```

#### Lease Expiry
```
[SI WALT < 3 ans]
"⚠ ATTENTION : WALT de {WALT} ans inférieur au seuil de 3 ans.
{NB_EXPIRY} baux (€{RENT_EXPIRY}M) expirent dans les 12 prochains mois."

[SI WALT ≥ 3 ans]
"✓ STABLE : WALT de {WALT} ans conforme aux objectifs.
Le profil d'échéances est équilibré sur les 5 prochaines années."
```

#### Vacancy
```
[SI OCCUPATION < 90%]
"⚠ Le taux d'occupation de {OCCUPANCY}% est inférieur à l'objectif de 95%.
La vacance de {VACANT_AREA}m² représente un manque à gagner de €{POTENTIAL_RENT}/an.
Priorité : {TOP_VACANT_ASSETS}."

[SI OCCUPATION ≥ 95%]
"✓ EXCELLENT : Taux d'occupation de {OCCUPANCY}% supérieur à l'objectif."
```

#### Concentration
```
[SI HHI > 2500]
"⚠ CONCENTRATION ÉLEVÉE : HHI de {HHI} indique un risque.
Top 10 locataires = {TOP10}% du portfolio.
{NB_SINGLE_ASSET} locataires ont une dépendance mono-actif."

[SI HHI < 1500]
"✓ DIVERSIFIÉ : HHI de {HHI} indique une bonne diversification.
{NB_TENANTS} locataires répartis sur {NB_ASSETS} actifs."
```

### 5.3 Intégration dans Power BI

Les narratives peuvent être implémentées via :

1. **Mesures DAX textuelles** : `[Narrative_Overview]`, `[Narrative_Risk]`, etc.
2. **Visuels Card** avec formatage conditionnel
3. **Smart Narrative** (visuel Power BI natif) - si disponible
4. **Bandeau d'insight** fixe en bas des zones visuelles

---

## 6. KPIs et Mesures Critiques

### 6.1 Mesures Essentielles par Page

#### Page 1 - Overview
| Mesure | Table | Type | Importance |
|--------|-------|------|------------|
| `[Annual Rent (€/year)]` | Fact_Lease_Schedule | Agrégation | Critique |
| `[Rentable area (sqm)]` | Fact_Unit_Areas | Agrégation | Critique |
| `[Occupancy Rate (%)]` | Calculée | Ratio | Critique |
| `[Compound WALT]` | Ref_Calculations | Dispatch | Critique |
| `[Count Active Leases]` | Ref_Leases | Count | Important |

#### Page 2 - Lease Expiry
| Mesure | Table | Type | Importance |
|--------|-------|------|------------|
| `[Compound WALT]` | Ref_Calculations | Dispatch | Critique |
| `[Compound WALB]` | Ref_Calculations | Dispatch | Critique |
| `[Rent Expiring by Year]` | Fact_Lease_Schedule | Filtrée | Critique |
| `[Next Break Option Date]` | Fact_Lease_Options | Lookup | Important |
| `[Remaining Lease Term]` | Ref_Leases | Calculée | Important |

#### Page 3 - Vacancy
| Mesure | Table | Type | Importance |
|--------|-------|------|------------|
| `[Occupancy Rate (%)]` | Calculée | Ratio | Critique |
| `[Vacant Area (sqm)]` | Fact_Unit_Areas | Filtrée | Critique |
| `[Potential Rent Loss (€)]` | Calculée | Estimation | Important |
| `[Vacancy Duration]` | Fact_UnitsXrefLeases | Calculée | Important |

#### Page 4 - Rental Income
| Mesure | Table | Type | Importance |
|--------|-------|------|------------|
| `[Annual Rent (€/year)]` | Fact_Lease_Schedule | Agrégation | Critique |
| `[Annual Rent (€/sqm/year)]` | Calculée | Ratio | Critique |
| `[Annual Service Charges (€)]` | Fact_Lease_Schedule | Filtrée | Important |
| `[Count Upcoming Indexations]` | Fact_Lease_Schedule | Count | Important |

#### Page 5 - Concentration
| Mesure | Table | Type | Importance |
|--------|-------|------|------------|
| `[Top 1 Tenant %]` | Calculée | Ranking | Critique |
| `[Top 10 Tenants %]` | Calculée | Ranking | Critique |
| `[HHI Concentration]` | Calculée | Index | Critique |
| `[Tenant Security Coverage]` | Calculée | Ratio | Important |
| `[Tenant Risk Level]` | Calculée | Catégorie | Important |

### 6.2 Mesures Contextuelles (Helpers)

Ces mesures servent de base aux calculs principaux :

| Mesure | Rôle |
|--------|------|
| `[_ctx_Date]` | Date sélectionnée ou TODAY |
| `[_ctx_ItemId]` | ItemId du contexte courant |
| `[_ctx_Prop_Lease_Seq]` | Code bail du contexte |
| `[_ctx_IsVacancy]` | Flag vacance |
| `[Is_Selected_lease_measure]` | Filtre baux actifs à la date |

---

## 7. Formatage Conditionnel et Seuils

### 7.1 Table des Seuils Standards

| Métrique | Vert | Ambre | Rouge |
|----------|------|-------|-------|
| **Occupation** | ≥95% | 90-95% | <90% |
| **WALT** | ≥5 ans | 3-5 ans | <3 ans |
| **WALB** | ≥3 ans | 2-3 ans | <2 ans |
| **Top 1 Locataire** | <10% | 10-15% | ≥15% |
| **Top 10 Locataires** | <50% | 50-60% | ≥60% |
| **HHI** | <1500 | 1500-2500 | ≥2500 |
| **Couverture Sécurité** | ≥6 mois | 3-6 mois | <3 mois |
| **PSM vs Marché** | ≥ Marché | -5% à Marché | < -5% |

### 7.2 Règles de Formatage Visuel

#### Cartes KPI
```json
{
  "background": {
    "green": "#DCFCE7",
    "amber": "#FEF3C7",
    "red": "#FEE2E2"
  },
  "text": {
    "green": "#059669",
    "amber": "#D97706",
    "red": "#DC2626"
  },
  "border": {
    "green": "3px solid #059669",
    "amber": "3px solid #D97706",
    "red": "3px solid #DC2626"
  }
}
```

#### Barres de Graphique
```
Gradient par rang :
Rang 1 : #1E3A5F (Navy foncé)
Rang 2 : #1E40AF (Navy)
Rang 3 : #2563EB (Royal Blue)
Rang 4 : #3B82F6 (Medium Blue)
Rang 5+ : #5D6468 (Slate Gray)
```

#### Cellules de Matrice
```
Valeur > Seuil Haut : Background #DCFCE7, Font Bold
Valeur dans Zone : Background transparent
Valeur < Seuil Bas : Background #FEE2E2, Font Bold
```

---

## 8. Recommandations pour les Analystes

### 8.1 Checklist de Préparation des Données

Avant de construire/modifier le rapport, vérifiez :

- [ ] **Complétude des données** : Pas de valeurs NULL sur les clés primaires
- [ ] **Cohérence des dates** : Dates de début ≤ Dates de fin
- [ ] **Taux de change** : Toutes les devises ont un taux FX
- [ ] **Surfaces** : Pas de surfaces négatives ou aberrantes
- [ ] **Loyers** : Pas de loyers négatifs (sauf franchise)
- [ ] **Relations** : Intégrité référentielle respectée

### 8.2 Workflow de Validation

```
1. Exécuter ETL_Quality_Checks
   └── Vérifier que tous les checks sont "OK"

2. Exécuter Data_Quality_Check.dax
   └── Valider les comptages et valeurs clés

3. Comparer avec période précédente
   └── Détecter les variations anormales

4. Vérifier les mesures dispatcher
   └── _Schedule_measures retourne les bonnes valeurs par Index

5. Tester les filtres
   └── Sélection par date, actif, entité fonctionne
```

### 8.3 Bonnes Pratiques de Développement

#### Organisation des Mesures
```
Display Folders recommandés :
├── 01. Core Metrics
│   ├── Area
│   ├── Rent
│   └── Occupancy
├── 02. Lease Analysis
│   ├── WALT/WALB
│   ├── Expiry
│   └── Options
├── 03. Risk Metrics
│   ├── Concentration
│   └── Security
├── 04. Indexation
├── 05. Context Helpers (masqué)
└── 06. Narratives
```

#### Conventions de Nommage
```
Mesures publiques : Pas de préfixe, description claire
  → "Annual Rent (€/year)"
  → "Occupancy Rate (%)"

Mesures internes : Préfixe "_"
  → "_ctx_Date"
  → "_Schedule_measures"

Mesures de référence : Préfixe "M_"
  → "M_Asset_Code"

Colonnes calculées : Préfixe "Calc_" ou nom descriptif
  → "Calc_Remaining_Days"
  → "FX_Rate" (si évident)
```

### 8.4 Optimisation Performance

#### À Éviter
- Tables calculées avec mesures complexes (crash mémoire)
- CALCULATE imbriqués multiples sans nécessité
- FILTER sur grandes tables sans pré-filtrage
- Colonnes calculées sur tables de faits volumineuses

#### À Privilégier
- Variables (VAR) pour stocker calculs intermédiaires
- SUMMARIZE avant ADDCOLUMNS
- Filtres pushdown via relations
- Mesures évaluées à la demande vs colonnes pré-calculées

---

## 9. Checklist de Validation

### 9.1 Validation Fonctionnelle

| Test | Critère | Status |
|------|---------|--------|
| **KPIs** | Toutes les cartes affichent des valeurs | ☐ |
| **Filtres** | Sélecteur date fonctionne | ☐ |
| **Filtres** | Slicers filtrent correctement | ☐ |
| **Cross-filter** | Clic sur graphique filtre autres visuels | ☐ |
| **Drill-through** | Navigation détail fonctionne | ☐ |
| **Tooltips** | Info-bulles enrichies s'affichent | ☐ |
| **Export** | Export Excel génère données correctes | ☐ |
| **Mobile** | Layout mobile lisible | ☐ |

### 9.2 Validation Métier

| Test | Critère | Status |
|------|---------|--------|
| **Loyer Total** | Correspond au référentiel comptable | ☐ |
| **Surface** | Correspond aux données cadastrales | ☐ |
| **WALT** | Cohérent avec calcul manuel sur échantillon | ☐ |
| **Occupation** | Cohérent avec suivi asset manager | ☐ |
| **Top Locataires** | Liste correcte et rang correct | ☐ |
| **Indexations** | Dates cohérentes avec baux | ☐ |

### 9.3 Validation Technique

| Test | Critère | Status |
|------|---------|--------|
| **Performance** | Chargement < 5 secondes | ☐ |
| **Erreurs DAX** | Pas d'erreurs dans les mesures | ☐ |
| **Refresh** | Rafraîchissement sans erreur | ☐ |
| **Slicers Sync** | Groupes de slicers synchronisés | ☐ |
| **Bookmarks** | Bookmarks fonctionnent | ☐ |
| **Accessibilité** | Contraste et navigation OK | ☐ |

---

## 10. Annexes

### 10.1 Glossaire

| Terme | Définition |
|-------|------------|
| **WALT** | Weighted Average Lease Term - Durée moyenne pondérée des baux jusqu'à l'échéance |
| **WALB** | Weighted Average Lease to Break - Durée moyenne pondérée jusqu'à l'option de break |
| **PSM** | Per Square Meter - Prix au mètre carré |
| **HHI** | Herfindahl-Hirschman Index - Indice de concentration (somme des parts² × 10000) |
| **ERV** | Estimated Rental Value - Valeur locative estimée de marché |
| **GLA** | Gross Leasable Area - Surface locative brute |
| **NOI** | Net Operating Income - Revenu net d'exploitation |
| **EPRA** | European Public Real Estate Association |
| **INREV** | European Association for Investors in Non-Listed Real Estate Vehicles |

### 10.2 Références Documentaires

| Document | Localisation | Contenu |
|----------|--------------|---------|
| REGLES_METIER.md | `docs/business-rules/` | Règles de calcul métier |
| DAX_REFERENCE.md | `docs/dax/` | Référence mesures DAX |
| DATA_DICTIONARY.md | `docs/data-dictionary/` | Dictionnaire données |
| POWER_QUERY.md | `docs/etl/` | Documentation ETL |
| ERROR_MONITORING.md | `docs/quality/` | Contrôles qualité |

### 10.3 Dépendances des Mesures

```
[Annual Rent (€/year)]
├── Fact_Lease_Schedule[Annual_Amount_cur]
├── Fact_Lease_Schedule[FX_Rate]
└── [Is_Selected_lease_measure]
    └── Fact_UnitsXrefLeases[Unit_Start_Date/End_Date]

[Compound WALT]
├── [Annual Rent (€/year)]
├── [Remaining Lease Term (years)]
│   └── Ref_Leases[Lease_End_Date]
└── [Is_Selected_lease_measure]

[HHI Concentration]
├── [Annual Rent (€/year)]
├── SUMMARIZE(Ref_Leases[Lease Name])
└── [Is_Selected_lease_measure]
```

### 10.4 Contact et Support

Pour toute question sur ce guide ou le rapport :

- **Projet** : Tenancy Schedule (État Locatif)
- **Client** : Real Estate
- **Intégrateur** : ACS DataSolutions
- **Documentation** : `docs/` dans le repository

---

*Document créé le 15 janvier 2026*
*Version 1.0*
*Auteur : Claude AI Assistant pour ACS DataSolutions*
