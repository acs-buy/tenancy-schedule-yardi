# Dictionnaire de Données - État Locatif

> Version Francaise | [English Version](DATA_DICTIONARY.md)

Ce document decrit la structure du modele de donnees, les tables, colonnes et mesures.

**Source:** [schema/data_dictionary.yaml](schema/data_dictionary.yaml)

---

## Table des Matieres

1. [Vue d'ensemble](#1-vue-densemble)
2. [Tables de Dimension](#2-tables-de-dimension)
3. [Tables de Faits](#3-tables-de-faits)
4. [Relations](#4-relations)
5. [Mesures](#5-mesures)
6. [Identifiants Cles](#6-identifiants-cles)

---

## 1. Vue d'ensemble

### Informations Projet

| Attribut | Valeur |
|----------|--------|
| **Projet** | État Locatif |
| **Description** | Tableau de bord de gestion des baux commerciaux |
| **Devise de base** | EUR |
| **Systeme source** | Yardi |
| **Actualisation** | Quotidienne via Microsoft Fabric Dataflow |

### Pays Supportes

| Pays | Devise | Indices d'Indexation |
|------|--------|---------------------|
| France | EUR | ILC, ILAT, ICC |
| Allemagne | EUR | CPI |
| Luxembourg | EUR | CPI |
| Espagne | EUR | IPC |

---

## 2. Tables de Dimension

### 2.1 Ref_Legal_Entities

**Description:** Entites juridiques et fonds d'investissement

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Legal entity Code` | string | PK | Non | Identifiant unique de l'entite juridique |
| `Legal entity` | string | | Non | Nom complet de l'entite juridique |
| `Fund` | string | | Non | Nom du fonds d'investissement (defaut 'OTHER FUND' si vide) |

**Requete source:** `trf_Entities`
**Grain:** Une ligne par entite juridique
**Estimation lignes:** 10-50

---

### 2.2 Ref_Assets

**Description:** Actifs immobiliers commerciaux

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Asset Code` | string | PK | Non | Identifiant unique de la propriete |
| `Asset Name` | string | | Non | Nom de la propriete |
| `Legal entity Code` | string | FK | Non | Cle etrangere vers Ref_Legal_Entities |
| `Country Name` | string | | Non | Pays ou se situe la propriete |
| `Asset Address` | string | | Oui | Adresse complete de la propriete |
| `Asset Class Category` | string | | Oui | Classe d'actif principale (Bureau, Commerce, Industriel, etc.) |
| `Asset Class Sub Category` | string | | Oui | Sous-categorie de classe d'actif |
| `Valuator` | string | | Oui | Evaluateur de l'actif |
| `Legal entity` | string | Calc | | Nom de l'entite juridique (RELATED) |
| `Fund` | string | Calc | | Nom du fonds (RELATED) |
| `Acquisition_Date` | date | | Oui | Date d'acquisition de la propriete |
| `Disposition_Asset_Date` | date | | Oui | Date de cession de la propriete |

**Requete source:** `trf_Assets`
**Grain:** Une ligne par propriete/actif
**Estimation lignes:** 50-200

---

### 2.3 Ref_Units

**Description:** Lots locatifs au sein des proprietes

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Prop_Unit_Code` | string | PK | Non | Cle composite: Property_Code + Unit_Code |
| `Asset Code` | string | FK | Non | Cle etrangere vers Ref_Assets |
| `Unit Code` | string | | Non | Identifiant du lot au sein de la propriete |
| `Unit Floor_Code` | string | | Oui | Code de l'etage ou se situe le lot |
| `Unit Rental_Type` | string | | Oui | Type d'espace locatif (Bureau, Commerce, Parking, etc.) |

**Requete source:** `trf_Units_enhanced`
**Grain:** Une ligne par lot locatif
**Estimation lignes:** 1000-10000
**Masquee:** Oui

---

### 2.4 Ref_Leases

**Description:** Baux commerciaux avec informations locataire et duree

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `ItemId` | string | PK | Non | Identifiant unique: AssetCode_LeaseCode_Sequence_UnitCode |
| `Prop_Lease_Seq_Code` | string | | Non | Identifiant bail avec sequence d'avenant |
| `Lease Code` | string | | Non | Code bail original depuis Yardi |
| `Lease Name` | string | | Non | Nom du locataire/bail |
| `Asset Code` | string | FK | Non | Cle etrangere vers Ref_Assets |
| `Prop_Unit_Code` | string | FK | Non | Cle etrangere vers Ref_Units |
| `Unit_Code` | string | | Non | Code lot au sein de la propriete |
| `Unit Floor_Code` | string | | Oui | Etage ou se situe le lot |
| `Unit Rental_Type` | string | | Oui | Type d'espace locatif |
| `Lease_Start_Date_Amendment` | date | | Non | Date de debut de l'avenant actuel |
| `Lease_End_Date` | date | | Oui | Date de fin du bail (vide pour reconduction tacite) |
| `Lease_Move_In_Date` | date | | Oui | Date d'entree du locataire |
| `Lease_Move_Out_Date` | date | | Oui | Date de sortie du locataire |
| `Lease Type` | string | | Oui | Type de contrat de bail |
| `Lease Type Category` | string | | Oui | Categorie du type de bail |
| `Amendment Type` | string | | Oui | Type d'avenant (Original Lease, Renewal, Modification) |
| `Lease Nature` | string | | Oui | Nature du bail |
| `Tenant activity` | string | | Oui | Activite du locataire (code ICG) |
| `Lease_Start_Date` | date | Calc | | Date de debut effective (original ou renouvellement) |
| `Lease Term` | string | Calc | | Duree du bail formatee ou 'Tacit renewal' |
| `Next Break Option Date` | date | Calc | | Prochaine option de sortie depuis Fact_Lease_Options |
| `Country` | string | Calc | | Pays depuis Ref_Assets |
| `Asset Name` | string | Calc | | Nom de l'actif depuis Ref_Assets |
| `Legal entity Code` | string | Calc | | Code entite juridique depuis Ref_Assets |
| `Legal entity` | string | Calc | | Nom de l'entite juridique |
| `Fund` | string | Calc | | Nom du fonds |
| `Asset Class Category` | string | Calc | | Classe d'actif depuis Ref_Assets |
| `Asset Class Sub Category` | string | Calc | | Sous-classe d'actif depuis Ref_Assets |
| `Asset Address` | string | Calc | | Adresse depuis Ref_Assets |
| `Disposition_Asset_Date` | date | Calc | | Date de cession de l'actif (defaut 2999-12-31) |

**Requete source:** `trf_Leases`
**Grain:** Une ligne par combinaison bail-lot (ItemId)
**Estimation lignes:** 500-5000

---

### 2.5 Ref_Calculations

**Description:** Table de configuration pour selection dynamique des mesures

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Index` | integer | PK | Non | Index unique pour pattern SWITCH dans _Schedule_measures |
| `Category` | string | | Non | Regroupement par categorie pour les mesures |
| `Name` | string | | Non | Nom d'affichage de la mesure |

**Grain:** Une ligne par KPI/mesure
**Estimation lignes:** ~100

---

## 3. Tables de Faits

### 3.1 Fact_Lease_Schedule

**Description:** Echeancier des loyers et charges avec conversion de devise

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `ItemId` | string | FK | Non | Cle etrangere vers Ref_Leases |
| `Prop_Lease_Seq_Code` | string | | Non | Identifiant bail avec sequence d'avenant |
| `Prop_Unit_Code` | string | | Non | Identifiant du lot |
| `Charge Type` | string | | Non | Type de charge (Rent Charges, Service Charges) |
| `Annual_Amount_cur` | decimal | | Non | Montant annuel dans la devise d'origine |
| `Currency` | string | | Non | Code devise d'origine |
| `FX_Rate` | decimal | Calc | | Taux de change vers EUR |
| `Rent_Increase_Start_Date` | date | | Non | Date de debut de la periode de loyer |
| `Rent_Increase_End_Date` | date | | Non | Date de fin de la periode de loyer |
| `CPI Index` | string | | Oui | Code de l'indice d'indexation |
| `Index Name` | string | | Oui | Nom complet de l'indice d'indexation |
| `Index Method` | string | | Oui | Methode de calcul de l'indexation |
| `Index_Date` | date | | Oui | Date de la derniere indexation |
| `Last Index Value` | decimal | | Oui | Derniere valeur d'indice appliquee |
| `Next Indexation date` | date | | Oui | Date de la prochaine indexation prevue |
| `Next Indexation month` | string | | Oui | Mois de la prochaine indexation |
| `Previous Indexation date` | date | | Oui | Date de la precedente indexation |
| `Invoice Frequency` | string | | Oui | Frequence de facturation |
| `Rate_provider` | string | | Oui | Fournisseur du taux de change |
| `Rate_Type` | string | | Oui | Type de taux de change |
| `Rent Indexation Increase` | string | | Oui | Indicateur d'augmentation par indexation |
| `Lease_Move_In_Date` | date | Calc | | Date d'entree depuis Ref_Leases |
| `Lease Code` | string | Calc | | Code bail depuis Ref_Leases |

**Requete source:** `trf_Rent_Charges_with_Amount_local_cur`
**Grain:** Une ligne par ligne de charge par periode par lot
**Estimation lignes:** 10000+
**Masquee:** Oui

---

### 3.2 Fact_Unit_Areas

**Description:** Surfaces locatives et nombre de parkings par lot par periode

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Prop_Unit_Code` | string | FK | Non | Cle etrangere vers Ref_Units |
| `Date Start` | date | | Non | Debut de la periode de validite |
| `Date End` | date | | Non | Fin de la periode de validite |
| `Contracted Area` | decimal | | Oui | Surface locative en metres carres |
| `Nb Parking` | decimal | | Oui | Nombre de places de parking |

**Requete source:** `trf_SQFTs`
**Grain:** Une ligne par lot par periode de validite
**Estimation lignes:** 5000+
**Masquee:** Oui

---

### 3.3 Fact_Lease_Options

**Description:** Options de sortie, renouvellement et achat pour les baux

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Prop_Lease_Seq_code` | string | FK | Non | Cle etrangere vers le bail |
| `Option Type` | string | | Non | Type d'option (Break, Renewal, Purchase) |
| `Option Expiration Date` | date | | Non | Date d'expiration de l'option |
| `Option Notice Date` | date | | Oui | Date limite pour exercer l'option |
| `Option Status` | string | | Oui | Statut actuel de l'option |
| `Option Initiator` | string | | Oui | Qui peut exercer l'option (Tenant, Landlord, Both) |
| `Option Renewal Type` | string | | Oui | Type de renouvellement |
| `Option Penalty` | decimal | | Oui | Montant de la penalite pour exercer l'option |
| `Option Description` | string | | Oui | Description de l'option |
| `Option Notes` | string | | Oui | Notes supplementaires |

**Requete source:** `trf_Options`
**Grain:** Une ligne par option par bail
**Estimation lignes:** 1000-5000
**Masquee:** Oui

---

### 3.4 Fact_FX_rates

**Description:** Taux de change pour conversion en EUR

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `From_Currency` | string | | Non | Code devise source |
| `To_Currency` | string | | Non | Devise cible (toujours 'eur') |
| `FX_Date` | date | | Non | Date du taux de change |
| `FX_Rate` | decimal | | Non | Valeur du taux de change |
| `Provider_Name` | string | | Oui | Nom du fournisseur de taux |
| `Rate_Type` | string | | Oui | Type de taux |

**Requete source:** `trf_FX_rates`
**Grain:** Une ligne par devise par date par fournisseur
**Estimation lignes:** 1000+

---

### 3.5 Fact_Security_Deposit

**Description:** Depots de garantie pour les baux

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Prop_Lease_Seq_Code` | string | FK | Non | Cle etrangere vers le bail |
| `Deposit_Amount` | decimal | | Non | Montant du depot |
| `From_Date` | date | | Oui | Debut de validite du depot |
| `To_Date` | date | | Oui | Fin de validite du depot |

**Requete source:** `trf_Security_Deposit`
**Grain:** Une ligne par depot par bail
**Estimation lignes:** 500-2000
**Masquee:** Oui

---

### 3.6 Fact_BankGuarantees

**Description:** Garanties bancaires pour les baux

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Prop_Lease_Seq_Code` | string | FK | Non | Cle etrangere vers le bail |
| `Bank guarantee` | decimal | | Non | Montant de la garantie |
| `From_Date` | date | | Oui | Debut de la garantie |
| `To_Date` | date | | Oui | Date d'expiration |
| `Issuing_Bank` | string | | Oui | Nom de la banque emettrice |

**Requete source:** `trf_BankGuarantees`
**Grain:** Une ligne par garantie par bail
**Estimation lignes:** 200-1000
**Masquee:** Oui

---

### 3.7 Fact_Free_Rents

**Description:** Periodes de franchise de loyer

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `ItemId` | string | FK | Non | Cle etrangere vers Ref_Leases |
| `Prop_Lease_Seq_Code` | string | | Non | Identifiant du bail |
| `Free_Rent_From` | date | | Non | Debut de la periode de franchise |
| `Free_Rent_To` | date | | Non | Fin de la periode de franchise |
| `Free_Rent_Amount` | decimal | | Oui | Montant de loyer exonere |

**Requete source:** `trf_Free_Rents`
**Grain:** Une ligne par periode de franchise par bail
**Estimation lignes:** 500-2000

---

### 3.8 Fact_Unit_BuiltAreas

**Description:** Surfaces construites par lot par periode

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Prop_Unit_Code` | string | FK | Non | Cle etrangere vers Ref_Units |
| `Date Start` | date | | Non | Debut de la periode de validite |
| `Date End` | date | | Non | Fin de la periode de validite |
| `Built Area` | decimal | | Oui | Surface construite en metres carres |

**Requete source:** `trf_BuiltSQFTs`
**Grain:** Une ligne par lot par periode de validite
**Estimation lignes:** 5000+
**Masquee:** Oui

---

### 3.9 Fact_UnitsXrefLeases

**Description:** References croisees lot-bail avec dates de validite

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `ItemId` | string | FK | Non | Cle etrangere vers Ref_Leases |
| `Prop_Unit_Code` | string | FK | Non | Cle etrangere vers Ref_Units |
| `Unit_Start_Date` | date | | Non | Date de debut d'occupation du lot |
| `Unit_End_Date` | date | | Non | Date de fin d'occupation du lot |
| `Amendment_sequence` | string | Calc | | Numero de sequence d'avenant |
| `Amendment_type` | string | Calc | | Type d'avenant |

**Requete source:** `trf_UnitsXrefLeases`
**Grain:** Une ligne par combinaison lot-bail par periode
**Estimation lignes:** 2000-10000
**Masquee:** Oui

---

### 3.10 Fact_Calendar

**Description:** Dimension temporelle pour analyse basee sur le temps (pas de relations directes)

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Date` | date | PK | Non | Date du calendrier |
| `Date Selector` | string | Calc | | "Today" ou format jj/MM/aaaa |

**Note:** Cette table n'a PAS de relations directes. Le filtrage par date utilise des patterns TREATAS ou FILTER en DAX.

**Grain:** Une ligne par date (sur 15 ans)
**Estimation lignes:** ~5500

---

### 3.11 Fact_Parking_rented

**Description:** Places de parking louees par lot

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `ItemId` | string | FK | Non | Cle etrangere vers Ref_Leases |
| `Prop_Unit_Code` | string | FK | Non | Cle etrangere vers Ref_Units |
| `Nb_Parking` | decimal | | Oui | Nombre de places de parking louees |
| `Lease_Move_In_Date` | date | Calc | | Date d'entree depuis Ref_Leases |
| `Lease_Move_Out_Date` | date | Calc | | Date de sortie depuis Ref_Leases |

**Requete source:** `trf_Parking_rented`
**Grain:** Une ligne par attribution parking par bail
**Estimation lignes:** 500-2000
**Masquee:** Oui

---

### 3.12 Fact_Deposit_Charges

**Description:** Details des charges de depot pour les baux francais

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `Prop_Lease_Seq_Code` | string | FK | Non | Cle etrangere vers le bail |
| `Charge_Amount` | decimal | | Non | Montant de la charge de depot |
| `Currency` | string | | Non | Code devise |
| `FX_Rate` | decimal | Calc | | Taux de change vers EUR |
| `Lease_Code` | string | Calc | | Code bail |

**Requete source:** `trf_Deposit_Charges`
**Grain:** Une ligne par charge de depot par bail
**Estimation lignes:** 500-2000
**Masquee:** Oui

---

### 3.13 Fact_Unit_Move_out

**Description:** Evenements de sortie des lots pour filtrage des baux actifs

| Colonne | Type | Cle | Nullable | Description |
|---------|------|-----|----------|-------------|
| `ItemId` | string | FK | Non | Cle etrangere vers Ref_Leases |
| `Unit_Move_out_Date` | date | | Non | Date de sortie |

**Requete source:** `trf_Unit_Move_out`
**Grain:** Une ligne par evenement de sortie
**Estimation lignes:** 500-2000
**Masquee:** Oui

---

## 4. Relations

```
+-------------------------+
|  Ref_Legal_Entities     |
|   Legal entity Code     |<-------------+
+-------------------------+              |
                                         | plusieurs-a-un
+-------------------------+              |
|      Ref_Assets         |--------------+
|      Asset Code         |<-------------+
+-------------------------+              |
                                         | plusieurs-a-un
+-------------------------+              |
|      Ref_Units          |--------------+
|    Prop_Unit_Code       |<-------------+
+-------------------------+              |
                                         | plusieurs-a-un
+-------------------------+              |
|      Ref_Leases         |--------------+
|        ItemId           |<-------------+----------------+
+-------------------------+              |                |
                                         | plusieurs-a-un | plusieurs-a-un
                                         | (bidirectionnel)|
+-------------------------+              | +---------------------------+
|  Fact_Lease_Schedule    |--------------+ |     Fact_Free_Rents       |
+-------------------------+                +---------------------------+
```

| Relation | Table Source | Table Cible | Cardinalite | Filtre Croise |
|----------|--------------|-------------|-------------|---------------|
| Entite vers Actifs | Ref_Assets | Ref_Legal_Entities | Plusieurs-a-Un | Simple |
| Actifs vers Lots | Ref_Units | Ref_Assets | Plusieurs-a-Un | Simple |
| Lots vers Baux | Ref_Leases | Ref_Units | Plusieurs-a-Un | Simple |
| Baux vers Echeancier | Fact_Lease_Schedule | Ref_Leases | Plusieurs-a-Un | **Bidirectionnel** |
| Baux vers Franchises | Fact_Free_Rents | Ref_Leases | Plusieurs-a-Un | Simple |

---

## 5. Mesures

### 5.1 Mesures Helper de Contexte

| Mesure | Description |
|--------|-------------|
| `_ctx_Date` | Retourne la date selectionnee ou TODAY() |
| `_ctx_ItemId` | Retourne l'ItemId actuel du contexte de filtre |
| `_ctx_Prop_Lease_Seq` | Retourne le Prop_Lease_Seq_Code actuel |
| `_ctx_IsVacancy` | Retourne VRAI si le bail actuel est une vacance |

### 5.2 Mesures de Surface

| Index | Mesure | Unite | Description |
|-------|--------|-------|-------------|
| 2 | `Rentable area (sqm)` | m2 | Surface locative totale en metres carres |
| 3 | `Nb Parking (u)` | unites | Nombre de places de parking |
| 53 | `Built Area (sqm)` | m2 | Surface construite totale en metres carres |

### 5.3 Mesures de Loyer

| Index | Mesure | Unite | Description |
|-------|--------|-------|-------------|
| 4 | `Rent (EUR/month)` | EUR/mois | Loyer mensuel |
| 6 | `Service Charges (EUR/month)` | EUR/mois | Charges mensuelles |
| 10 | `Annual Rent (EUR/year)` | EUR/an | Loyer annuel total en EUR |
| 11 | `Annual Rent (EUR/sqm/year)` | EUR/m2/an | Loyer annuel au metre carre |
| 12 | `Annual Service Charges (EUR/year)` | EUR/an | Charges annuelles totales |
| 13 | `Annual Service Charges (EUR/sqm/year)` | EUR/m2/an | Charges au metre carre |
| 14 | `Annual Gross Rent (EUR/year)` | EUR/an | Loyer brut (loyer + charges) |
| 15 | `Annual Gross Rent (EUR/sqm/year)` | EUR/m2/an | Loyer brut au metre carre |
| 45 | `Invoice Frequency` | - | Frequence de facturation |

### 5.4 Mesures d'Indexation

| Index | Mesure | Description |
|-------|--------|-------------|
| 22 | `CPI Index` | Code de l'indice d'indexation |
| 23 | `Last Index Value` | Derniere valeur d'indice appliquee |
| 25 | `Rent before last indexation (EUR/year)` | Loyer annuel avant derniere indexation |
| 26 | `Last indexation date` | Date de la derniere indexation |
| 28 | `Last rent increase (EUR/year)` | Montant de la derniere augmentation |
| 29 | `Next Indexation date` | Date de la prochaine indexation |
| 30 | `Next Indexation month` | Mois de la prochaine indexation |
| 47 | `Index Method` | Methode de calcul de l'indexation |
| 50 | `CPI Index Name` | Nom complet de l'indice d'indexation |

### 5.5 Mesures d'Options

| Index | Mesure | Description |
|-------|--------|-------------|
| 31 | `Next Break Option Date` | Prochaine date d'option de sortie |
| 32 | `Remaining duration until break` | Jours jusqu'a la prochaine option de sortie |
| 33 | `Remaining duration until end` | Jours jusqu'a la fin du bail |
| 34 | `Option Type` | Type d'option |
| 35 | `Option Initiator` | Qui peut exercer l'option |
| 36 | `Option Renewal Type` | Type de renouvellement |
| 37 | `Option Notice Date` | Date limite de notification |
| 38 | `Option Expiration Date` | Date d'expiration de l'option |

### 5.6 Mesures de Garanties

| Index | Mesure | Unite | Description |
|-------|--------|-------|-------------|
| 41 | `Deposit amount (EUR)` | EUR | Montant du depot de garantie |
| 42 | `Bank guarantee (EUR)` | EUR | Montant de la garantie bancaire |
| 43 | `Bank guarantee Expiration date` | - | Date d'expiration de la garantie |
| 44 | `Issuing Bank` | - | Nom de la banque emettrice |

### 5.7 Mesures WALT/WALB

| Index | Mesure | Unite | Description |
|-------|--------|-------|-------------|
| 39 | `Compound WALB` | annees | Duree moyenne ponderee jusqu'a option de sortie |
| 40 | `Compound WALT` | annees | Duree moyenne ponderee jusqu'a fin de bail |

### 5.8 Mesures de Metadonnees

| Index | Mesure | Description |
|-------|--------|-------------|
| 51 | `Lease Start Date` | Date de debut effective du bail |
| 52 | `Lease Term` | Duree du bail ou 'Tacit renewal' |

---

## 6. Identifiants Cles

| Identifiant | Format | Exemple | Utilise dans |
|-------------|--------|---------|--------------|
| `ItemId` | AssetCode_LeaseCode_Sequence_UnitCode | `dekor001_T12345_1_UNIT01` | Ref_Leases, Fact_Lease_Schedule, Fact_Free_Rents |
| `Prop_Lease_Seq_Code` | AssetCode_LeaseCode_Sequence | `dekor001_T12345_1` | Ref_Leases, Fact_Lease_Schedule, Fact_Lease_Options, Fact_Security_Deposit, Fact_BankGuarantees |
| `Prop_Unit_Code` | AssetCode_UnitCode | `dekor001_UNIT01` | Ref_Units, Ref_Leases, Fact_Unit_Areas, Fact_Parking_rented |

---

*Genere depuis schema/data_dictionary.yaml*
*Derniere mise a jour: 15 janvier 2026*
