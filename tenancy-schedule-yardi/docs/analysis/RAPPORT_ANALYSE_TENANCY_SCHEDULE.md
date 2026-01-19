# RAPPORT D'ANALYSE TECHNIQUE - État Locatif (Tenancy Schedule)

> Version Française | **[English Version](ANALYSIS_REPORT_TENANCY_SCHEDULE.md)**

**Projet :** Power BI État Locatif
**Version :** 2.0
**Date :** 15 janvier 2026
**Auteur :** Senior Data Engineer

---

## Table des Matières

1. [Résumé Exécutif](#1-résumé-exécutif)
2. [Vue d'Ensemble du Projet](#2-vue-densemble-du-projet)
3. [Architecture du Modèle de Données](#3-architecture-du-modèle-de-données)
4. [Pipeline ETL Power Query](#4-pipeline-etl-power-query)
5. [Analyse des Mesures DAX](#5-analyse-des-mesures-dax)
6. [Points Forts et Réalisations](#6-points-forts-et-réalisations)
7. [Points d'Amélioration](#7-points-damélioration)
8. [Indicateurs de Qualité](#8-indicateurs-de-qualité)
9. [Glossaire Métier](#9-glossaire-métier)
10. [Références Techniques](#10-références-techniques)

---

## 1. Résumé Exécutif

### 1.1 Description du Projet

Ce projet Power BI implémente un **État Locatif (Tenancy Schedule)** complet pour la gestion et l'analyse des baux commerciaux immobiliers. La solution transforme les données du système de gestion immobilière **Yardi** en tableaux de bord analytiques couvrant :

- **4 pays** : France, Allemagne, Luxembourg, Espagne
- **Multi-devises** : EUR (base), GBP, CHF, USD avec conversion dynamique
- **~22 tables** dans le modèle sémantique
- **77 mesures DAX** pour les KPIs métier
- **89 requêtes Power Query** dans le pipeline ETL

### 1.2 Statistiques Clés

| Métrique | Valeur |
|----------|--------|
| Tables de dimension (Ref_*) | 6 |
| Tables de faits (Fact_*) | 15 |
| Tables support | 1 |
| Mesures DAX | 77 |
| Colonnes calculées DAX | ~25 |
| Requêtes Power Query | 89 |
| Relations | 6 |
| Contrôles qualité ETL | 8 |

### 1.3 Évaluation Globale

| Aspect | Note | Commentaire |
|--------|------|-------------|
| Architecture ETL | ⭐⭐⭐⭐⭐ | Pipeline structuré en 4 couches (Staging → Transform → Load → Error) |
| Modèle de données | ⭐⭐⭐⭐ | Schéma étoile bien conçu avec quelques optimisations possibles |
| Mesures DAX | ⭐⭐⭐⭐ | Pattern dispatcher efficace, documentation améliorée |
| Documentation | ⭐⭐⭐⭐⭐ | Bilingue, complète (ETL, DAX, règles métier, qualité) |
| Qualité des données | ⭐⭐⭐⭐ | 8 contrôles automatisés + validation DAX |
| Maintenabilité | ⭐⭐⭐⭐ | Tables de paramètres centralisées, commentaires détaillés |

---

## 2. Vue d'Ensemble du Projet

### 2.1 Contexte Métier

L'État Locatif est un outil essentiel pour les gestionnaires d'actifs immobiliers commerciaux. Il permet de :

- **Suivre les baux** : locataires, durées, options, amendements
- **Analyser les revenus** : loyers, charges, franchises, paliers
- **Gérer les risques** : WALT, WALB, vacance, indexation
- **Piloter le portefeuille** : multi-pays, multi-devises, multi-entités

### 2.2 Sources de Données

```
┌─────────────────────────────────────────────────────────────────┐
│  YARDI (Property Management System)                             │
│  ├── Propriétés commerciales (stg_CommProperties)               │
│  ├── Baux (stg_CommLeases)                                      │
│  ├── Échéanciers de charges (stg_CommChargeSchedules)           │
│  ├── Unités locatives (stg_CommUnits)                           │
│  ├── Options de bail (stg_CommOptions)                          │
│  ├── Taux de change (stg_IntCurrencyExchangeRates)              │
│  ├── Garanties bancaires (stg_CommBankGuarantees)               │
│  ├── Dépôts de garantie (stg_EuroCommLeaseDeposits)             │
│  └── Indices CPI (stg_CommCPIIndexDetails)                      │
└─────────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────────┐
│  Microsoft Fabric Dataflow                                      │
│  Workspace: "Tenancy Schedule Real Estate"                              │
│  Actualisation: Quotidienne                                     │
└─────────────────────────────────────────────────────────────────┘
```

### 2.3 Périmètre Fonctionnel

| Domaine | Fonctionnalités |
|---------|-----------------|
| **Baux** | Suivi des contrats, amendements, types (commercial, résidentiel), natures (3-6-9, ferme) |
| **Loyers** | Loyers bruts/nets, charges locatives, parking, conversion devises |
| **Indexation** | Indices ILC, ILAT, ICC, méthodes (relatif, base, fixe), prochaines révisions |
| **Options** | Breaks, renouvellements, préavis, pénalités |
| **Vacance** | Détection automatique, calcul WALT/WALB |
| **Garanties** | Dépôts, cautions bancaires, dates d'expiration |
| **Franchises** | Périodes de gratuité (jusqu'à 9 périodes par bail) |
| **Paliers** | Loyers progressifs (jusqu'à 9 paliers par bail) |

---

## 3. Architecture du Modèle de Données

### 3.1 Schéma Relationnel

```
                    ┌──────────────────────┐
                    │  Ref_Legal_Entities  │
                    │  ├─ Legal entity Code│ (PK)
                    │  ├─ Legal entity     │
                    │  └─ Fund             │
                    └──────────┬───────────┘
                               │ (1)
                               ▼ (*)
                    ┌──────────────────────┐
                    │     Ref_Assets       │
                    │  ├─ Asset Code       │ (PK)
                    │  ├─ Legal entity Code│ (FK)
                    │  ├─ Country          │
                    │  ├─ Valuator         │
                    │  └─ ...12 colonnes   │
                    └──────────┬───────────┘
                               │ (1)
              ┌────────────────┴────────────────┐
              ▼ (*)                             ▼ (*)
┌──────────────────────┐            ┌──────────────────────┐
│     Ref_Units        │            │  Fact_Unit_BuiltAreas│
│  ├─ Prop_Unit_Code   │ (PK)       │  ├─ Property_Code    │
│  ├─ Asset Code       │ (FK)       │  └─ Built Area       │
│  └─ Unit Rental_Type │            └──────────────────────┘
└──────────┬───────────┘
           │ (1)
           ▼ (*)
┌──────────────────────┐
│     Ref_Leases       │
│  ├─ ItemId           │ (PK)
│  ├─ Prop_Unit_Code   │ (FK)
│  ├─ Prop_Lease_Seq   │
│  └─ ...31 colonnes   │ (8 calculées DAX)
└──────────┬───────────┘
           │ (1)
           ├──────────────────┬──────────────────┐
           ▼ (*)              ▼ (*)              ▼ (*)
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│Fact_Lease_Schedule│  │ Fact_Free_Rents │  │Fact_Lease_Options│
│ ├─ ItemId (FK)   │  │ ├─ ItemId (FK)  │  │├─ Prop_Lease_Seq │
│ ├─ FX_Rate (calc)│  │ └─ Montants     │  │└─ Option dates   │
│ └─ 28 colonnes   │  └─────────────────┘  └──────────────────┘
└──────────────────┘
        ↕ (bidirectionnel)
```

### 3.2 Inventaire des Tables

#### Tables de Dimension (Ref_*)

| Table | Colonnes | Mesures | Type | Description |
|-------|----------|---------|------|-------------|
| **Ref_Assets** | 12 | 0 | Source | Actifs immobiliers avec entité juridique et pays |
| **Ref_Legal_Entities** | 3 | 0 | Source | Entités juridiques et fonds |
| **Ref_Leases** | 31 | 0 | Calculée | Baux avec 8 colonnes calculées DAX |
| **Ref_Units** | 5 | 0 | Source | Unités locatives |
| **Ref_Valuators** | 1 | 0 | Source | Évaluateurs d'actifs |
| **Ref_Calculations** | 2 | 77 | Source | Table pivot pour le dispatcher de mesures |

#### Tables de Faits (Fact_*)

| Table | Colonnes | Type | Description |
|-------|----------|------|-------------|
| **Fact_Lease_Schedule** | 28 | Calculée | Échéanciers avec calcul FX_Rate dynamique |
| **Fact_Free_Rents** | 15 | Source | Périodes de franchise |
| **Fact_Free_Rents_Measures** | 1 | Source | Helper pour dispatcher franchises |
| **Fact_Step_Rents_Measures** | 1 | Source | Helper pour dispatcher paliers |
| **Fact_Unit_Areas** | 5 | Source | Surfaces contractuelles par période |
| **Fact_Unit_BuiltAreas** | 8 | Source | Surfaces construites |
| **Fact_Parking_rented** | 11 | Calculée | Parkings loués agrégés |
| **Fact_Unit_Move_out** | 4 | Source | Événements de sortie |
| **Fact_Lease_Options** | 11 | Source | Options de bail (break, renouvellement) |
| **Fact_FX_rates** | 6 | Source | Taux de change par devise et date |
| **Fact_Security_Deposit** | 4 | Source | Dépôts de garantie |
| **Fact_Deposit_Charges** | 12 | Calculée | Détail des charges de dépôt |
| **Fact_BankGuarantees** | 6 | Source | Garanties bancaires |
| **Fact_Calendar** | 3 | Calculée | Dimension temporelle |
| **Fact_UnitsXrefLeases** | 13 | Calculée | Table de jonction unités-baux |

### 3.3 Relations Définies

| De | Vers | Type | Cardinalité | Cross-filter |
|----|------|------|-------------|--------------|
| Ref_Assets | Ref_Legal_Entities | Legal entity Code | M:1 | Single |
| Ref_Units | Ref_Assets | Asset Code | M:1 | Single |
| Ref_Leases | Ref_Units | Prop_Unit_Code | M:1 | Single |
| Fact_Lease_Schedule | Ref_Leases | ItemId | M:1 | **Both** |
| Fact_Free_Rents | Ref_Leases | ItemId | M:1 | Single |
| Fact_Unit_BuiltAreas | Ref_Assets | Property_Code | M:1 | Single |

**Note importante :** `Fact_Calendar` n'a AUCUNE relation directe. Le filtrage temporel utilise des patterns TREATAS ou FILTER dans les mesures DAX.

---

## 4. Pipeline ETL Power Query

### 4.1 Architecture en Couches

```
┌─────────────────────────────────────────────────────────────────────────┐
│ COUCHE PARAMÈTRES (7 éléments)                                         │
│ ├── Configuration: p_test_mode_asset_code, p_asset_code_for_test       │
│ ├── Lookups: Param_Property_Mappings, Param_Unit_Rental_Type_Mappings  │
│ ├── Filtres: Param_Parking_Covered_Codes                               │
│ └── Fonctions: fx_Extract_TypeErrors                                   │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ COUCHE STAGING (19 requêtes) - Extraction brute depuis Yardi           │
│ ├── Propriétés: stg_CommProperties, stg_CommPropAttributes             │
│ ├── Baux: stg_CommLeases, stg_Lease_Types                              │
│ ├── Charges: stg_CommChargeSchedules, stg_CommonChargeCodes            │
│ ├── Unités: stg_CommUnits, stg_CommUnitXrefs, stg_CommSQFTs            │
│ ├── Options: stg_CommOptions                                           │
│ ├── Finance: stg_IntCurrencyExchangeRates, stg_CommBankGuarantees      │
│ ├── Dépôts: stg_EuroCommLeaseDeposits, stg_CommLeaseDep_report         │
│ ├── Indices: stg_CommCPIIndexDetails                                   │
│ └── Référentiels: stg_countries_codes, stg_Valuators, stg_ICG          │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ COUCHE TRANSFORMATION (55 requêtes) - Logique métier                   │
│                                                                         │
│ Fondations (5):                                                         │
│   trf_Asset_List, trf_Assets, trf_Units, trf_Units_enhanced,           │
│   trf_Entities                                                          │
│                                                                         │
│ Baux (6):                                                               │
│   trf_Leases, trf_Lease_Vacancy_attributes,                            │
│   trf_Asset_Vacancy_attributes, trf_UnitsXrefLeases,                   │
│   trf_UnitsXrefLeases_enhanced, trf_UnitsXrefLeases_vacancy            │
│                                                                         │
│ Charges - Pipeline complet (20+):                                       │
│   trf_ChargeSchedule → trf_ChargeCodes →                               │
│   trf_ChargeSchedule_Charges → trf_Charges_All_Units →                 │
│   trf_Charges_with_areas_amounts → trf_ChargeSchedule_Currency →       │
│   trf_Charges_with_Amount_local_cur → trf_RentCharges_Data             │
│                                                                         │
│ Spécialisées (10+):                                                     │
│   trf_FX_rates, trf_Options, trf_Security_Deposit,                     │
│   trf_BankGuarantees, trf_Parking_rented, trf_Free_Rents_local_cur,    │
│   trf_CPIIndexDetails, trf_ChargeSchedule_Indexation                   │
│                                                                         │
│ Exports (10+):                                                          │
│   trf_SQFTs, trf_SQFTs_BuildArea, trf_RentCharges_*,                   │
│   trf_Deposit_Charges, trf_Evaluator_list                              │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ COUCHE CONTRÔLE QUALITÉ (3 requêtes)                                   │
│ ├── ETL_Quality_Checks: 8 validations automatisées                     │
│ ├── Error_Summary: Détection des erreurs de type                       │
│ └── Error_Table_names: Métadonnées des tables avec erreurs             │
└─────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Statistiques du Pipeline

| Métrique | Valeur |
|----------|--------|
| Total requêtes | 89 |
| Étapes de transformation | 500+ |
| Opérations Table.NestedJoin | 48 |
| Opérations Table.ExpandTableColumn | 42 |
| Opérations Table.Group | 16 |
| Opérations Table.SelectRows | 51 |
| Opérations Table.AddColumn | 77 |

### 4.3 Tables de Paramètres

| Paramètre | Format | Usage |
|-----------|--------|-------|
| `Param_Property_Mappings` | [New_Code, Old_Code] | Standardisation des codes propriétés (22 mappings) |
| `Param_Unit_Rental_Type_Mappings` | [Old_Value, New_Value] | Normalisation des types (Retail c → Retail) |
| `Param_Parking_Covered_Codes` | [Charge_Code] | Codes français pour parking couvert (11 codes) |

### 4.4 Contrôles Qualité ETL

| # | Catégorie | Contrôle | Table | Seuil | Statut si échec |
|---|-----------|----------|-------|-------|-----------------|
| 1 | DUPLICATES | ItemId en double | trf_Leases | = 0 | ERROR |
| 2 | DATE CONSISTENCY | Date début > fin bail | trf_Leases | = 0 | ERROR |
| 3 | DATE CONSISTENCY | Date début > fin charge | trf_ChargeSchedule_Final | = 0 | ERROR |
| 4 | CURRENCY | Taux de change manquants | trf_FX_rates | = 0 | ERROR |
| 5 | NULL VALUES | ItemId null | trf_Leases | = 0 | ERROR |
| 6 | NULL VALUES | Lease Code null | trf_Leases | = 0 | ERROR |
| 7 | ORPHAN RECORDS | Charges sans bail | trf_ChargeSchedule_Final | = 0 | WARNING |
| 8 | ROW COUNTS | Table baux non vide | trf_Leases | > 0 | ERROR |

---

## 5. Analyse des Mesures DAX

### 5.1 Architecture Dispatcher

Le modèle utilise un **pattern dispatcher** centralisé dans `Ref_Calculations` avec la mesure `_Schedule_measures` qui route vers 45+ mesures spécialisées basées sur l'Index :

```dax
_Schedule_measures =
VAR _Dim_Id = SELECTEDVALUE(Ref_Calculations[Index])
RETURN SWITCH(
    _Dim_Id,
    // Surface & Parking
    2, [Rentable area (sqm)],
    3, [Nb Parking (u)],
    53, [Built Area (sqm)],

    // Loyers mensuels
    4, [Rent (€/month)],
    5, [Rent (€/sqm/month)],
    ...

    // Loyers annuels
    10, [Annual Rent (€/year)],
    11, [Annual Rent (€/sqm/year)],
    ...

    // Indexation
    22, [CPI Index],
    23, [Last Index Value],
    ...

    // Options
    31, [Next Break Option Date],
    ...

    // WALT/WALB
    39, [Compound WALB],
    40, [Compound WALT],
    ...

    BLANK()
)
```

### 5.2 Inventaire des Mesures par Catégorie

#### Mesures de Contexte (_ctx_*)

| Mesure | Retourne | Usage |
|--------|----------|-------|
| `_ctx_Date` | Date sélectionnée ou TODAY | Filtrage temporel |
| `_ctx_ItemId` | ItemId en contexte | Identification bail |
| `_ctx_Prop_Lease_Seq` | Code Prop_Lease_Seq | Clé de bail |
| `_ctx_Prop_Unit_Code` | Code unité | Identification lot |
| `_ctx_Lease_Code` | Code bail | Référence contrat |
| `_ctx_IsVacancy` | Boolean | Détection vacance |

#### Mesures de Surface

| Index | Mesure | Description |
|-------|--------|-------------|
| 2 | `Rentable area (sqm)` | Surface locative contractuelle |
| 3 | `Nb Parking (u)` | Nombre de parkings (planifiés + futurs) |
| 53 | `Built Area (sqm)` | Surface construite |

#### Mesures de Loyers (Mensuels/Annuels)

| Index | Mesure | Description |
|-------|--------|-------------|
| 4-9 | Loyers mensuels | Rent, Service Charges, Rental Income (€/mois, €/m²/mois) |
| 10-15 | Loyers annuels | Annual Rent, Service Charges, Gross Rent (€/an, €/m²/an) |

#### Mesures d'Indexation

| Index | Mesure | Description |
|-------|--------|-------------|
| 22 | `CPI Index` | Code de l'indice actuel |
| 23 | `Last Index Value` | Valeur précédente de l'indice |
| 24-25 | `Rent before last indexation` | Loyer avant révision (mois/an) |
| 26 | `Last indexation date` | Date dernière indexation |
| 27-28 | `Last rent increase` | Augmentation dernière révision |
| 29 | `Next Indexation date` | Prochaine date d'indexation |
| 30 | `Next Indexation month` | Mois de prochaine indexation |
| 47 | `Index Method` | Méthode (Relative, Base, Fixed) |
| 50 | `CPI Index Name` | Nom (ILC, ILAT, ICC) |

#### Mesures d'Options

| Index | Mesure | Description |
|-------|--------|-------------|
| 31 | `Next Break Option Date` | Prochaine date de break |
| 32 | `Remaining duration until break` | Jours jusqu'au break |
| 33 | `Remaining duration until end` | Jours jusqu'à la fin |
| 34-38 | Options diverses | Type, Initiateur, Renouvellement, Préavis, Expiration |

#### Mesures WALT/WALB

| Index | Mesure | Formule |
|-------|--------|---------|
| 39 | `Compound WALB` | (Jours restants jusqu'au break / 360) × (Loyer bail / Loyer total) |
| 40 | `Compound WALT` | (Jours restants jusqu'à la fin / 360) × (Loyer bail / Loyer total) |

#### Mesures de Garanties

| Index | Mesure | Description |
|-------|--------|-------------|
| 41 | `Deposit amount (€)` | Dépôt de garantie en EUR |
| 42 | `Bank guarantee (€)` | Montant garantie bancaire |
| 43 | `Bank guarantee Expiration date` | Date expiration garantie |
| 44 | `Issuing Bank` | Banque émettrice |

### 5.3 Colonnes Calculées Critiques

#### Ref_Leases (8 colonnes DAX)

| Colonne | Complexité | Description |
|---------|------------|-------------|
| `Lease_Start_Date` | Moyenne | Date début originale vs renouvellement |
| `Lease_Term` | Moyenne | Durée formatée avec gestion "Tacit renewal" |
| `Next Break Option Date` | Élevée | Lookup dans Fact_Lease_Options |
| `Country` | Faible | Lookup depuis Ref_Assets |
| `Legal entity` | Faible | Lookup entité juridique |
| `Legal entity Code` | Faible | Lookup code entité |
| `Asset_*` | Faible | Lookups multiples attributs actif |

#### Fact_Lease_Schedule (3 colonnes DAX)

| Colonne | Complexité | Description |
|---------|------------|-------------|
| `FX_Rate` | **Élevée** | Conversion devise avec logique de fallback |
| `Amendment_type` | Faible | Lookup type d'amendement |
| `Invalid_Schedule_Dates` | Faible | Flag dates invalides (Start > End) |

### 5.4 Mesure de Sélection `Is_Selected_lease_measure`

Cette mesure complexe (~130 lignes) détermine si un bail est actif à une date donnée :

```dax
// Logique simplifiée
1. Filtrer Fact_UnitsXrefLeases par période active
2. Exclure les baux avec move-out
3. Exclure les unités avec move-out
4. Sélectionner l'amendement le plus récent (MaxAmendSeq)
5. Gérer les cas spéciaux : parkings, vacance, cession
```

---

## 6. Points Forts et Réalisations

### 6.1 Architecture ETL Exemplaire

✅ **Pipeline structuré en 4 couches** clairement séparées (Parameters → Staging → Transform → Error Check)

✅ **Nommage cohérent** avec préfixes standardisés :
- `stg_*` : Staging
- `trf_*` : Transform
- `Ref_*` : Dimension
- `Fact_*` : Fait
- `p_*` / `Param_*` : Paramètres
- `fx_*` : Fonctions

✅ **Tables de paramètres centralisées** pour les mappings (propriétés, types, codes parking)

✅ **Commentaires détaillés** dans chaque requête Power Query avec :
- En-tête standardisé (Purpose, Output, Dependencies)
- Commentaires pas-à-pas en anglais

### 6.2 Modèle de Données Robuste

✅ **Schéma étoile** bien conçu avec séparation claire dimensions/faits

✅ **Pattern dispatcher** efficace permettant une mesure unique pour les rapports

✅ **Tables de jonction** (Fact_UnitsXrefLeases) pour relations complexes

✅ **Gestion multi-devises** avec table Fact_FX_rates et calcul FX_Rate dynamique

### 6.3 Qualité et Documentation

✅ **8 contrôles qualité automatisés** dans le pipeline ETL

✅ **Documentation bilingue complète** :
- Règles métier (FR/EN)
- Documentation Power Query (FR/EN)
- Référence DAX (FR/EN)
- Dictionnaire de données (FR/EN)
- Surveillance des erreurs (FR/EN)

✅ **Requête DAX de validation** post-refresh (Data_Quality_Check.dax)

### 6.4 Fonctionnalités Métier Avancées

✅ **Gestion des amendements** avec séquençage et sélection du plus récent

✅ **Reconduction tacite** (France) intégrée dans le calcul de durée

✅ **Jusqu'à 9 périodes** de franchise et paliers de loyer

✅ **WALT/WALB composés** pondérés par les loyers

✅ **Indexation multi-indices** (ILC, ILAT, ICC) avec méthodes diverses

---

## 7. Points d'Amélioration

### 7.1 Améliorations Structurelles Réalisées ✅

| Amélioration | Statut | Description |
|--------------|--------|-------------|
| Suppression code de test | ✅ Fait | Mesures `*_Test` supprimées |
| Tables de mappings | ✅ Fait | Param_Property_Mappings créée |
| Documentation règles | ✅ Fait | BUSINESS_RULES.md / REGLES_METIER.md |
| Contrôles qualité ETL | ✅ Fait | ETL_Quality_Checks avec 8 contrôles |
| Documentation ETL | ✅ Fait | POWER_QUERY.md / POWER_QUERY_FR.md |

### 7.2 Améliorations Futures Recommandées

#### Priorité Haute

| Recommandation | Impact | Effort |
|----------------|--------|--------|
| **Tests de non-régression** : Comparaison automatique des totaux après refresh | Élevé | Moyen |
| **Alertes sur contrôles qualité** : Notification si ETL_Quality_Checks échoue | Élevé | Faible |
| **Validation Fact_Calendar** : Ajouter dates manquantes si gaps détectés | Moyen | Faible |

#### Priorité Moyenne

| Recommandation | Impact | Effort |
|----------------|--------|--------|
| **Cache des tables intermédiaires** : Ajouter Table.Buffer() stratégique | Moyen | Moyen |
| **Partitionnement temporel** : Séparer données historiques/courantes | Moyen | Élevé |
| **Audit trail** : Logger les modifications de paramètres | Faible | Moyen |

### 7.3 Requêtes Inexistantes dans la Documentation

Lors de l'analyse, les requêtes suivantes référencées dans la documentation n'existent pas :

| Requête documentée | Équivalent actuel |
|--------------------|-------------------|
| `trf_ChargeSchedule_Final` | `trf_Charges_All_Units_with_period_area` ou `trf_Charges_Combine` |
| `trf_Charges_perUnit` | `trf_Charges_All_Units` |

**Action :** Mettre à jour la documentation pour référencer les noms corrects.

---

## 8. Indicateurs de Qualité

### 8.1 Métriques de Complexité

| Métrique | Valeur | Seuil | Statut |
|----------|--------|-------|--------|
| Lignes max par mesure DAX | ~130 | < 150 | ✅ OK |
| Colonnes calculées DAX | ~25 | < 30 | ✅ OK |
| Profondeur dépendances ETL | 4 niveaux | < 5 | ✅ OK |
| Tables avec erreurs | Variable | = 0 | ⚠️ À surveiller |

### 8.2 Couverture des Contrôles

| Domaine | Contrôles | Couverture |
|---------|-----------|------------|
| Intégrité des clés | 3 (duplicates, nulls) | ✅ Complète |
| Cohérence des dates | 2 (start/end) | ✅ Complète |
| Intégrité référentielle | 1 (orphan charges) | ⚠️ Partielle |
| Devises | 1 (FX rates) | ✅ Complète |
| Volume | 1 (empty tables) | ⚠️ Basique |

### 8.3 Bonnes Pratiques Observées

| Pratique | Implémentation | Note |
|----------|----------------|------|
| Nommage cohérent | Préfixes standardisés | ⭐⭐⭐⭐⭐ |
| Documentation code | Commentaires bilingues | ⭐⭐⭐⭐⭐ |
| Séparation des couches | 4 couches ETL | ⭐⭐⭐⭐⭐ |
| Paramétrage | Tables Param_* | ⭐⭐⭐⭐⭐ |
| Gestion erreurs | ETL_Quality_Checks | ⭐⭐⭐⭐ |
| Tests automatisés | DAX query de validation | ⭐⭐⭐ |

---

## 9. Glossaire Métier

| Terme | Description |
|-------|-------------|
| **État Locatif** | Tableau récapitulatif des baux d'un portefeuille immobilier |
| **ItemId** | Identifiant unique combinant Asset_Lease_Unit |
| **Prop_Lease_Seq_Code** | Code propriété + bail + séquence d'amendement |
| **WALT** | Weighted Average Lease Term - Durée moyenne pondérée des baux |
| **WALB** | Weighted Average Lease to Break - Durée jusqu'à prochaine option de sortie |
| **Tacit Renewal** | Reconduction tacite - Prolongation automatique du bail (France) |
| **CPI Index** | Indice des Prix à la Consommation pour l'indexation |
| **ILC** | Indice des Loyers Commerciaux (France) |
| **ILAT** | Indice des Loyers des Activités Tertiaires (France) |
| **ICC** | Indice du Coût de la Construction (France) |
| **Break Option** | Option de résiliation anticipée du bail |
| **Amendment** | Avenant au contrat de bail |
| **FX Rate** | Taux de change pour conversion en EUR |

---

## 10. Références Techniques

### 10.1 Structure des Fichiers

```
Tenancy Schedule.SemanticModel/
├── definition/
│   ├── model.tmdl              # Configuration + query groups (110 lignes)
│   ├── relationships.tmdl      # 6 relations définies
│   ├── expressions.tmdl        # 89 requêtes Power Query (3,898 lignes)
│   ├── tables/
│   │   ├── Ref_*.tmdl          # 6 tables de dimension
│   │   └── Fact_*.tmdl         # 15 tables de faits
│   └── cultures/
│       └── en-US.tmdl          # Paramètres régionaux
└── DAXQueries/
    ├── TS_Global_Format.dax        # Export complet (71 colonnes)
    ├── TS_French_Rent_Charges.dax  # Export France loyers (32 colonnes)
    ├── TS_French_Free_Rent.dax     # Export France franchises (12 colonnes)
    └── Data_Quality_Check.dax      # Validation post-refresh
```

### 10.2 Configuration du Modèle

| Paramètre | Valeur |
|-----------|--------|
| Culture source | fr-FR |
| Culture affichage | en-US |
| Devise de base | EUR |
| Time Intelligence | Désactivé |
| Mesures implicites | Découragées |
| Mode de données | Legacy + Return null on error |

### 10.3 Documentation Associée

| Document | Chemin |
|----------|--------|
| Dictionnaire de données | `docs/data-dictionary/DATA_DICTIONARY.md` |
| Référence DAX | `docs/dax/DAX_REFERENCE.md` |
| Documentation Power Query | `docs/etl/POWER_QUERY.md` |
| Règles métier | `docs/business-rules/BUSINESS_RULES.md` |
| Surveillance erreurs | `docs/quality/ERROR_MONITORING.md` |

---

**Fin du Rapport**

*Document généré le 15 janvier 2026*
*Dernière mise à jour : 15 janvier 2026*
