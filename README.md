<!-- boardrepo-badge:v1 -->
[![View on BoardRepo](https://boardrepo.com/badge/github.svg?v=2)](https://boardrepo.com/b/d6b671e2-3d8e-48fa-899f-fd90f7045653?ref=github-readme)
<!-- /boardrepo-badge:v1 -->

# KinetiCoreDC Light

![MCU](https://img.shields.io/badge/MCU-STM32G070CBT6-03234B?style=flat-square&logo=stmicroelectronics)
![Driver](https://img.shields.io/badge/Driver-DRV8874PWPR-CC0000?style=flat-square&logo=texasinstruments)
![Variant](https://img.shields.io/badge/Variant-Light%20%2F%20Compact-2EA44F?style=flat-square)
![EDA](https://img.shields.io/badge/KiCad-10.0-314CB0?style=flat-square&logo=kicad)
[![KiLaunch Hardware CI](https://github.com/axpaul/KinetiCoreDC-Light/actions/workflows/kibot.yml/badge.svg)](https://github.com/axpaul/KinetiCoreDC-Light/actions/workflows/kibot.yml)
[![Portail Fabrication & iBoM](https://img.shields.io/badge/GitHub%20Pages-iBoM%20%7C%20Sch%C3%A9ma%20%7C%20Gerbers-2f81f7?style=flat-square)](https://axpaul.github.io/KinetiCoreDC-Light/)
![License](https://img.shields.io/badge/License-CERN--OHL--S--2.0-blue?style=flat-square)

🌐 **Langue / Language :** [🇫🇷 Français](README.md) | [🇬🇧 English](README.en.md)

> **Livrables publics (générés automatiquement par [KiLaunch](https://github.com/axpaul/KiLaunch))** :  
> [Portail complet (iBoM interactive, rendus 3D, stock JLCPCB/LCSC, Gerbers)](https://axpaul.github.io/KinetiCoreDC-Light/) · [Schéma PDF](https://axpaul.github.io/KinetiCoreDC-Light/Schematic/KinetiCoreDC-Light-schematic.pdf) · [iBoM interactive](https://axpaul.github.io/KinetiCoreDC-Light/BOM/KinetiCoreDC-Light-ibom.html) · [Datasheets locales](Document/Datasheet/README.md)

---

**KinetiCoreDC Light** est la **version minimale et compacte** du contrôleur de moteur DC durci **[KinetiCoreDC](https://github.com/axpaul/KinetiCoreDC)**. Conçue pour réduire au maximum l'encombrement PCB et le coût de nomenclature (BOM), cette variante conserve l'étage de puissance protégé, le pont en H `DRV8874`, les entrées de commande opto-isolées et le retour d'encodeur incrémental, tout en supprimant les bus périphériques encombrants de la version complète. Développé par **Paul Miailhe** pour **Berry Rocket**.

© 2025/2026 - **Paul Miailhe** (*Berry Rocket*).  
This material is licensed under the **CERN Open Hardware Licence Version 2 - Strongly Reciprocal (CERN-OHL-S)**. $\rightarrow$ [LICENSE](LICENSE)

> **🚧 Statut du projet (Rev V1) :** Schéma validé (`ERC 0 erreur`) ✅ · BOM & codes LCSC standardisés ✅ · Datasheets réunies ✅ · Placement & routage PCB en cours 🚧 · Fabrication & bring-up ⏳

---

## 1. Différences avec le dépôt officiel `KinetiCoreDC`

Cette édition **Light** cible les intégrations embarquées à forte contrainte de volume où un pilotage PWM/RC local avec retour incrémental suffit :

| Fonction / Bloc | [KinetiCoreDC (Officiel)](https://github.com/axpaul/KinetiCoreDC) | KinetiCoreDC Light (Ce dépôt) |
| :--- | :---: | :---: |
| **Protection alim (`LTC4365` + 2× `SiS412DN`) & LDO `3,3 V`** | ✅ Inclus | ✅ **Conservé** |
| **Driver moteur `DRV8874PWPR` ($6\text{ A}$ crête) + mesure `IPROPI`** | ✅ Inclus | ✅ **Conservé** |
| **Entrées opto-isolées PWM / GPIO (`ACPL-064L-500E`)** | ✅ Inclus | ✅ **Conservé** (double canal dans 1 SO-8) |
| **Encodeur quadrature incrémental A/B (`TIM3` + `SN74LVC2G17`)** | ✅ Inclus | ✅ **Conservé** |
| **Fins de course (`2×` contact sec filtré + `SN74LVC2G17`)** | ✅ Inclus | ✅ **Conservé** |
| **Debug SWD (`Tag-Connect TC2030`) + Diag UART TX (`J8`)** | ✅ Inclus | ✅ **Conservé** (format 6 pts compact) |
| **IHM embarquée (LED RGB, buzzer piézo, LEDs sens moteur)** | ✅ Inclus | ✅ **Conservé** |
| **Sortie puissance moteur & `VM`** | Connecteur `XT30PW-M` | 🔧 **Pads à souder directs** (`OUTA` / `OUTB` / `VM`) |
| **Bus terrain différentiel RS-485 (`THVD1400D` + `SM712`)** | ✅ Inclus | ❌ **Retiré** (gain de surface PCB) |
| **Port capteur absolu SPI2 / I²C1 (`AS5047P` / `AS5600`)** | ✅ Inclus | ❌ **Retiré** (gain de surface PCB) |

---

## 2. Vue d'ensemble & Applications

Articulée autour d'un microcontrôleur **STM32G070CBT6** (ARM Cortex-M0+ @ $64\text{ MHz}$, horloge interne HSI) et d'un pont en H intégré **DRV8874PWPR**, la carte intègre l'essentiel de l'électronique de puissance, de protection et de conditionnement nécessaire au pilotage précis d'un actionneur DC :

- **Actionneur PWM / RC durci ou redondant :** Pilotage par consigne PWM ou impulsion RC ($1\text{–}2\text{ ms}$) via un double optocoupleur haute vitesse (`ACPL-064L-500E`, 10 MBd) autorisant une voie de commande secondaire de secours.
- **Asservissement compact en boucle fermée :** Régulation PID en position, vitesse ou couple grâce au décodage quadrature matériel (`TIM3`), à la prise d'origine (*homing*) sur butées mécaniques et à la mesure de courant moteur (`IPROPI`).

---

## 3. Caractéristiques électriques

L'étage d'entrée est dimensionné pour une alimentation sur batterie **LiPo 2S ou 3S** (ou source DC régulée). Un contrôleur **LTC4365TS8** associé à deux MOSFETs N-Channel tête-bêche (**SiS412DN**) assure la coupure matérielle en cas de sous-tension, surtension ou inversion de polarité, tandis qu'une diode TVS **SMBJ15CA** protège le régulateur $+3{,}3\text{ V}$ contre les transitoires.

| Paramètre | Symbole | Min | Typ | Max | Unité | Conditions / Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Tension d'entrée** | $V_{\text{IN}}$ | $5{,}90$ | $7{,}4\text{–}11{,}1$ | **$14{,}75$** | $\text{V}$ | Compatible LiPo 2S ($8{,}4\text{ V}$) et 3S ($12{,}6\text{ V}$) |
| **Tenue inversion polarité** | $V_{\text{REV}}$ | **$-40$** | — | — | $\text{V}$ | Blocage par N-MOSFETs tête-bêche |
| **Seuil sous-tension (coupure)** | $V_{\text{UVLO}}$ | — | $5{,}90$ | — | $\text{V}$ | Enclenchement à $6{,}20\text{ V}$ (config. défaut) |
| **Seuil surtension (coupure)** | $V_{\text{OVLO}}$ | — | **$14{,}75$** | — | $\text{V}$ | Réarmement à $14{,}01\text{ V}$ (TVS `SMBJ15CA`) |
| **Courant moteur régulé** | $I_{\text{TRIP}}$ | — | **$4{,}58$** | **$4{,}58$** | $\text{A}$ | $V_{\text{REF}} = 2{,}50\text{ V}$, $R_{\text{IPROPI}} = 1{,}2\text{ k}\Omega$ (continu ~2,5–3 A thermique) |
| **Courant moteur crête** | $I_{\text{PEAK}}$ | — | — | **$6{,}0$** | $\text{A}$ | Limite silicium `DRV8874` |
| **Puissance d'entrée** | $P_{\text{IN}}$ | — | $50{,}8$ | $67{,}5$ | $\text{W}$ | À $I_{\text{TRIP}} = 4{,}58\text{ A}$ (jusqu'à $88{,}5\text{ W}$ crête à $6\text{ A}$) |
| **Rail logique** | $V_{\text{3V3}}$ | $3{,}28$ | $3{,}30$ | $3{,}32$ | $\text{V}$ | Précision $\pm 0{,}4\text{ \%}$ (`MCP1703A`, boîtier SOT-223) |
| **Courant disponible $+3{,}3\text{ V}$** | $I_{\text{OUT(3V3)}}$ | — | — | **$250$** | $\text{mA}$ | Total carte ($\approx 50\text{ mA}$) + encodeur externe |
| **Courant de veille** | $I_{\text{SHDN}}$ | — | — | **$< 10$** | $\mu\text{A}$ | Broche `SHDN_EXT` tirée à `GND` |

> **Ajustement des seuils & choix moteur (`R23`) :** La fenêtre UVLO/OVLO est adaptable (LiPo 2S/3S) via le pont diviseur `R35–R37` sur `Power.kicad_sch`. Le seuil matériel $I_{\text{TRIP}}$ du `DRV8874` se règle via `R23` (`R_IPROPI`, avec $V_{\text{REF}} = 2{,}50\text{ V}$) :
> - `2,49 kΩ` → **$2{,}21\text{ A}$** (`1,13 V/A`) : petits moteurs (`N20`, `JGB37-520`, `JGY-370`)
> - `1,2 kΩ` *(défaut)* → **$4{,}58\text{ A}$** (`0,55 V/A`) : polyvalent jusqu'aux moteurs couple élevé (`JGA25-370`, `JGB37-555`)
> - `1,0 kΩ` → **$5{,}50\text{ A}$** (`0,455 V/A`) : pics jusqu'à `5,5 A` (`5840-31ZY`, limite continue thermique ~`2,5–3 A` à gérer en firmware via `ADC1_IN10`)

---

## 4. Interfaces & Connectique

Toutes les entrées/sorties externes conservées bénéficient des mêmes protections contre les décharges électrostatiques (ESD), les inversions de câblage et le bruit de découpage moteur ($32\text{ kHz}$). Le départ d'alimentation $+3{,}3\text{ V}$ vers l'encodeur (`J9`) est protégé par une résistance série de $22\ \Omega$, tandis que les signaux logiques sont filtrés matériellement puis remis en forme par des buffers triggers de Schmitt non-inverseurs (**SN74LVC2G17DBV**).

| Connecteur | Interface | Signal / Protocole | Conditionnement & Protection | Compatibilité |
| :--- | :--- | :--- | :--- | :--- |
| **`J1`** | `XT30PW-M` (2 pts) | Puissance entrée $V_{\text{IN}}$ | TVS `SMBJ15CA`, N-MOSFETs `SiS412DN` | Batterie LiPo 2S–3S ($15\text{ A}$ cont.) |
| **`J2`** | `TC2030-NL` (6 pts) | SWD (`SWDIO`/`SWCLK`) + `NRST` | Empreinte sans composants (2×3) | ST-LINK/V3 (flash & debug) |
| **`J3` / `J4` / `J11`** | Pads `SolderTab` (`2,6×4,2 mm`) | Sorties moteur `OUTA` / `OUTB` + rail `VM` | LEDs antiparallèles sens/PWM ($2\text{ k}\Omega$) | Moteur DC à balais (fils soudés) |
| **`J5` / `J6`** | `JST-GH` (2 pts) | $2\times$ Fins de course (`TRIG1` / `TRIG2`) | `USBLC6-2SC6`, pull-up $2{,}2\text{ k}\Omega$, RC ($160\text{ Hz}$) + Schmitt | Butées mécaniques Min / Max |
| **`J7`** | `JST-GH` (3 pts) | Activation carte (`SHDN_EXT`) + LED $+3{,}3\text{ V}$ ($470\ \Omega$) | Pull-up $510\text{ k}\Omega$ vers $V_{\text{IN}}$ (`LTC4365`) | Interrupteur marche / veille |
| **`J8`** | `JST-GH` (4 pts) | `MCU_FAULT`, `DIAG_TX` (`USART2`), `POWER_FAULT` | `SN74LVC2G17`, $100\ \Omega$, `USBLC6-2SC6` + `LTC4365 ~FAULT` | Supervision & diagnostic série |
| **`J9`** | `JST-GH` (4 pts) | Encodeur quadrature A/B ($3{,}3\text{–}5\text{ V}$) | `USBLC6-2SC6`, $+3{,}3\text{ V}$ ($22\ \Omega$), RC ($160\text{ kHz}$) + Schmitt | Encodeurs incrémentaux à effet Hall |
| **`J10`** | `JST-GH` (4 pts) | $2\times$ PWM / GPIO isolés ($3{,}3\text{–}5\text{ V}$) | Optocoupleur double `ACPL-064L-500E`, `180 Ω + 470 Ω`, `ESD5Z3.3T1G` | Consigne PWM/RC, voie redondante |

### Brochage détaillé des connecteurs (Pinout)

| Connecteur | Pin 1 | Pin 2 | Pin 3 | Pin 4 | Pin 5 | Pin 6 | Notes de câblage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`J2`** (`TC2030-NL`) | `+3V3` | `SWDIO` | `NRST` | `SWCLK` | `GND` | `NC` (`SWO`) | Empreinte SWD 6 broches sans pattes |
| **`J5`** (Butée 1) | `TRIG1` | `GND` | — | — | — | — | Contact sec vers `GND` (pull-up interne `2,2 kΩ`) |
| **`J6`** (Butée 2) | `TRIG2` | `GND` | — | — | — | — | Contact sec vers `GND` (pull-up interne `2,2 kΩ`) |
| **`J7`** (Marche/Veille) | `LED +3V3` (`470 Ω`) | `SHDN_EXT` | `GND` | — | — | — | ⚠️ **Ne pas relier Pin 1 à Pin 2** : mettre Pin 2 à `GND` pour couper, laisser flottant pour allumer |
| **`J8`** (Diag & Défauts) | `MCU_FAULT_EXT` | `DIAG_TX_EXT` | `POWER_FAULT_EXT` | `GND` | — | — | `DIAG_TX` = `USART2_TX` 3,3 V ; `POWER_FAULT` = drain ouvert (`LTC4365`) |
| **`J9`** (Encodeur) | `+3V3` (`22 Ω`) | `ENC_A` | `ENC_B` | `GND` | — | — | Souder `R2`/`R11` (`2,2 kΩ`, `DNP` par défaut) pour un encodeur collecteur ouvert |
| **`J10`** (Opto PWM) | `OPTO1_P` (+) | `OPTO1_N` (−) | `OPTO2_P` (+) | `OPTO2_N` (−) | — | — | Fermer le pont à souder **`JP1`** pour mettre `OPTO1_N` et `OPTO2_N` en commun |

---

## 5. Brochage MCU (`STM32G070CBT6` — LQFP48)

| Bloc fonctionnel | Signal | Broche | Périphérique | Fonction |
| :--- | :--- | :---: | :--- | :--- |
| **Driver Moteur** | `PH/IN2_MCU` | `PA8` (28) | `TIM1_CH1` | Direction (`PH`) ou PWM secondaire |
| | `EN/IN1_MCU` | `PA9` (29) | `TIM1_CH2` | PWM principale moteur ($32\text{ kHz}$) |
| | `NSLEEP_MCU` | `PC6` (30) | `GPIO_Output` | Activation / Veille du pont en H |
| | `PMODE_MCU` | `PC7` (31) | `GPIO_Output` | Mode `PH/EN` (`0`) ou `PWM` (`1`) |
| | `NFAULT_MCU` | `PA10` (32) | `GPIO_EXTI10` | Interruption défaut driver (front descendant) |
| | `IPROPI_MCU` | `PB2` (21) | `ADC1_IN10` | Lecture courant moteur ($0{,}55\text{ V/A}$, filtre RC $16\text{ kHz}$) |
| **Supervision** | `ADC_VM` | `PA0` (11) | `ADC1_IN0` | Mesure tension bus $V_M$ (pont $68\text{ k}\Omega / 18\text{ k}\Omega$) |
| | `FAULT_MCU_EXT` | `PA1` (12) | `GPIO_Output` | Sortie défaut MCU bufferisée vers `J8.1` |
| | `DIAG_TX` | `PA2` (13) | `USART2_TX` | Sortie console série de diagnostic vers `J8.2` |
| **Encodeur** | `TIM_ENC_A` / `B` | `PA6` (17), `PA7` (18) | `TIM3_CH1/CH2` | Décodage quadrature matériel X4 |
| **Optocoupleurs** | `OPTO1_MCU` / `OPTO2_MCU` | `PB14` (26), `PB15` (27) | `TIM15_CH1/CH2` | Input Capture PWM / Consigne redondante (actif bas) |
| **Fins de course** | `TRIG1_MCU` / `TRIG2_MCU` | `PD2` (40), `PD3` (41) | `GPIO_EXTI2/EXTI3` | Interruptions butées (actif bas, non-inverseur) |
| **IHM** | `BLUE` / `RED` / `GREEN` | `PC13`, `PC14`, `PC15` | `GPIO_Output` | LED RGB 8 couleurs (anode commune, actif bas) |
| | `BUZZER_MCU` | `PA4` (15) | `TIM14_CH1` | Signal piézo PWM $4\text{ kHz}$ |
| **Debug** | `SWDIO` / `SWCLK` | `PA13` (35), `PA14` (36) | `SYS_SWD` | Programmation et débogage (`J2` TC2030) |

---

## 6. Architecture KiCad & Structure du dépôt

Le projet est conçu sous **KiCad 10.0** autour d'une feuille racine et de trois sous-feuilles hiérarchiques allégées, accompagnées du fichier de configuration **STM32CubeMX** (`KinetiCoreDC.ioc`) :

```text
KinetiCoreDC-Light/
├── KinetiCoreDC-Light.kicad_pro # Projet KiCad 10.0
├── KinetiCoreDC-Light.kicad_sch # Feuille 1/4 : MCU STM32G070CBT6 & hiérarchie
├── Interface.kicad_sch          # Feuille 2/4 : Optocoupleurs, encodeur quadrature, butées
├── Power.kicad_sch              # Feuille 3/4 : LTC4365, LDO 3.3V, DRV8874, RGB, buzzer
├── Connector.kicad_sch          # Feuille 4/4 : XT30 entrée, pads moteur, JST-GH, Tag-Connect
├── KinetiCoreDC-Light.kicad_pcb # Routage PCB compact
├── KinetiCoreDC.ioc             # Configuration matérielle STM32CubeMX
├── Document/                    # Fiches techniques (Datasheet/README.md), schémas PDF et schémas blocs
├── lib/                         # Symboles, empreintes et modèles 3D locaux
├── .github/workflows/           # CI matérielle GitHub Actions via KiLaunch (KiCad 10)
├── README.md                    # Documentation française
├── README.en.md                 # Documentation anglaise
└── LICENSE                      # Licence CERN-OHL-S-2.0
```

### BOM, Datasheets & Intégration Continue (CI)

- **Datasheets** : toutes les fiches techniques des composants actifs sont indexées dans [Document/Datasheet/README.md](Document/Datasheet/README.md).
- **BOM & LCSC** : chaque composant possède les champs normalisés `Manufacturer`, `MPN` et `LCSC` (majoritairement en **JLCPCB Basic Parts**).
- **CI [KiLaunch](https://github.com/axpaul/KiLaunch) & Stock LCSC** : à chaque `push`, `PR`, tag `v*` et chaque lundi matin, le workflow [KiLaunch Hardware CI](.github/workflows/kibot.yml) délègue à `axpaul/KiLaunch@v1` la vérification ERC/DRC sous **KiCad 10**, la génération des livrables (**PDF schéma**, **iBoM**, **Gerbers/BOM/CPL JLCPCB**, **STEP/3D**), le **suivi live du stock JLCPCB / LCSC**, le déploiement du **portail public GitHub Pages** et la création des **Releases** sur tag `v*`.