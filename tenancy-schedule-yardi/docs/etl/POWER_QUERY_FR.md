# Documentation Power Query - État Locatif

> Version Française | **[English Version](POWER_QUERY.md)**

Ce document décrit l'architecture du pipeline ETL Power Query (M) et l'organisation des requêtes.

---

## Table des Matières

1. [Vue d'ensemble](#1-vue-densemble)
2. [Architecture](#2-architecture)
3. [Groupes de Requêtes](#3-groupes-de-requêtes)
4. [Requêtes de Staging](#4-requêtes-de-staging)
5. [Requêtes de Transformation](#5-requêtes-de-transformation)
6. [Tables de Paramètres](#6-tables-de-paramètres)
7. [Contrôles d'Erreurs](#7-contrôles-derreurs)
8. [Flux de Données](#8-flux-de-données)
9. [Bonnes Pratiques](#9-bonnes-pratiques)

---

## 1. Vue d'ensemble

Le pipeline Power Query transforme les données brutes provenant des Dataflows Microsoft Fabric en un modèle en étoile structuré pour le rapport État Locatif.

### Caractéristiques Principales

| Aspect | Description |
|--------|-------------|
| **Source** | Microsoft Fabric Dataflow (données Yardi) |
| **Cible** | Modèle Sémantique Power BI |
| **Devise** | Tous les montants convertis en EUR |
| **Gestion des dates** | Locale US (en-US) pour le parsing des dates |

---

## 2. Architecture

### Flux ETL

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Fabric        │     │    Power Query  │     │   Modèle        │
│   Dataflow      │ ──► │    Transform    │ ──► │   Sémantique    │
│   (stg_*)       │     │    (trf_*)      │     │   (Fact_/Ref_)  │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

### Description des Couches

| Couche | Préfixe | Objectif |
|--------|---------|----------|
| **Staging** | `stg_` | Données brutes du Dataflow, sans transformation |
| **Transform** | `trf_` | Logique métier, nettoyage, enrichissement |
| **Chargement** | `Fact_`, `Ref_` | Tables finales chargées dans le modèle |

---

## 3. Groupes de Requêtes

### 3.1 Staging

| Groupe | Description |
|--------|-------------|
| `Staging\Yardi files` | Tables de données brutes Yardi |
| `Staging\Other files` | Données de référence (pays, types de bail, ICG) |

### 3.2 Transform

| Groupe | Description |
|--------|-------------|
| `Transform\0-Assets has area for lease` | Liste des actifs et enrichissement des unités |
| `Transform\1-Split properties into assets and legal entities` | Création des dimensions Property/Entity |
| `Transform\3-Create lease table and its attributes` | Dimension des baux et vacance |
| `Transform\4-Enhance charge schedule` | Traitement de l'échéancier (pipeline principal) |
| `Transform\05-Other queries` | Options, garanties, dépôts |

### 3.3 Paramètres

| Groupe | Description |
|--------|-------------|
| `Parameters_sources\sources` | Connexion Dataflow |
| `Parameters_sources\parameters` | Indicateurs mode test, tables de mapping |
| `Parameters_sources\functions` | Fonctions M réutilisables |

### 3.4 Chargement

| Groupe | Description |
|--------|-------------|
| `Load\Fact tables` | Tables de faits pour le modèle |
| `Load\Dimension tables` | Tables de référence/dimensions |
| `Load\Error checks` | Validation de la qualité des données |

---

## 4. Requêtes de Staging

Toutes les requêtes de staging chargent les données directement depuis le Dataflow Fabric avec un minimum de transformation.

### 4.1 Sources Yardi

| Requête | Description | Colonnes Clés |
|---------|-------------|---------------|
| `stg_CommProperties` | Propriétés commerciales | Property_Code, Country, Owner |
| `stg_CommLeases` | Baux commerciaux | Lease_Code, Tenant, Dates |
| `stg_CommChargeSchedules` | Échéanciers de charges | Amounts, Dates, Charge codes |
| `stg_CommUnits` | Unités commerciales | Unit_Code, Floor, Rental_Type |
| `stg_CommUnitXrefs` | Liens Unité-Bail | Property, Lease, Unit codes |
| `stg_CommOptions` | Options de bail | Option type, Expiration dates |
| `stg_CommSQFTs` | Surfaces | Property, Unit, Area |
| `stg_CommCPIIndexDetails` | Valeurs d'indices CPI | Index code, Monthly values |
| `stg_CommBankGuarantees` | Garanties bancaires | Amount, Issuing bank |
| `stg_EuroCommLeaseDeposits` | Dépôts de garantie | Deposit amounts, dates |
| `stg_IntCurrencyExchangeRates` | Taux de change | Currency, Rate, Date |
| `stg_CommonChargeCodes` | Référentiel codes charges | Code, Description, Type |
| `stg_CommPropAttributes` | Attributs propriétés | Fund, Level, Asset Class |

### 4.2 Sources de Référence

| Requête | Description |
|---------|-------------|
| `stg_countries_codes` | Codes pays ISO |
| `stg_Lease_Types` | Classifications des types de bail |
| `stg_ICG` | Codes d'activité des locataires |

---

## 5. Requêtes de Transformation

### 5.1 Pipeline Actifs & Entités

```
stg_CommSQFTs ──► trf_Asset_List ──► trf_Assets
                                          │
stg_CommProperties ──► trf_CommProperties ─┤
                                          │
stg_CommPropAttributes ──► trf_PropAttributes ──► trf_Entities
```

| Requête | Objectif | Sortie |
|---------|----------|--------|
| `trf_Asset_List` | Extraire les codes actifs uniques | Liste des Asset Codes |
| `trf_PropAttributes` | Pivoter les attributs propriétés | Fund, Level, Asset Class par propriété |
| `trf_CommProperties` | Nettoyer et mapper les codes propriétés | Données propriétés standardisées |
| `trf_Assets` | Créer la dimension actifs | Actif avec adresse, pays, classe |
| `trf_Entities` | Créer la dimension entités légales | Codes entités et Fund |

### 5.2 Pipeline Unités

```
stg_CommUnits ──► trf_Units ──► trf_Units_enhanced
```

| Requête | Objectif | Sortie |
|---------|----------|--------|
| `trf_Units` | Nettoyer unités, ajouter Prop_Unit_Code | Unité avec clé composite |
| `trf_Units_enhanced` | Normaliser les codes parking | Codes unités enrichis |

### 5.3 Pipeline Baux

```
stg_CommLeases ──► trf_Leases ◄── trf_Lease_Vacancy_attributes
                       │
stg_CommUnitXrefs ──► trf_UnitsXrefLeases
```

| Requête | Objectif | Sortie |
|---------|----------|--------|
| `trf_Leases` | Transformation principale des baux | Baux avec avenants + vacances |
| `trf_Lease_Vacancy_attributes` | Créer les enregistrements de vacance | Enregistrements de bail fictifs |
| `trf_UnitsXrefLeases` | Associations unité-bail | Dates début/fin par unité |
| `trf_Asset_Vacancy_attributes` | ItemIds de vacance | Clés de vacance pour unités |

### 5.4 Pipeline Échéancier de Charges (Principal)

```
stg_CommChargeSchedules ──► trf_ChargeSchedule ──► trf_ChargeSchedule_Charges
                                │
stg_CommonChargeCodes ──► trf_ChargeCodes
                                │
                                ▼
                    trf_Charges_All_Units ──► trf_Charges_with_areas_amounts
                                │
                                ▼
                    trf_Charges_with_Amount_local_cur ──► Tables de Faits Finales
```

| Requête | Objectif | Sortie |
|---------|----------|--------|
| `trf_ChargeCodes` | Classifier les codes charges | Catégories Loyer/Charges/Dépôt |
| `trf_ChargeSchedule` | Transformation principale des charges | Montants annuels, indice CPI |
| `trf_ChargeSchedule_Charges` | Filtrer les charges valides | Loyers et charges de service |
| `trf_Charges_All_Units` | Répartir sur les unités | Charges par unité |
| `trf_SQFTs` | Surfaces avec plages de dates | Surface contractée par période |
| `trf_Charges_with_areas_amounts` | Ajouter info surface | Charges avec m² |
| `trf_Charges_with_Amount_local_cur` | Traitement final | ItemId, info FX |

### 5.5 Autres Requêtes

| Requête | Objectif | Sortie |
|---------|----------|--------|
| `trf_FX_rates` | Transformation taux de change | Taux nettoyés pour conversion EUR |
| `trf_Options` | Traitement options de bail | Options sortie/renouvellement |
| `trf_BankGuarantees` | Agrégation garanties bancaires | Montants par bail |
| `trf_Security_Deposit` | Traitement dépôts | Montants avec plages de dates |
| `trf_CPIIndexDetails` | Dépivotage indices CPI | Valeurs mensuelles d'indices |

---

## 6. Tables de Paramètres

### 6.1 Paramètres Mode Test

| Paramètre | Type | Objectif |
|-----------|------|----------|
| `p_test_mode_asset_code` | Booléen | Activer le filtrage mono-actif |
| `p_asset_code_for_test` | Texte | Code actif pour le mode test |
| `p_lease_code_for_test` | Texte | Code bail pour le mode test |

### 6.2 Tables de Mapping

#### Param_Property_Mappings
Mappe les anciens codes propriétés vers les codes standardisés.

```m
{Old_Code, New_Code}
{"bomb14de", "bombur14"}
{"poper1de", "realestate1"}
...
```

#### Param_Unit_Rental_Type_Mappings
Standardise les noms de types de location.

```m
{Old_Value, New_Value}
{"Parking", "Parking Covered"}
{"Parking Indoor", "Parking Covered"}
...
```

#### Param_Parking_Covered_Codes
Liste des codes charges français indiquant un parking couvert.

---

## 7. Contrôles d'Erreurs

### 7.1 Détection des Erreurs de Type

| Requête | Objectif |
|---------|----------|
| `fx_Extract_TypeErrors` | Fonction pour compter les erreurs de type dans une table |
| `Error_Table_names` | Liste dynamique des tables à vérifier |
| `Error_table_list` | Liste statique des tables (compressée) |
| `Error_Summary` | Comptage erreurs par table, trié |

### 7.2 Contrôles Qualité ETL

La requête `ETL_Quality_Checks` effectue 8 validations :

| # | Contrôle | Table | Seuil |
|---|----------|-------|-------|
| 1 | ItemId dupliqué | trf_Leases | = 0 |
| 2 | Date début > Date fin Bail | trf_Leases | = 0 |
| 3 | Date début > Date fin Charge | trf_ChargeSchedule_Final | = 0 |
| 4 | Taux de change manquants | trf_FX_rates | = 0 |
| 5 | ItemId Null | trf_Leases | = 0 |
| 6 | Code Bail Null | trf_Leases | = 0 |
| 7 | Charges orphelines | trf_ChargeSchedule_Final | = 0 |
| 8 | Tables vides | trf_Leases | > 0 |

---

## 8. Flux de Données

### 8.1 Identifiants Clés

| Identifiant | Format | Exemple |
|-------------|--------|---------|
| `Property_Code` | texte | `dekor001` |
| `Lease_Code` | texte | `T12345` |
| `Unit_Code` | texte | `UNIT01` |
| `Prop_Unit_Code` | Property_Unit | `dekor001_UNIT01` |
| `Prop_Lease_Seq_Code` | Property_Lease_Sequence | `dekor001_T12345_1` |
| `ItemId` | Prop_Lease_Seq_Unit | `dekor001_T12345_1_UNIT01` |

### 8.2 Gestion des Dates

- Toutes les dates parsées avec la locale `en-US`
- Date de fin par défaut : `#date(2999, 12, 31)` pour les périodes ouvertes
- Plages de dates créées via le pattern d'auto-jointure

### 8.3 Conversion de Devises

Tous les montants sont convertis en EUR en utilisant la colonne calculée `FX_Rate` :
1. Si devise = EUR, taux = 1
2. Trouver le taux dans la période de charge
3. Fallback vers le dernier taux disponible

---

## 9. Bonnes Pratiques

### 9.1 Convention de Nommage

- `stg_` : Staging (données brutes)
- `trf_` : Transform (logique métier)
- `Fact_` : Tables de faits (modèle)
- `Ref_` : Tables de référence/dimensions
- `Param_` : Tables de paramètres
- `fx_` : Fonctions
- `lu_` : Tables de lookup (inline)

### 9.2 Performance

- Utiliser `Table.Buffer()` pour les tables fréquemment référencées
- Appliquer les filtres tôt (surtout en mode test)
- Éviter les boucles imbriquées ; préférer les jointures

### 9.3 Gestion des Erreurs

- Remplacer les erreurs par null avec `Table.ReplaceErrorValues`
- Valider les données avec `ETL_Quality_Checks`
- Surveiller `Error_Summary` après chaque actualisation

### 9.4 Documentation

Chaque requête devrait avoir :
```m
// ============================================================
// NomRequête
// Purpose: Ce que fait la requête
// Output: Ce qu'elle produit
// Dependencies: Requêtes requises
// ============================================================
```

---

*Document créé le 14 janvier 2026*
*Dernière mise à jour : 14 janvier 2026*
