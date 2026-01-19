# Règles Métier - État Locatif

> Version Francaise | [English Version](BUSINESS_RULES.md)

Ce document décrit les règles de calcul et la logique métier implémentées dans le modèle Power BI.

**Documentation associée :**
- [Power Query ETL](../etl/POWER_QUERY_FR.md) - Logique de transformation des données
- [Surveillance des Erreurs](../quality/SURVEILLANCE_ERREURS.md) - Contrôles qualité et gestion des erreurs

---

## Table des matières

1. [Sélection des baux actifs](#1-sélection-des-baux-actifs)
2. [Calcul des loyers](#2-calcul-des-loyers)
3. [Gestion de la vacance](#3-gestion-de-la-vacance)
4. [Durée du bail et reconduction tacite](#4-durée-du-bail-et-reconduction-tacite)
5. [Indexation des loyers](#5-indexation-des-loyers)
6. [Options de bail](#6-options-de-bail)
7. [WALT et WALB](#7-walt-et-walb)
8. [Garanties et dépôts](#8-garanties-et-dépôts)
9. [Conversion de devises](#9-conversion-de-devises)
10. [Franchises et paliers de loyer](#10-franchises-et-paliers-de-loyer)

---

## 1. Sélection des baux actifs

### Mesure : `Is_Selected_lease_measure`

Un bail est considéré comme **actif** à une date donnée si :

```
Bail actif =
    (Bail dans échéancier à la date OU Parking loué à la date OU Move-in futur)
    ET NON (Unit move-out passé)
    ET NON (Lease move-out passé)
    ET NON (Actif vendu)
```

### Critères détaillés

| Critère | Condition |
|---------|-----------|
| **Échéancier actif** | `Unit_Start_Date <= Date` ET `Unit_End_Date >= Date` |
| **Move-out unité** | `Unit_Move_out_Date < Date` → Exclu |
| **Move-out bail** | `Lease_Move_Out_Date <= Date` → Exclu |
| **Cession d'actif** | `Date >= Disposition_Asset_Date` → Exclu |
| **Move-in futur** | `Lease_Move_In_Date <= Date` ET `Lease_Start_Date_Amendment >= Date` → Inclus |

### Gestion des amendements

En cas de plusieurs amendements sur un même bail/unité, seul l'amendement avec la **séquence maximale** est retenu :

```
MaxAmendSeq = MAX(Amendment_sequence)
    WHERE Lease_Code & Prop_Unit_Code = Current
```

---

## 2. Calcul des loyers

### 2.1 Loyer annuel

**Mesure :** `Annual Rent (€/year)`

```
Loyer annuel =
    SOMME(
        Fact_Lease_Schedule[Annual_Amount_cur] × Fact_Lease_Schedule[FX_Rate]
    )
    WHERE Charge_Type = "Rent Charges"
    AND ligne active à la date
```

### 2.2 Charges annuelles

**Mesure :** `Annual Service Charges (€/year)`

```
Charges annuelles =
    SOMME(
        Fact_Lease_Schedule[Annual_Amount_cur] × Fact_Lease_Schedule[FX_Rate]
    )
    WHERE Charge_Type = "Service Charges"
    AND ligne active à la date
```

### 2.3 Loyer brut

**Mesure :** `Annual Gross Rent (€/year)`

```
Loyer brut = Loyer annuel + Charges annuelles
```

### 2.4 Loyers mensuels

```
Loyer mensuel = Loyer annuel / 12
Charges mensuelles = Charges annuelles / 12
```

### 2.5 Loyers au m²

```
Loyer €/m²/an = Loyer annuel / Surface locative
Loyer €/m²/mois = Loyer mensuel / Surface locative
```

**Note :** Si pas de surface (parking uniquement), division par nombre de parkings.

### 2.6 Lignes actives vs futures

Le modèle distingue deux types de lignes :

| Type | Condition |
|------|-----------|
| **Scheduled** | `Rent_Increase_Start_Date <= Date` ET `Rent_Increase_End_Date >= Date` |
| **Future** | `Lease_Move_In_Date <= Date` ET `Rent_Increase_Start_Date > Date` ET pas déjà dans Scheduled |

Les deux sont additionnées pour obtenir le loyer total.

---

## 3. Gestion de la vacance

### Définition

Une unité est **vacante** si :

```
Vacance = Unité disponible (dans Fact_Unit_Areas)
          ET NON louée (pas dans Fact_UnitsXrefLeases actif)
          ET NON parking loué (pas dans Fact_Parking_rented actif)
```

### Identification

Les baux de vacance sont identifiés par :
- `ItemId` contient "VACANCY"
- `Lease Name` = "VACANCY"

### Calcul de la vacance parking

```
Parking vacant = Parking total (Fact_Unit_Areas) - Parking loué (Fact_Parking_rented)
```

Un ItemId de vacance parking est affiché si :
- `Nb_Parking_All > Nb_Parking_Rented`
- ET `ItemId` contient "VACANCY"

---

## 4. Durée du bail et reconduction tacite

### 4.1 Date de début du bail

**Mesure :** `Lease Start Date`

```
Date début =
    SI existe Renewal (Amendment Type = "Renewal") avec Start_Date <= Date
        ALORS MAX(Lease_Start_Date_Amendment) du Renewal
    SINON MIN(Lease_Start_Date_Amendment) de l'Original Lease
```

### 4.2 Durée du bail

**Mesure :** `Lease Term`

```
SI Lease_End_Date est vide ET Lease_Code ≠ "VACANCY"
    ALORS "Tacit renewal"
SINON
    Durée = DATEDIFF(Lease_Start_Date, Lease_End_Date + 1, MONTH)
    Années = QUOTIENT(Durée, 12)
    Mois = MOD(Durée, 12)
    Format: "X years Y months"
```

### 4.3 Reconduction tacite (France)

En France, certains baux commerciaux sont à **reconduction tacite** :
- Pas de date de fin définie
- Le bail se renouvelle automatiquement
- Affiché comme "Tacit renewal" dans le Lease Term

---

## 5. Indexation des loyers

### 5.1 Indices supportés

| Code | Nom | Pays |
|------|-----|------|
| ILC | Indice des Loyers Commerciaux | France |
| ILAT | Indice des Loyers des Activités Tertiaires | France |
| ICC | Indice du Coût de la Construction | France |
| IPC | Indice des Prix à la Consommation | Multi |

### 5.2 Informations d'indexation

**Mesures :**

| Mesure | Description |
|--------|-------------|
| `CPI Index` | Code de l'indice (ILC, ILAT, etc.) |
| `CPI Index Name` | Nom complet de l'indice |
| `Index Method` | Méthode de calcul |
| `Last Index Value` | Dernière valeur de l'indice appliquée |
| `Last indexation date` | Date de la dernière indexation |
| `Next Indexation date` | Date de la prochaine indexation |
| `Next Indexation month` | Mois de la prochaine indexation |

### 5.3 Logique de sélection

Pour un bail donné, l'indexation affichée est :

```
SI existe indexation future (Next_Indexation_date >= Date)
    ALORS prendre la plus proche dans le futur
SINON
    prendre la plus récente dans le passé
```

---

## 6. Options de bail

### 6.1 Types d'options

| Type | Description |
|------|-------------|
| **Break Option** | Option de résiliation anticipée |
| **Renewal Option** | Option de renouvellement |
| **Purchase Option** | Option d'achat |

### 6.2 Mesures

| Mesure | Description |
|--------|-------------|
| `Next Break Option Date` | Date de la prochaine option (MIN des options futures) |
| `Option Type` | Type de l'option |
| `Option Initiator` | Qui peut exercer (Tenant/Landlord/Both) |
| `Option Renewal Type` | Type de renouvellement |
| `Option Notice Date` | Date limite de notification |
| `Option Expiration Date` | Date d'expiration de l'option |

### 6.3 Durées résiduelles

```
Remaining duration until break = DATEDIFF(Date, Next_Break_Option_Date, DAY)
Remaining duration until end = DATEDIFF(Date, Lease_End_Date ou Lease_Move_Out_Date, DAY)
```

---

## 7. WALT et WALB

### 7.1 Définitions

| Métrique | Signification | Calcul |
|----------|---------------|--------|
| **WALT** | Weighted Average Lease Term | Durée moyenne pondérée jusqu'à fin de bail |
| **WALB** | Weighted Average Lease to Break | Durée moyenne pondérée jusqu'à option de sortie |

### 7.2 Formules

**Compound WALT :**
```
WALT = (Remaining_duration_until_end / 360) × Rent_Ratio
```

**Compound WALB :**
```
WALB = (Remaining_duration_until_break / 360) × Rent_Ratio
```

Où :
```
Rent_Ratio = Loyer_annuel_ItemId / Loyer_annuel_Lease
```

### 7.3 Agrégation

Pour obtenir le WALT/WALB d'un portefeuille :
```
WALT_Portfolio = SOMME(Compound_WALT de chaque bail)
WALB_Portfolio = SOMME(Compound_WALB de chaque bail)
```

**Note :** Les baux de vacance (VACANCY) sont exclus du calcul.

---

## 8. Garanties et dépôts

### 8.1 Dépôt de garantie

**Mesure :** `Deposit amount (€)`

Sources de données :
1. `Fact_Deposit_Charges` (France) - Type "Deposit Charges"
2. `Fact_Security_Deposit` (Autres pays)
3. `Fact_Deposit_Charges` - Type "Cautions Charges"

```
Dépôt = (Deposit_France OU Deposit_Other + Cautions) × Rent_Ratio_per_lease
```

### 8.2 Garantie bancaire

**Mesure :** `Bank guarantee (€)`

```
Garantie = SOMME(Fact_BankGuarantees[Bank guarantee] × FX_Rate) × Rent_Ratio
    WHERE From_Date <= Date ET To_Date >= Date
```

### 8.3 Informations complémentaires

| Mesure | Description |
|--------|-------------|
| `Bank guarantee Expiration date` | Date d'expiration de la garantie |
| `Issuing Bank` | Banque émettrice |

---

## 9. Conversion de devises

### 9.1 Devise de base

Toutes les valeurs monétaires sont converties en **EUR**.

### 9.2 Taux de change (FX_Rate)

**Colonnes calculées dans :**
- `Fact_Lease_Schedule[FX_Rate]`
- `Fact_Free_Rents[FX_Rate]`
- `Fact_Deposit_Charges[FX_Rate]`

### 9.3 Algorithme FX_Rate

Le calcul du FX_Rate suit cet algorithme :

```
Étape 1: SI devise = "eur" ALORS retourner 1
         (Pas de conversion nécessaire pour EUR)

Étape 2: Filtrer Fact_FX_rates par :
         - From_Currency = devise courante
         - Provider_Name = Rate_provider (si spécifié)
         - Rate_Type = Rate_Type (si spécifié)

Étape 3: Trouver le taux le plus récent DANS la période de charge :
         - FX_Date >= Rent_Increase_Start_Date
         - FX_Date <= Rent_Increase_End_Date
         - Prendre MAX(FX_Date) de cet ensemble filtré

Étape 4: Si aucun taux dans la période, utiliser le FALLBACK :
         - Prendre le dernier taux disponible (MAX FX_Date global)

Étape 5: Retourner le FX_Rate pour la date sélectionnée
```

### 9.4 Priorité de sélection du taux

| Priorité | Condition | Action |
|----------|-----------|--------|
| 1 | Devise = EUR | Retourner 1 |
| 2 | Taux existe dans la période | Utiliser le taux le plus récent de la période |
| 3 | Pas de taux dans la période | Utiliser le dernier taux disponible |
| 4 | Aucun taux trouvé | Retourner BLANK (condition d'erreur) |

### 9.5 Devises supportées

| Code | Devise |
|------|--------|
| EUR | Euro |
| GBP | Livre Sterling |
| CHF | Franc Suisse |
| USD | Dollar US |

### 9.6 Source des taux de change

Les taux de change proviennent de la table `Fact_FX_rates` avec les colonnes :
- `From_Currency` - Code devise source
- `To_Currency` - Toujours "eur"
- `FX_Date` - Date du taux
- `FX_Rate` - Valeur du taux de change
- `Provider_Name` - Fournisseur du taux (filtre optionnel)
- `Rate_Type` - Type de taux (filtre optionnel)

---

## 10. Franchises et paliers de loyer

### 10.1 Franchises de loyer (Free Rent)

**Mesure :** `_Free_Rent_measures`

Périodes pendant lesquelles le locataire ne paie pas de loyer.

| Donnée | Description |
|--------|-------------|
| `Free Rent From` | Date de début de la franchise |
| `Free Rent To` | Date de fin de la franchise |
| `Free Rent Amount` | Montant de la franchise (€) |

**Affichage :** Jusqu'à 3 périodes de franchise par bail (Free_Rent_1, Free_Rent_2, Free_Rent_3).

### 10.2 Paliers de loyer (Step Rent)

**Mesure :** `_Step_Rent_measures`

Augmentations programmées du loyer (hors indexation).

| Donnée | Description |
|--------|-------------|
| `Step Rent From` | Date de début du palier |
| `Step Rent To` | Date de fin du palier |
| `Step Rent Amount` | Montant du palier (€/an) |

**Logique :**
```
Paliers futurs = Lignes WHERE
    Rent_Increase_Start_Date > Date_fin_période_active
    ET Rent_Indexation_Increase = BLANK (pas d'indexation)
    ET Charge_Type = "Rent Charges"
```

**Affichage :** Jusqu'à 3 paliers par bail (Step_Rent_1, Step_Rent_2, Step_Rent_3).

---

## Annexe : Glossaire

| Terme | Définition |
|-------|------------|
| **ItemId** | Identifiant unique : `AssetCode_LeaseCode_UnitCode` |
| **Prop_Lease_Seq_Code** | Code : `PropertyCode_LeaseCode_AmendmentSequence` |
| **Prop_Unit_Code** | Code : `PropertyCode_UnitCode` |
| **Amendment** | Avenant au bail (Original, Renewal, Modification) |
| **Move-in** | Date d'entrée du locataire |
| **Move-out** | Date de sortie du locataire |
| **Rent Charges** | Loyer principal |
| **Service Charges** | Charges locatives |
| **Tacit Renewal** | Reconduction tacite du bail |

---

## Annexe : Schéma de décision - Bail actif

```
                    ┌─────────────────┐
                    │ Bail candidat   │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │ Actif vendu ?   │
                    └────────┬────────┘
                        OUI  │  NON
                    ┌────────┴────────┐
                    │                 │
              ┌─────▼─────┐   ┌───────▼───────┐
              │  EXCLU    │   │ Move-out      │
              └───────────┘   │ effectué ?    │
                              └───────┬───────┘
                                  OUI │  NON
                              ┌───────┴───────┐
                              │               │
                        ┌─────▼─────┐ ┌───────▼───────┐
                        │  EXCLU    │ │ Dans          │
                        └───────────┘ │ échéancier ?  │
                                      └───────┬───────┘
                                          OUI │  NON
                                      ┌───────┴───────┐
                                      │               │
                                ┌─────▼─────┐ ┌───────▼───────┐
                                │  INCLUS   │ │ Move-in       │
                                └───────────┘ │ futur ?       │
                                              └───────┬───────┘
                                                  OUI │  NON
                                              ┌───────┴───────┐
                                              │               │
                                        ┌─────▼─────┐ ┌───────▼───────┐
                                        │  INCLUS   │ │ Parking       │
                                        └───────────┘ │ loué ?        │
                                                      └───────┬───────┘
                                                          OUI │  NON
                                                      ┌───────┴───────┐
                                                      │               │
                                                ┌─────▼─────┐ ┌───────▼───────┐
                                                │  INCLUS   │ │    EXCLU      │
                                                └───────────┘ └───────────────┘
```

---

*Document créé le 14 janvier 2026*
*Dernière mise à jour : 14 janvier 2026*
