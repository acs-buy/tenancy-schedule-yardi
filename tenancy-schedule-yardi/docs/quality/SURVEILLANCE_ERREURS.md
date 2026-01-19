# Surveillance des Erreurs - État Locatif

> Version Francaise | [English Version](ERROR_MONITORING.md)

Ce document décrit le système de surveillance des erreurs de chargement et de qualité des données.

**Documentation associée :**
- [Power Query ETL](../etl/POWER_QUERY_FR.md) - Logique de transformation des données
- [Regles Metier](../business-rules/REGLES_METIER.md) - Regles de calcul et logique metier

---

## 1. Tables avec Exceptions Identifiées

### 1.1 Requêtes Power Query (expressions.tmdl)

| Requête | Groupe | Description | Cause probable |
|---------|--------|-------------|----------------|
| `trf_Options` | Transform/05-Other queries | Options de bail | Données manquantes dans source |
| `trf_ChargeSchedule_Final` | Transform/4-5-Calculate final Charges | Échéancier final | Erreur de calcul ou jointure |
| `trf_Service_Charges_Unique_Units` | Transform/4-3-Get data of Units | Charges par unité | Unités sans correspondance |
| `trf_Charges_perUnit` | Transform/4-3-Get data of Units | Charges agrégées | Erreur d'agrégation |
| `trf_ChargeSchedule_Charges` | Transform/4-1-Transform fact tables | Charges transformées | Conversion de type |

### 1.2 Tables du Modèle

| Table | Description | Impact | Priorité |
|-------|-------------|--------|----------|
| **Ref_Leases** | Baux | Critique - Affecte tous les calculs | 🔴 Haute |
| **Fact_Lease_Schedule** | Échéancier de loyers | Critique - Calculs de loyers | 🔴 Haute |
| **Fact_FX_rates** | Taux de change | Critique - Conversion devises | 🔴 Haute |
| **Fact_Unit_Areas** | Surfaces par unité | Élevé - Calculs au m² | 🟡 Moyenne |
| **Fact_UnitsXrefLeases** | Liens unités-baux | Élevé - Sélection des baux | 🟡 Moyenne |
| **Fact_Lease_Options** | Options de bail | Moyen - WALB/Break dates | 🟡 Moyenne |
| **Fact_Free_Rents** | Périodes de franchise | Moyen - Export franchises | 🟡 Moyenne |
| **Fact_Parking_rented** | Places de parking | Moyen - Comptage parking | 🟡 Moyenne |
| **Fact_Unit_Move_out** | Événements de sortie | Moyen - Filtrage des baux | 🟡 Moyenne |
| **Fact_Calendar** | Dimension temporelle | Moyen - Filtrage par date | 🟡 Moyenne |
| **Fact_Unit_BuiltAreas** | Surfaces construites | Faible - Métriques surface | 🟢 Basse |
| **Fact_BankGuarantees** | Garanties bancaires | Faible - Garanties | 🟢 Basse |
| **Fact_Security_Deposit** | Dépôts de garantie | Faible - Dépôts | 🟢 Basse |
| **Fact_Deposit_Charges** | Charges de dépôt | Faible - Dépôts France | 🟢 Basse |

---

## 2. Procédure de Vérification

### 2.1 Après chaque actualisation

1. **Ouvrir DAX Studio** et connecter au modèle
2. **Exécuter** `DAXQueries/Data_Quality_Check.dax`
3. **Vérifier** les résultats :
   - ✅ `OK` : Pas d'action requise
   - ⚠️ `WARNING` : À surveiller
   - ❌ `ERROR` : Action corrective nécessaire

### 2.2 Contrôles effectués

| Catégorie | Contrôle | Seuil | Action si échoué |
|-----------|----------|-------|------------------|
| **ROW COUNTS** | Tables non vides | > 0 | Vérifier la source |
| **NULL VALUES** | Clés primaires non nulles | = 0 | Corriger les données |
| **DATE CHECKS** | Dates cohérentes | = 0 | Vérifier les baux |
| **DUPLICATES** | Pas de doublons ItemId | = 0 | Dédupliquer |
| **ORPHAN RECORDS** | Intégrité référentielle | = 0 | Vérifier les jointures |
| **CURRENCY** | Taux de change présents | = 0 | Mettre à jour FX_rates |

---

## 3. Contrôles Qualité ETL (Power Query)

### 3.1 Vue d'ensemble

L'expression `ETL_Quality_Checks` dans Power Query effectue des validations automatiques des données à chaque actualisation. Elle produit une table résumé avec tous les résultats de contrôle.

**Emplacement:** `expressions.tmdl` → Groupe de requêtes: `Load/Error checks`

### 3.2 Contrôles Implémentés

| # | Catégorie | Nom du Contrôle | Table | Seuil | Statut si Échec |
|---|-----------|-----------------|-------|-------|-----------------|
| 1 | DUPLICATES | Duplicate ItemId in Leases | trf_Leases | = 0 | ERROR |
| 2 | DATE CONSISTENCY | Lease Start > End Date | trf_Leases | = 0 | ERROR |
| 3 | DATE CONSISTENCY | Charge Start > End Date | trf_ChargeSchedule_Final | = 0 | ERROR |
| 4 | CURRENCY | Missing FX Rates | trf_FX_rates | = 0 | ERROR |
| 5 | NULL VALUES | Null ItemId | trf_Leases | = 0 | ERROR |
| 6 | NULL VALUES | Null Lease Code | trf_Leases | = 0 | ERROR |
| 7 | ORPHAN RECORDS | Charges without Lease | trf_ChargeSchedule_Final | = 0 | WARNING |
| 8 | ROW COUNTS | Leases Table Not Empty | trf_Leases | > 0 | ERROR |

### 3.3 Structure de la Table de Sortie

| Colonne | Type | Description |
|---------|------|-------------|
| Category | texte | Catégorie du contrôle (DUPLICATES, DATE CONSISTENCY, etc.) |
| Check_Name | texte | Nom descriptif du contrôle |
| Table_Name | texte | Table validée |
| Error_Count | nombre | Nombre d'erreurs trouvées |
| Status | texte | OK, WARNING, ou ERROR |
| Threshold | texte | Valeur attendue pour succès |

### 3.4 Utilisation

1. **En développement**: Charger la requête `ETL_Quality_Checks` dans Power Query pour voir les résultats
2. **Après actualisation**: Vérifier la table de sortie pour tout statut ERROR ou WARNING
3. **Dépannage**: Filtrer par Status = "ERROR" pour identifier les problèmes nécessitant action

### 3.5 Ajouter de Nouveaux Contrôles

Pour ajouter un nouveau contrôle, suivre ce pattern dans `ETL_Quality_Checks`:

```m
// ----- CHECK N: Description -----
CheckN_Source = SourceTable,
CheckN_Filtered = Table.SelectRows(CheckN_Source, each [Condition]),
CheckN_Count = Table.RowCount(CheckN_Filtered),
CheckN_Result = [
    Category = "CATEGORY_NAME",
    Check_Name = "Description du contrôle",
    Table_Name = "nom_table",
    Error_Count = CheckN_Count,
    Status = if CheckN_Count = 0 then "OK" else "ERROR",
    Threshold = "= 0"
],
```

Puis ajouter `CheckN_Result` à la liste `AllResults`.

---

## 4. Causes Fréquentes d'Exceptions

### 4.1 Données source manquantes

```
Symptôme: Table vide ou partiellement chargée
Cause: Dataflow non actualisé ou données supprimées dans Yardi
Solution: Vérifier le Dataflow Fabric et la source Yardi
```

### 4.2 Erreurs de conversion de type

```
Symptôme: PBI_ResultType = Exception sur une table
Cause: Format de date ou nombre invalide
Solution: Ajouter Table.TransformColumnTypes avec gestion d'erreurs
```

### 4.3 Jointures échouées

```
Symptôme: Lignes manquantes après jointure
Cause: Clés non correspondantes (espaces, casse)
Solution: Appliquer Text.Trim et Text.Upper avant jointure
```

### 4.4 Taux de change manquants

```
Symptôme: FX_Rate = null pour devises non-EUR
Cause: Période non couverte dans Fact_FX_rates
Solution: Étendre les périodes de taux ou ajouter un taux par défaut
```

---

## 5. Résolution des Erreurs

### 5.1 Ref_Leases - Exception

**Vérifications :**
```m
// Dans Power Query, ajouter après la jointure principale :
#"Error Check" = Table.RowCount(Table.SelectRowsWithErrors(#"Previous Step")),
#"Log Errors" = if #"Error Check" > 0
    then error "Ref_Leases: " & Text.From(#"Error Check") & " lignes en erreur"
    else #"Previous Step"
```

**Actions correctives :**
1. Vérifier `stg_CommLeases` pour données manquantes
2. Vérifier les jointures avec `trf_Assets` et `trf_Units`
3. Contrôler les conversions de type sur les colonnes date

### 5.2 Fact_Lease_Schedule - Exception

**Vérifications :**
1. Contrôler le calcul de `FX_Rate`
2. Vérifier les dates `Rent_Increase_Start_Date` et `Rent_Increase_End_Date`
3. S'assurer que toutes les devises ont un taux de change

**Code de diagnostic :**
```dax
// Lignes avec erreurs potentielles
EVALUATE
FILTER(
    Fact_Lease_Schedule,
    ISBLANK([FX_Rate]) || [Rent_Increase_Start_Date] > [Rent_Increase_End_Date]
)
```

### 5.3 Fact_Unit_Areas - Exception

**Vérifications :**
1. Contrôler `Prop_Unit_Code` format et correspondance
2. Vérifier les dates de validité
3. S'assurer que `Contracted Area` est numérique

### 5.4 Fact_FX_rates - Exception

**Vérifications :**
1. Vérifier que toutes les devises non-EUR ont des taux
2. Contrôler la couverture des dates (pas de gaps)
3. S'assurer que les valeurs de taux sont positives

**Code de diagnostic :**
```dax
// Devises sans taux de change
EVALUATE
VAR NonEURCurrencies = DISTINCT(SELECTCOLUMNS(Fact_Lease_Schedule, "Currency", [Currency]))
VAR FXCurrencies = DISTINCT(SELECTCOLUMNS(Fact_FX_rates, "Currency", [From_Currency]))
RETURN
EXCEPT(NonEURCurrencies, FXCurrencies)
```

### 5.5 Fact_Free_Rents - Exception

**Vérifications :**
1. Vérifier que `ItemId` correspond à des baux existants
2. Contrôler que les périodes sont valides (From <= To)
3. S'assurer que les montants ne sont pas négatifs

### 5.6 Fact_UnitsXrefLeases - Exception

**Vérifications :**
1. Vérifier que `Unit_Start_Date` <= `Unit_End_Date`
2. Contrôler la cohérence du format `ItemId`
3. S'assurer qu'il n'y a pas d'enregistrements orphelins

**Code de diagnostic :**
```dax
// Liens unité-bail orphelins
EVALUATE
FILTER(
    Fact_UnitsXrefLeases,
    NOT [ItemId] IN VALUES(Ref_Leases[ItemId])
)
```

---

## 6. Tableau de Bord de Surveillance

### 6.1 Métriques clés à suivre

| Métrique | Formule | Seuil d'alerte |
|----------|---------|----------------|
| Nb baux actifs | `[Active Leases]` | Variation > 10% |
| Loyer total | `SUM([Annual Rent])` | Variation > 5% |
| Taux de vacance | `[Vacancy] / [Total Units]` | > 20% |
| Erreurs de données | `[Error Count]` | > 0 |

### 6.2 Fréquence de contrôle

| Contrôle | Fréquence | Responsable |
|----------|-----------|-------------|
| Data Quality Check | Chaque refresh | Data Analyst |
| Comparaison totaux | Hebdomadaire | Data Analyst |
| Audit complet | Mensuel | Data Engineer |

---

## 7. Tests de Non-Régression

Les tests de non-régression comparent les métriques clés entre les actualisations pour détecter des changements inattendus pouvant indiquer des problèmes de données.

### 7.1 Vue d'ensemble

| Fichier | Objectif |
|---------|----------|
| `Regression_Test_Baseline.dax` | Capture les métriques actuelles comme référence |
| `Regression_Test_Compare.dax` | Compare les métriques actuelles avec la référence |

### 7.2 Flux de Travail

#### Configuration Initiale (une seule fois)

1. Après une actualisation validée, exécuter `Regression_Test_Baseline.dax` dans DAX Studio
2. Copier les valeurs de la colonne `NumericValue`
3. Mettre à jour les variables `_BL_*` dans `Regression_Test_Compare.dax`
4. Commiter la nouvelle référence

#### Après Chaque Actualisation

1. Exécuter `Regression_Test_Compare.dax` dans DAX Studio
2. Examiner les résultats triés par Status (REGRESSION en premier)
3. Prendre les actions appropriées selon le statut

### 7.3 Interprétation des Statuts

| Statut | Signification | Action |
|--------|---------------|--------|
| `OK` | Changement dans les seuils acceptables | Aucune action nécessaire |
| `WARNING` | Changement modéré détecté | Investiguer si inattendu |
| `REGRESSION` | Changement important détecté | Investiguer immédiatement |
| `NO_BASELINE` | Valeur de référence à 0 | Capturer la référence d'abord |

### 7.4 Seuils

| Type de Métrique | Seuil d'Avertissement | Seuil de Régression |
|------------------|----------------------|---------------------|
| **Nombre de lignes** | ±5% | ±20% |
| **Totaux financiers** | ±1% | ±5% |
| **Totaux de surface** | ±2% | ±10% |

### 7.5 Métriques Suivies

| Catégorie | Métriques |
|-----------|-----------|
| **ROW_COUNT_DIM** | Ref_Leases, Ref_Assets, Ref_Units, Ref_Legal_Entities, Ref_Valuators |
| **ROW_COUNT_FACT** | Fact_Lease_Schedule, Fact_Unit_Areas, Fact_Lease_Options, etc. |
| **ACTIVE_RECORDS** | Active_Leases, Vacancy_Records |
| **FINANCIAL** | Total_Annual_Rent_EUR, Total_Service_Charges_EUR, Total_Gross_Rent_EUR |
| **AREA** | Total_Rentable_Area_sqm, Total_Built_Area_sqm, Total_Parking_Units |
| **BY_COUNTRY** | Leases_France, Leases_Germany, Leases_Luxembourg, Leases_Spain |

### 7.6 Exemple de Sortie

```
| Catégorie   | Métrique             | Actuel   | Référence | Écart  | Pct_Change | Statut     |
|-------------|---------------------|----------|-----------|--------|------------|------------|
| FINANCIAL   | Total_Annual_Rent   | 45,500   | 45,000    | +500   | +1.1%      | WARNING    |
| ROW_COUNT   | Ref_Leases          | 1,250    | 1,200     | +50    | +4.2%      | OK         |
| BY_COUNTRY  | Leases_France       | 800      | 950       | -150   | -15.8%     | WARNING    |
```

### 7.7 Quand Mettre à Jour la Référence

Mettre à jour la référence après :
- Changements de données intentionnels (nouveaux actifs, mises à jour massives de baux)
- Changements de schéma affectant le nombre de lignes
- Mises à jour des taux de change affectant les totaux financiers
- Tout changement vérifié qui doit devenir la nouvelle référence

**Important :** Toujours commiter les mises à jour de référence avec un message descriptif expliquant pourquoi la référence a changé.

---

## 8. Contacts et Escalade

| Niveau | Type d'erreur | Contact |
|--------|---------------|---------|
| 1 | Données manquantes | Data Analyst |
| 2 | Erreur de transformation | Data Engineer |
| 3 | Problème source Yardi | Admin Yardi |
| 4 | Infrastructure Fabric | Admin Fabric |

---

## 9. Historique des Incidents

| Date | Table | Description | Résolution |
|------|-------|-------------|------------|
| _À compléter_ | | | |

---

*Document créé le 14 janvier 2026*
*Dernière mise à jour : 15 janvier 2026*
