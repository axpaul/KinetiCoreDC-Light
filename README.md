<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="Document/Logos/KinetiCore_Logo_DC_Bold_Dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="Document/Logos/KinetiCore_Logo_DC_Bold.svg">
    <img alt="KinetiCoreDC Light" src="Document/Logos/KinetiCore_Logo_DC_Bold.svg" width="440">
  </picture>

  <h1>KinetiCoreDC Light</h1>
  <p>
    <a href="https://www.st.com/en/microcontrollers-microprocessors/stm32g070cb.html"><img src="https://img.shields.io/badge/MCU-STM32G070CBT6-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white" alt="MCU"></a>
    <a href="https://www.ti.com/product/DRV8876"><img src="https://img.shields.io/badge/Driver-DRV8876-CC0000?style=flat-square&logo=texasinstruments&logoColor=white" alt="Driver"></a>
    <a href="https://www.kicad.org/"><img src="https://img.shields.io/badge/KiCad-10.0-314CB0?style=flat-square&logo=kicad&logoColor=white" alt="KiCad"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-CERN--OHL--S--2.0-blue?style=flat-square" alt="License"></a>
  </p>
  <p>
    <a href="https://github.com/axpaul/KinetiCoreDC-Light/actions/workflows/kibot.yml"><img src="https://img.shields.io/github/actions/workflow/status/axpaul/KinetiCoreDC-Light/kibot.yml?style=flat-square&logo=githubactions&logoColor=white&label=KiLaunch%20CI" alt="KiLaunch Hardware CI"></a>
    <a href="https://axpaul.github.io/KinetiCoreDC-Light/"><img src="https://img.shields.io/badge/GitHub%20Pages-iBoM%20%7C%20Sch%C3%A9ma%20%7C%20Gerbers-2f81f7?style=flat-square&logo=githubpages&logoColor=white" alt="GitHub Pages"></a>
    <a href="https://boardrepo.com/b/d6b671e2-3d8e-48fa-899f-fd90f7045653?ref=github-readme"><img src="https://img.shields.io/badge/BoardRepo-View-6f42c1?style=flat-square" alt="BoardRepo"></a>
  </p>

  <p>🌐 <strong>Langue / Language :</strong> <a href="README.md">🇫🇷 Français</a> | <a href="README.en.md">🇬🇧 English</a></p>
</div>

---

**KinetiCoreDC Light** est une carte open-hardware qui permet de **contrôler un moteur DC à balais** et de le **transformer facilement en servomoteur**. Branchez un moteur, un encodeur et éventuellement deux fins de course : la carte se charge de l'asservissement en **position, vitesse ou couple**, et se pilote comme un servo de modélisme (signal **PWM / RC**) ou par **liaison série**.

Côté maker, c'est une carte **prête à intégrer** : connecteurs **JST-GH** détrompés, alimentation directe sur batterie **LiPo 2S/3S** via **XT30**, protections intégrées contre les erreurs de câblage, LED RGB et buzzer pour savoir ce qui se passe. Côté technique, elle embarque un **STM32G070** (Cortex-M0+), un pont en H **DRV8876** avec mesure de courant, une protection d'entrée **LTC4365** (UV / OV / inversion de polarité) et des entrées de commande **opto-isolées**.

C'est la **version compacte** (`30 × 70 mm`) du projet **[KinetiCoreDC](https://github.com/axpaul/KinetiCoreDC)**. Développée par **Paul Miailhe** pour **Berry Rocket**.

© 2025/2026 - **Paul Miailhe** (*Berry Rocket*).  
This material is licensed under the **CERN Open Hardware Licence Version 2 - Strongly Reciprocal (CERN-OHL-S)**. $\rightarrow$ [LICENSE](LICENSE)

> **Livrables publics (générés automatiquement par [KiLaunch](https://github.com/axpaul/KiLaunch))** :  
> [Portail complet (iBoM interactive, rendus 3D, stock JLCPCB/LCSC, Gerbers)](https://axpaul.github.io/KinetiCoreDC-Light/) · [Schéma PDF](https://axpaul.github.io/KinetiCoreDC-Light/Schematic/KinetiCoreDC-Light-schematic.pdf) · [iBoM interactive](https://axpaul.github.io/KinetiCoreDC-Light/BOM/KinetiCoreDC-Light-ibom.html) · [Blueprint mécanique](Document/Cad/KinetiCoreDC-Light-Blueprint.pdf) · [Modèle STEP](Document/Cad/KinetiCoreDC-Light.step) · [Datasheets locales](Document/Datasheet/README.md)

---

<p align="center">
  <img src="Document/image/KinetiCoreDC-Light-PCB-N%C2%B01.png" alt="KinetiCoreDC Light — face composants" width="380">
  <img src="Document/image/KinetiCoreDC-Light-PCB-N%C2%B02.png" alt="KinetiCoreDC Light — face arrière" width="380">
</p>

---

## 1. Vue d'ensemble & Applications

Articulée autour d'un microcontrôleur **STM32G070CBT6** (ARM Cortex-M0+ @ $64\text{ MHz}$, horloge interne HSI) et d'un pont en H intégré **DRV8876PWPR**, la carte intègre l'essentiel de l'électronique de puissance, de protection et de conditionnement nécessaire au pilotage précis d'un actionneur DC :

- **Actionneur PWM / RC / UART opto-isolé :** Pilotage par consigne PWM ou impulsion RC ($1\text{–}2\text{ ms}$) via un double optocoupleur haute vitesse (`ACPL-064L-500E`, 10 MBd), avec voie 2 multiplexée sur `PA3` (`TIM15_CH2` / `USART2_RX`) pour permettre au choix une seconde entrée PWM redondante ou une liaison série RX isolée.
- **Asservissement compact en boucle fermée :** Régulation PID en position, vitesse ou couple grâce au décodage quadrature matériel (`TIM3`), à la prise d'origine (*homing*) sur butées mécaniques et à la mesure de courant moteur (`IPROPI`).
- **Modes de contrôle configurables (`JP2` — `PMODE`) :** Pilotage au choix d'un moteur DC bidirectionnel (**`PH/EN`** ou **`PWM`**) ou de **deux moteurs DC unidirectionnels indépendants** via les demi-ponts (`OUTA`/`OUTB` + pad `VM` `J11`).

---

## 2. Caractéristiques électriques

L'étage d'entrée est dimensionné pour une alimentation sur batterie **LiPo 2S ou 3S** (ou source DC régulée). Un contrôleur **LTC4365TS8** associé à deux MOSFETs N-Channel tête-bêche (**SiS412DN**) assure la coupure matérielle en cas de sous-tension, surtension ou inversion de polarité. Une diode TVS bidirectionnelle **SMBJ15CA** protège l'entrée $V_{\text{IN}}$, tandis qu'une TVS **SMAJ15A** et $3\times 10\ \mu\text{F}$ céramiques (`C19`, `C23`, `C24`) protègent le bus $V_M$ et le régulateur $+3{,}3\text{ V}$.

| Paramètre | Symbole | Min | Typ | Max | Unité | Conditions / Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Tension d'entrée** | $V_{\text{IN}}$ | $5{,}90$ | $7{,}4\text{–}11{,}1$ | **$14{,}75$** | $\text{V}$ | Compatible LiPo 2S ($8{,}4\text{ V}$) et 3S ($12{,}6\text{ V}$) |
| **Tenue inversion polarité** | $V_{\text{REV}}$ | **$-40$** | — | — | $\text{V}$ | Blocage par N-MOSFETs tête-bêche |
| **Seuil sous-tension (coupure)** | $V_{\text{UVLO}}$ | — | $5{,}90$ | — | $\text{V}$ | Enclenchement à $6{,}20\text{ V}$ (config. défaut) |
| **Seuil surtension (coupure)** | $V_{\text{OVLO}}$ | — | **$14{,}75$** | — | $\text{V}$ | Réarmement à $14{,}01\text{ V}$ (TVS `SMBJ15CA` / `SMAJ15A`) |
| **Courant moteur régulé** | $I_{\text{TRIP}}$ | — | **$2{,}08$** | **$2{,}08$** | $\text{A}$ | $V_{\text{REF}} = 2{,}50\text{ V}$, $R_{\text{IPROPI}} = 1{,}2\text{ k}\Omega$ (continu ~1,5–2 A thermique) |
| **Courant moteur crête** | $I_{\text{PEAK}}$ | — | — | **$3{,}5$** | $\text{A}$ | Limite silicium `DRV8876` |
| **Puissance d'entrée** | $P_{\text{IN}}$ | — | $23{,}1$ | $30{,}7$ | $\text{W}$ | À $I_{\text{TRIP}} = 2{,}08\text{ A}$ (jusqu'à $51{,}6\text{ W}$ crête à $3{,}5\text{ A}$) |
| **Rail logique** | $V_{\text{3V3}}$ | $3{,}20$ | $3{,}30$ | $3{,}40$ | $\text{V}$ | Régulateur LDO `LM2937IMP-3.3` (boîtier SOT-223) |
| **Courant disponible $+3{,}3\text{ V}$** | $I_{\text{OUT(3V3)}}$ | — | — | **$500$** | $\text{mA}$ | Total carte ($\approx 50\text{ mA}$) + capteurs externes |
| **Courant de veille** | $I_{\text{SHDN}}$ | — | — | **$< 10$** | $\mu\text{A}$ | Broche `SHDN_EXT` tirée à `GND` |

> **Ajustement des seuils & choix moteur (`R23`) :** La fenêtre UVLO/OVLO est adaptable (LiPo 2S/3S) via le pont diviseur `R35–R37` sur `Power.kicad_sch`. Le seuil matériel $I_{\text{TRIP}}$ du `DRV8876` (`A_IPROPI = 1000 µA/A`) se règle via `R23` (`R_IPROPI`, avec $V_{\text{REF}} = 2{,}50\text{ V}$) :
> - `2,49 kΩ` → **$1{,}00\text{ A}$** (`2,49 V/A`) : petits moteurs (`N20`, `JGB37-520`)
> - `1,2 kΩ` *(défaut)* → **$2{,}08\text{ A}$** (`1,20 V/A`) : polyvalent (`JGA25-370`, `JGY-370`, ~`1,5–2 A` continu thermique)
> - `1,0 kΩ` → **$2{,}50\text{ A}$** (`1,00 V/A`) : pics jusqu'à `2,5 A` (`JGB37-555`, limite continue thermique ~`1,5–2 A` à gérer en firmware via `ADC1_IN11`)
>
> **Compatibilité `DRV8876` / `DRV8874` :** L'empreinte `U10` (HTSSOP-16-EP) est compatible broche à broche avec les deux références. **Cette version est prévue et configurée par défaut pour le `DRV8876PWPR`** ($3{,}5\text{ A}$ crête, $700\text{ m}\Omega$, $A_{\text{IPROPI}} = 1000\ \mu\text{A/A}$). Le montage d'un **`DRV8874PWPR`** ($6{,}0\text{ A}$ crête, $200\text{ m}\Omega$, $A_{\text{IPROPI}} = 455\ \mu\text{A/A}$) reste possible mais nécessite d'adapter la résistance `R23` (`R_IPROPI`) ainsi que le facteur d'échelle courant dans le firmware (`ADC1_IN11`). *(Ex. avec `R23 = 1,2 kΩ` sur `DRV8874` : $I_{\text{TRIP}} \approx 4{,}58\text{ A}$, sensibilité `0,55 V/A`.)*

---

## 3. Interfaces & Connectique

Toutes les entrées/sorties externes bénéficient de protections contre les décharges électrostatiques (ESD), les inversions de câblage et le bruit de découpage moteur ($32\text{ kHz}$). Les départs d'alimentation $+3{,}3\text{ V}$ vers l'encodeur (`J9`) et le port I²C optionnel (`J12`) sont chacun protégés par un fusible réarmable PPTC (**BSMD0603-010-33V**), tandis que les signaux logiques sont filtrés matériellement puis remis en forme par des buffers triggers de Schmitt non-inverseurs (**SN74LVC2G17DBV**).

| Connecteur | Interface | Signal / Protocole | Conditionnement & Protection | Compatibilité |
| :--- | :--- | :--- | :--- | :--- |
| **`J1`** | `XT30PW-M` (2 pts) | Puissance entrée $V_{\text{IN}}$ | TVS `SMBJ15CA`, N-MOSFETs `SiS412DN` | Batterie LiPo 2S–3S ($15\text{ A}$ cont.) |
| **`J2`** | `TC2030-NL` (6 pts) | SWD (`SWDIO`/`SWCLK`) + `NRST` | Empreinte sans composants (2×3) | ST-LINK/V3 (flash & debug) |
| **`J3` / `J4` / `J11`** | Pads `SolderTab` (`2,6×4,2 mm`) | Sorties moteur `OUTA` / `OUTB` + rail `VM` | LEDs antiparallèles sens/PWM ($2\times 1\text{ k}\Omega$) | Moteur DC à balais (fils soudés) |
| **`J5` / `J6`** | `JST-GH` (2 pts) | $2\times$ Fins de course (`TRIG1` / `TRIG2`) | `USBLC6-2SC6`, pull-up $2{,}2\text{ k}\Omega$, RC ($160\text{ Hz}$) + Schmitt | Butées mécaniques Min / Max |
| **`J7`** | `JST-GH` (3 pts) | Activation carte (`SHDN_EXT`) + LED $+3{,}3\text{ V}$ ($470\ \Omega$) | Pull-up $510\text{ k}\Omega$ vers $V_{\text{IN}}$ (`LTC4365`), série $22\ \Omega$ | Interrupteur marche / veille |
| **`J8`** | `JST-GH` (4 pts) | `POWER_FAULT`, `MCU_FAULT`, `DIAG_TX` (`USART2`) | `SN74LVC2G17`, $100\ \Omega$, `USBLC6-2SC6` + `LTC4365 ~FAULT` | Supervision & diagnostic série |
| **`J9`** | `JST-GH` (4 pts) | Encodeur quadrature A/B ($3{,}3\text{–}5\text{ V}$) | `USBLC6-2SC6`, $+3{,}3\text{ V}$ (PPTC `BSMD0603`), RC ($160\text{ kHz}$) + Schmitt | Encodeurs incrémentaux à effet Hall |
| **`J10`** | `JST-GH` (4 pts) | $2\times$ PWM / UART RX / GPIO isolés ($3{,}3\text{–}5\text{ V}$) | Optocoupleur double `ACPL-064L-500E`, `220 Ω + 470 Ω`, `ESD5Z5.0T1G` | Consigne PWM/RC, voie redondante ou `USART2_RX` isolé |
| **`J12`** | `JST-GH` (5 pts) | Bus I²C optionnel (`I2C1`) + `INT` ($3{,}3\text{ V}$) | PPTC `BSMD0603`, `USBLC6-2SC6`, `ESD5Z3.3T1G`, pull-ups $4{,}7\text{ k}\Omega$ | Capteur magnétique (`AS5600`), IMU |

### Brochage détaillé des connecteurs (Pinout) & Ponts à souder

| Connecteur | Pin 1 | Pin 2 | Pin 3 | Pin 4 | Pin 5 | Pin 6 | Notes de câblage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`J2`** (`TC2030-NL`) | `+3V3` | `SWDIO` | `NRST` | `SWCLK` | `GND` | `NC` (`SWO`) | Empreinte SWD 6 broches sans pattes |
| **`J5`** (Butée 1) | `TRIG1` | `GND` | — | — | — | — | Contact sec vers `GND` (pull-up interne `2,2 kΩ`) |
| **`J6`** (Butée 2) | `TRIG2` | `GND` | — | — | — | — | Contact sec vers `GND` (pull-up interne `2,2 kΩ`) |
| **`J7`** (Marche/Veille) | `LED +3V3` (`470 Ω`) | `SHDN_EXT` | `GND` | — | — | — | ⚠️ **Ne pas relier Pin 1 à Pin 2** : mettre Pin 2 à `GND` pour couper, laisser flottant pour allumer |
| **`J8`** (Diag & Défauts) | `POWER_FAULT_EXT` | `MCU_FAULT_EXT` | `DIAG_TX_EXT` | `GND` | — | — | `POWER_FAULT` = drain ouvert (`LTC4365`) ; `DIAG_TX` = `USART2_TX` 3,3 V |
| **`J9`** (Encodeur) | `+3V3` (PPTC `BSMD0603`) | `ENC_A` | `ENC_B` | `GND` | — | — | Signaux $3{,}3\text{–}5\text{ V}$ push-pull (ou pull-up externe si collecteur ouvert) |
| **`J10`** (Opto PWM) | `OPTO1_P` (+) | `OPTO1_N` (−) | `OPTO2_N` (−) | `OPTO2_P` (+) | — | — | Fermer **`JP1`** pour mettre `OPTO1_N` et `OPTO2_N` en commun |
| **`J12`** (I²C optionnel) | `+3V3` (PPTC `BSMD0603`) | `INT` (`EXTI5`) | `SDA` (`I2C1`) | `SCL` (`I2C1`) | `GND` | — | Logique $3{,}3\text{ V}$ uniquement ; pull-ups $4{,}7\text{ k}\Omega$ intégrées |

> **Pont à souder `JP1` (`OPTO_COM`) :** relie `OPTO1_N` et `OPTO2_N` pour une masse de commande commune.

### Sélection du mode de contrôle (`JP2` — `PMODE` du `DRV8876`)

Le pont à souder **`JP2`** (3 pastilles : `1 = +3V3`, `2 = PMODE`, `3 = GND`) sélectionne le mode de pilotage du pont en H. L'état de `PMODE` est **mémorisé au réveil du driver** (front montant sur `nSLEEP` / `PB13`) :

| Pont `JP2` (`PMODE`) | État | Mode `DRV8876` | Configuration moteur | Commande & comportement |
| :--- | :---: | :--- | :--- | :--- |
| **`2–3` soudé** (`GND`) | `Low (0)` | **`PH/EN`** | **1 moteur DC bidirectionnel** (`J3` ↔ `J4`) | `PA9` (`EN`) = PWM vitesse · `PA8` (`PH`) = sens · freinage bas (`EN=0`) |
| **`1–2` soudé** (`+3V3`) | `High (1)` | **`PWM`** | **1 moteur DC bidirectionnel** (`J3` ↔ `J4`) | `PA9` (`IN1`) & `PA8` (`IN2`) indépendants · roue libre `Hi-Z` (`0/0`) et freinage (`1/1`) |
| **Ouvert** *(flottant)* | `Hi-Z` | **Demi-ponts indépendants** | **2 moteurs DC unidirectionnels** (`J3` & `J4` vers `J11`) | `PA9` (`IN1`) pilote `OUTA` (`J3`), `PA8` (`IN2`) pilote `OUTB` (`J4`) indépendamment |

**Utiliser deux moteurs dans un seul sens (mode demi-ponts indépendants, `JP2` ouvert) :**
- Câbler le **moteur 1** entre **`J11` (`VM`)** et **`J3` (`OUTA`)**, et le **moteur 2** entre **`J11` (`VM`)** et **`J4` (`OUTB`)**.
- Logique inversée (commutation *low-side*) : **`INx = 0`** active le moteur (`OUTx` tiré à `GND`), **`INx = 1`** l'arrête en roue libre/frein *high-side* (`OUTx = VM`).
- ⚠️ **À noter :** dans ce mode, la **régulation matérielle interne `I_TRIP` est automatiquement désactivée** par le `DRV8876` (la sortie `IPROPI` / `ADC1_IN11` mesure alors la **somme des courants** des deux moteurs actifs). La protection contre les surintensités (**OCP**) reste active indépendamment sur chaque demi-pont.
- Le firmware doit être adapté au mode choisi sur `JP2` ; pour changer de mode après modification matérielle, passer `nSLEEP` (`PB13`) à `0` (ou redémarrer la carte).

---

## 4. Brochage MCU (`STM32G070CBT6` — LQFP48)

| Bloc fonctionnel | Signal | Broche | Périphérique | Fonction |
| :--- | :--- | :---: | :--- | :--- |
| **Driver Moteur** | `PH/IN2_MCU` | `PA8` (28) | `TIM1_CH1` | Direction (`PH`) ou PWM secondaire |
| | `EN/IN1_MCU` | `PA9` (29) | `TIM1_CH2` | PWM principale moteur ($32\text{ kHz}$) |
| | `NSLEEP_MCU` | `PB13` (25) | `GPIO_Output` | Activation / Veille du pont en H |
| | `NFAULT_MCU` | `PB12` (24) | `GPIO_EXTI12` | Interruption défaut driver (front descendant) |
| | `IPROPI_MCU` | `PB10` (22) | `ADC1_IN11` | Lecture courant moteur ($1{,}20\text{ V/A}$, filtre RC $16\text{ kHz}$) |
| **Supervision** | `ADC_VM` | `PA1` (12) | `ADC1_IN1` | Mesure tension bus $V_M$ (pont $68\text{ k}\Omega / 18\text{ k}\Omega$) |
| | `FAULT_MCU_EXT` | `PA5` (16) | `GPIO_Output` | Sortie défaut MCU bufferisée vers `J8.2` |
| | `DIAG_TX` | `PA2` (13) | `USART2_TX` | Sortie console série de diagnostic vers `J8.3` |
| **Encodeur** | `TIM_ENC_A` / `B` | `PA6` (17), `PA7` (18) | `TIM3_CH1/CH2` | Décodage quadrature matériel X4 |
| **Optocoupleurs** | `OPTO1_MCU` | `PB14` (26) | `TIM15_CH1` | Input Capture PWM / GPIO isolé (actif bas) |
| | `OPTO2_MCU` | `PA3` (14) | `TIM15_CH2` / `USART2_RX` | Input Capture PWM redondant ou UART RX isolé (actif bas) |
| **Fins de course** | `TRIG1_MCU` / `TRIG2_MCU` | `PB8` (47), `PB9` (48) | `GPIO_EXTI8/EXTI9` | Interruptions butées (actif bas, non-inverseur) |
| **Bus I²C optionnel** | `I2C1_SCL` / `I2C1_SDA` | `PB6` (45), `PB7` (46) | `I2C1` | Capteur absolu / périphérique externe (`J12`) |
| | `I2C1_INT` | `PB5` (44) | `GPIO_EXTI5` | Interruption capteur externe (`J12.2`) |
| **IHM** | `BLUE` / `RED` / `GREEN` | `PB0` (19), `PB1` (20), `PB2` (21) | `GPIO_Output` | LED RGB 8 couleurs (anode commune, actif bas) |
| | `BUZZER_MCU` | `PA4` (15) | `TIM14_CH1` | Signal piézo PWM $4\text{ kHz}$ |
| **Debug** | `SWDIO` / `SWCLK` | `PA13` (35), `PA14` (36) | `SYS_SWD` | Programmation et débogage (`J2` TC2030) |

---

## 5. Architecture KiCad & Structure du dépôt

Le projet est conçu sous **KiCad 10.0** autour d'une feuille racine et de trois sous-feuilles hiérarchiques allégées, accompagnées du fichier de configuration **STM32CubeMX** (`KinetiCoreDC.ioc`) :

```text
KinetiCoreDC-Light/
├── KinetiCoreDC-Light.kicad_pro # Projet KiCad 10.0
├── KinetiCoreDC-Light.kicad_sch # Feuille 1/4 : MCU STM32G070CBT6 & hiérarchie
├── Interface.kicad_sch          # Feuille 2/4 : Optocoupleurs, encodeur quadrature, butées
├── Power.kicad_sch              # Feuille 3/4 : LTC4365, LDO 3.3V, DRV8876, RGB, buzzer
├── Connector.kicad_sch          # Feuille 4/4 : XT30 entrée, pads moteur, JST-GH, Tag-Connect
├── KinetiCoreDC-Light.kicad_pcb # Routage PCB compact
├── KinetiCoreDC.ioc             # Configuration matérielle STM32CubeMX
├── Document/                    # Datasheets (Datasheet/), CAO & blueprint (Cad/), rendus 3D (image/), logos (Logos/)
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

---

## 6. Caractéristiques mécaniques & Blueprint

| Caractéristique | Valeur |
| :--- | :--- |
| **Dimensions PCB** | `30,00 × 70,00 mm` (`73,95 mm` hors-tout, XT30 et pads moteur inclus) |
| **Fixation** | 4 × trous `Ø3,20 mm` (M3), entraxe `24,00 × 64,00 mm` |
| **Circuit imprimé** | FR4, `1,6 mm`, 4 couches |
| **Masse** | ≈ `10 g` |
| **Fichiers CAO** | Plan coté [KinetiCoreDC-Light-Blueprint.pdf](Document/Cad/KinetiCoreDC-Light-Blueprint.pdf) · Modèle 3D [KinetiCoreDC-Light.step](Document/Cad/KinetiCoreDC-Light.step) |

<p align="center">
  <a href="Document/Cad/KinetiCoreDC-Light-Blueprint.pdf"><img src="Document/Cad/KinetiCoreDC-Light.png" alt="Blueprint mécanique KinetiCoreDC Light" width="900"></a>
</p>
