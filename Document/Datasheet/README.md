# Datasheets — KinetiCoreDC-Light

Index des fiches techniques des composants actifs et connecteurs utilisés sur **KinetiCoreDC-Light**.

| Réf. schéma | Composant | Rôle | Boîtier | Datasheet locale |
| :--- | :--- | :--- | :--- | :--- |
| `U1` | `STM32G070CBT6` | MCU ARM Cortex-M0+ (128 Ko Flash, 64 MHz) | LQFP-48 | [STM32G070KBT6.pdf](STM32G070KBT6.pdf) |
| `U2`, `U3`, `U4` | `USBLC6-2SC6` | Protection ESD double voie (Encodeur, Butées, Diag) | SOT-23-6 | [USBLC6-2SC6.pdf](USBLC6-2SC6.pdf) |
| `U5`, `U6`, `U7` | `SN74LVC2G17DBV` | Double buffer trigger de Schmitt non-inverseur | SOT-23-6 | [SN74LVC2G17.pdf](SN74LVC2G17.pdf) |
| `U8` | `ACPL-064L-500E` | Double optocoupleur CMOS 10 MBd (entrées PWM) | SO-8 | [ACPL-064L-500E.pdf](ACPL-064L-500E.pdf) |
| `U9` | `MCP1755S-3302E/DB` | Régulateur LDO 3,3 V / 300 mA | SOT-223-3 | [MCP1755S.pdf](MCP1755S.pdf) |
| `U10` | `DRV8876PWPR` | Driver moteur pont en H 37 V / 3,5 A crête (`IPROPI`) | HTSSOP-16-EP | [DRV8876.pdf](DRV8876.pdf) |
| `U11` | `LTC4365TS8` | Contrôleur protection UV / OV / inversion de polarité | TSOT-23-8 | [LTC4365.pdf](LTC4365.pdf) |
| `Q1` | `BSS138` | MOSFET canal N 50 V / 220 mA (commande buzzer) | SOT-23 | [BSS138.pdf](BSS138.pdf) |
| `Q2`, `Q3` | `SIS412DN-T1-GE3` | MOSFETs puissance back-to-back 30 V / 12 A | PowerPAK 1212-8 | [SIS412DN-T1-GE3.pdf](SIS412DN-T1-GE3.pdf) |
| `D1`, `D2` | `ESD5Z3.3T1G` | Diode TVS 3,3 V (protection primaire optocoupleur) | SOD-523 | [ESD5Z3.3T1G.pdf](ESD5Z3.3T1G.pdf) |
| `D5` | `SMLVN6RGB` | LED RGB anode commune | SMD 6 pins | [SMLVN6RGB.pdf](SMLVN6RGB.pdf) |
| `D6` | `SMBJ15CA` | Diode TVS bidirectionnelle 15 V / 600 W (entrée `VIN`) | SMB (DO-214AA) | [SMBJ15CA.pdf](SMBJ15CA.pdf) |
| `BZ1` | `PKMCS0909E4000-R1` | Buzzer piézoélectrique SMD 4 kHz *(LTB Murata ~03/2027)* | 9×9 mm SMD | *[Page produit Murata](https://www.murata.com/en-global/products/productdetail?partno=PKMCS0909E4000-R1)* *(PDF bloqué au téléchargement auto)* |
| `J1` | `XT30PW-M` | Connecteur alimentation puissance coudé | Amass XT30 | [XT30PW-M.pdf](XT30PW-M.pdf) · [XT30PW+SPEC.pdf](XT30PW+SPEC.pdf) |
| `J2` | `TC2030-CTX-NL-ST14` | Empreinte Tag-Connect SWD 6 broches (sans pattes) | TC2030-NL | [TC2030-IDC-Datasheet-Rev-B.pdf](TC2030-IDC-Datasheet-Rev-B.pdf) |
| `J5`–`J10` | `SM02B/03B/04B-GHS-TB` | Connecteurs JST GH pas 1,25 mm CMS coudés | JST GH | [JST_GH_eGH.pdf](JST_GH_eGH.pdf) |
| — | `STLINK-V3SET` | Documentation sonde de debug / programmation | — | [um2448-stlinkv3set-debuggerprogrammer-for-stm8-and-stm32-stmicroelectronics.pdf](um2448-stlinkv3set-debuggerprogrammer-for-stm8-and-stm32-stmicroelectronics.pdf) |

> Les datasheets des composants retirés de la version Light (`AON7400A`, `DRV8874`, `TCA9534A`, `THVD1400`, `TLP2310`, `TC2070`, `JST XH`, `MCP1703`) ont été déplacées dans `_archive/`.
