# Référence DAX - État Locatif

> Version Francaise | [English Version](DAX_REFERENCE.md)

Documentation complete des tables, colonnes calculees et mesures du modele semantique.

---

## Table des Matieres

1. [Vue d'ensemble](#1-vue-densemble)
2. [Resume des Tables](#2-resume-des-tables)
3. [Colonnes Calculees](#3-colonnes-calculees)
4. [Mesures](#4-mesures)
5. [Analyse des Colonnes Inutilisees](#5-analyse-des-colonnes-inutilisees)

---

## 1. Vue d'ensemble

| Metrique | Nombre |
|----------|--------|
| **Total Tables** | 22 |
| **Tables de Dimension** | 6 |
| **Tables de Faits** | 14 |
| **Tables Utilitaires** | 2 |
| **Total Colonnes** | 182 |
| **Colonnes Calculees** | 30 |
| **Mesures** | 78 |

---

## 2. Resume des Tables

### 2.1 Tables de Dimension (Ref_*)

| Table | Description | Colonne Cle | Estimation Lignes |
|-------|-------------|-------------|-------------------|
| **Ref_Legal_Entities** | Entites juridiques et fonds | `Legal entity Code` | 10-50 |
| **Ref_Assets** | Proprietes commerciales | `Asset Code` | 50-200 |
| **Ref_Units** | Lots locatifs | `Prop_Unit_Code` | 1 000-10 000 |
| **Ref_Leases** | Baux commerciaux | `ItemId` | 500-5 000 |
| **Ref_Valuators** | Evaluateurs d'actifs | `Valuator` | 5-20 |
| **Ref_Calculations** | Configuration des mesures | `Index` | ~100 |

### 2.2 Tables de Faits (Fact_*)

| Table | Description | Cle Etrangere | Estimation Lignes |
|-------|-------------|---------------|-------------------|
| **Fact_Lease_Schedule** | Echeancier loyers/charges | `ItemId` | 10 000+ |
| **Fact_Unit_Areas** | Surfaces par periode | `Prop_Unit_Code` | 5 000+ |
| **Fact_Unit_BuiltAreas** | Surfaces construites | `Prop_Unit_Code` | 5 000+ |
| **Fact_Lease_Options** | Options de sortie/renouvellement | `Prop_Lease_Seq_code` | 1 000-5 000 |
| **Fact_FX_rates** | Taux de change | N/A | 1 000+ |
| **Fact_Security_Deposit** | Depots de garantie | `Lease Code` | 500-2 000 |
| **Fact_BankGuarantees** | Garanties bancaires | `Lease_Code` | 200-1 000 |
| **Fact_Free_Rents** | Periodes de franchise | `ItemId` | 500-2 000 |
| **Fact_Parking_rented** | Parkings loues | `ItemId` | 500-2 000 |
| **Fact_Deposit_Charges** | Charges de depot (France) | `Prop_Lease_Seq_Code` | 500-2 000 |
| **Fact_UnitsXrefLeases** | Reference croisee lot-bail | `ItemId` | 2 000-10 000 |
| **Fact_Unit_Move_out** | Suivi des sorties | `ItemId` | 500-2 000 |
| **Fact_Free_Rents_Measures** | Noms mesures franchise | N/A | 28 |
| **Fact_Step_Rents_Measures** | Noms mesures step rent | N/A | 27 |

---

## 3. Colonnes Calculees

### 3.1 Ref_Assets (2 colonnes calculees)

| Colonne | Formule | Description |
|---------|---------|-------------|
| `Legal entity` | `RELATED(Ref_Legal_Entities[Legal entity])` | Nom entite juridique |
| `Fund` | `RELATED(Ref_Legal_Entities[Fund])` | Nom du fonds |

### 3.2 Ref_Leases (13 colonnes calculees)

| Colonne | Resume Formule | Description |
|---------|----------------|-------------|
| `Lease Term` | `DATEDIFF` avec formatage | Duree "X years Y months" ou "Tacit renewal" |
| `Legal entity` | `LOOKUPVALUE` depuis Ref_Legal_Entities | Nom entite juridique |
| `Legal entity Code` | `LOOKUPVALUE` depuis Ref_Assets | Code entite juridique |
| `Asset Name` | `LOOKUPVALUE` depuis Ref_Assets | Nom de la propriete |
| `Asset Class Category` | `LOOKUPVALUE` depuis Ref_Assets | Classe d'actif principale |
| `Asset Class Sub Category` | `LOOKUPVALUE` depuis Ref_Assets | Sous-classe d'actif |
| `Asset Address` | `LOOKUPVALUE` depuis Ref_Assets | Adresse propriete |
| `Country` | `LOOKUPVALUE` depuis Ref_Assets | Nom du pays |
| `Asset Country` | `LOOKUPVALUE` depuis Ref_Assets | Nom du pays (doublon) |
| `Fund` | `LOOKUPVALUE` depuis Ref_Legal_Entities | Nom du fonds |
| `Next Break Option Date` | `MINX(Fact_Lease_Options)` | Prochaine date de sortie |
| `Lease_Start_Date` | Logique complexe renouvellement | Date de debut effective |
| `Disposition_Asset_Date` | Defaut 2999-12-31 si vide | Date de cession |

### 3.3 Fact_Lease_Schedule (4 colonnes calculees)

| Colonne | Formule | Description |
|---------|---------|-------------|
| `FX_Rate` | Recherche FX complexe | Taux de change EUR (1.0 pour EUR) |
| `Lease_Move_In_Date` | `RELATED(Ref_Leases)` | Date d'entree locataire |
| `Lease Code` | `RELATED(Ref_Leases)` | Code bail |
| `Amendment_type` | `LOOKUPVALUE` depuis Fact_UnitsXrefLeases | Type d'avenant |

---

## 4. Mesures

### 4.1 Mesures Helper de Contexte (6 mesures)

| Mesure | Table | Description |
|--------|-------|-------------|
| `_ctx_Date` | Ref_Calculations | Date selectionnee ou TODAY() |
| `_ctx_ItemId` | Ref_Calculations | ItemId actuel |
| `_ctx_Prop_Lease_Seq` | Ref_Calculations | Prop_Lease_Seq_Code actuel |
| `_ctx_Prop_Unit_Code` | Ref_Calculations | Prop_Unit_Code actuel |
| `_ctx_Lease_Code` | Ref_Calculations | Code bail actuel |
| `_ctx_IsVacancy` | Ref_Calculations | VRAI si bail vacance |

### 4.2 Mesures Surface & Parking (3 mesures)

| Mesure | Unite | Description |
|--------|-------|-------------|
| `Rentable area (sqm)` | m2 | Surface locative totale |
| `Built Area (sqm)` | m2 | Surface construite totale |
| `Nb Parking (u)` | unites | Nombre de parkings |

### 4.3 Mesures Loyers & Charges (15 mesures)

| Mesure | Unite | Description |
|--------|-------|-------------|
| `Annual Rent (EUR/year)` | EUR/an | Loyer annuel total |
| `Annual Service Charges (EUR/year)` | EUR/an | Charges annuelles totales |
| `Annual Gross Rent (EUR/year)` | EUR/an | Loyer + charges |
| `Rent (EUR/month)` | EUR/mois | Loyer mensuel |
| `Service Charges (EUR/month)` | EUR/mois | Charges mensuelles |
| `Rental Income (EUR/month)` | EUR/mois | Revenu mensuel total |
| `Annual Rent (EUR/sqm/year)` | EUR/m2/an | Loyer au m2 |
| `Annual Service Charges (EUR/sqm/year)` | EUR/m2/an | Charges au m2 |
| `Annual Gross Rent (EUR/sqm/year)` | EUR/m2/an | Loyer brut au m2 |
| `Invoice Frequency` | - | Frequence de facturation |
| `Free_rent (EUR)` | EUR | Montant franchise |

### 4.4 Mesures Indexation (11 mesures)

| Mesure | Description |
|--------|-------------|
| `CPI Index` | Code indice d'indexation |
| `CPI Index Name` | Nom complet de l'indice |
| `Index Method` | Methode de calcul |
| `Last Index Value` | Derniere valeur d'indice |
| `Last indexation date` | Date derniere indexation |
| `Next Indexation date` | Date prochaine indexation |
| `Next Indexation month` | Mois prochaine indexation |
| `Rent before last indexation (EUR/year)` | Loyer avant indexation |
| `Last rent increase (EUR/year)` | Montant augmentation |

### 4.5 Mesures Options (8 mesures)

| Mesure | Description |
|--------|-------------|
| `Next Break Option Date` | Prochaine date de sortie |
| `Remaining duration until break` | Jours jusqu'a sortie |
| `Remaining duration until end` | Jours jusqu'a fin bail |
| `Option Type` | Type d'option |
| `Option Initiator` | Qui peut exercer |
| `Option Renewal Type` | Type de renouvellement |
| `Option Notice Date` | Date limite notification |
| `Option Expiration Date` | Date d'expiration |

### 4.6 Mesures Garanties (4 mesures)

| Mesure | Unite | Description |
|--------|-------|-------------|
| `Deposit amount (EUR)` | EUR | Depot de garantie |
| `Bank guarantee (EUR)` | EUR | Garantie bancaire |
| `Bank guarantee Expiration date` | - | Date d'expiration |
| `Issuing Bank` | - | Nom de la banque |

### 4.7 Mesures WALT/WALB (2 mesures)

| Mesure | Unite | Description |
|--------|-------|-------------|
| `Compound WALB` | annees | Duree moyenne ponderee jusqu'a break |
| `Compound WALT` | annees | Duree moyenne ponderee jusqu'a fin |

---

## 5. Analyse des Colonnes Inutilisees

### 5.1 Colonnes Potentiellement Inutilisees (19 colonnes)

| Table | Colonne | Type | Recommandation |
|-------|---------|------|----------------|
| **Fact_Calendar** | `Year` | Reguliere | Considerer suppression |
| **Fact_FX_rates** | `To_Currency` | Reguliere | Toujours 'eur' - redondant |
| **Fact_Lease_Options** | `On or After Expiration Date` | Reguliere | A revoir |
| **Fact_Lease_Options** | `Option Status` | Reguliere | A revoir |
| **Fact_Lease_Options** | `Option Penalty` | Reguliere | A revoir |
| **Fact_Lease_Options** | `Option Description` | Reguliere | A revoir |
| **Fact_Lease_Options** | `Option Notes` | Reguliere | A revoir |
| **Fact_Lease_Schedule** | `Index_Date` | Reguliere | A revoir |
| **Fact_Lease_Schedule** | `Index_Month` | Reguliere | A revoir |
| **Fact_Lease_Schedule** | `Amendment_type` | Calculee | Doublon - supprimer |
| **Fact_Unit_BuiltAreas** | `Property_Code` | Reguliere | Redondant |
| **Fact_UnitsXrefLeases** | `Property_Code` | Reguliere | Redondant |
| **Ref_Assets** | `Acquisition_Date` | Reguliere | A revoir |
| **Ref_Calculations** | `Measure_name` | Reguliere | Colonne legacy |
| **Ref_Leases** | `Lease Type` | Reguliere | Similaire a Lease Type Category |
| **Ref_Leases** | `Asset Country` | Calculee | Doublon de Country - supprimer |
| **Ref_Units** | `Unit Code` | Reguliere | Redondant |
| **TimeStamp** | `Yardi last filename` | Reguliere | Garder pour audit |

### 5.2 Recommandations

#### Priorite Haute - Suppression Sure:
1. **Ref_Leases[Asset Country]** - Doublon exact de `Country`
2. **Fact_Lease_Schedule[Amendment_type]** - Calculee mais jamais utilisee
3. **Fact_FX_rates[To_Currency]** - Toujours 'eur', redondant

#### Priorite Moyenne - Revoir Avant Suppression:
1. **Colonnes Fact_Lease_Options** - 5 colonnes non utilisees
2. **Colonnes Property_Code** - Redondantes dans 2 tables
3. **Ref_Units[Unit Code]** - Redondant avec Prop_Unit_Code

---

*Genere le: 15 janvier 2026*
*Script d'analyse: scripts/analyze_column_usage.py*
