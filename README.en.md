# KinetiCoreDC Light

![MCU](https://img.shields.io/badge/MCU-STM32G070CBT6-03234B?style=flat-square&logo=stmicroelectronics)
![Driver](https://img.shields.io/badge/Driver-DRV8874PWPR-CC0000?style=flat-square&logo=texasinstruments)
![Variant](https://img.shields.io/badge/Variant-Light%20%2F%20Compact-2EA44F?style=flat-square)
![EDA](https://img.shields.io/badge/KiCad-10.0-314CB0?style=flat-square&logo=kicad)
[![KiBot CI](https://github.com/axpaul/KinetiCoreDC-Light/actions/workflows/kibot.yml/badge.svg)](https://github.com/axpaul/KinetiCoreDC-Light/actions/workflows/kibot.yml)
![License](https://img.shields.io/badge/License-CERN--OHL--S--2.0-blue?style=flat-square)

🌐 **Language / Langue :** [🇫🇷 Français](README.md) | [🇬🇧 English](README.en.md)

---

**KinetiCoreDC Light** is the **minimal, compact variant** of the ruggedized closed-loop DC motor controller **[KinetiCoreDC](https://github.com/axpaul/KinetiCoreDC)**. Engineered to minimize PCB footprint and Bill of Materials (BOM) cost, this edition retains the full input power protection stage, `DRV8874` H-bridge driver, optoisolated control inputs, and incremental quadrature encoder interface, while stripping out bulky fieldbus and external sensor peripherals from the full version. Developed by **Paul Miailhe** for **Berry Rocket**.

© 2025/2026 - **Paul Miailhe** (*Berry Rocket*).  
This material is licensed under the **CERN Open Hardware Licence Version 2 - Strongly Reciprocal (CERN-OHL-S)**. $\rightarrow$ [LICENSE](LICENSE)

> **🚧 Project Status (Rev V1):** Schematic validated (`0 ERC errors`) ✅ · Standardized BOM & LCSC codes ✅ · Datasheets indexed ✅ · PCB placement & routing in progress 🚧 · Fabrication & bring-up ⏳

---

## 1. Differences from the Official `KinetiCoreDC` Repository

This **Light** edition targets space-constrained embedded integrations where local PWM/RC control with incremental encoder feedback is sufficient:

| Feature / Functional Block | [KinetiCoreDC (Official)](https://github.com/axpaul/KinetiCoreDC) | KinetiCoreDC Light (This Repo) |
| :--- | :---: | :---: |
| **Power protection (`LTC4365` + 2× `SiS412DN`) & `3.3 V` LDO** | ✅ Included | ✅ **Retained** |
| **Motor driver `DRV8874PWPR` ($6\text{ A}$ peak) + `IPROPI` sensing** | ✅ Included | ✅ **Retained** |
| **Optoisolated PWM / GPIO inputs (`ACPL-064L-500E`)** | ✅ Included | ✅ **Retained** (dual-channel in 1 SO-8) |
| **Incremental quadrature A/B encoder (`TIM3` + `SN74LVC2G17`)** | ✅ Included | ✅ **Retained** |
| **Limit switches (`2×` RC-filtered dry contact + `SN74LVC2G17`)** | ✅ Included | ✅ **Retained** |
| **SWD debug (`Tag-Connect TC2030`) + Diag UART TX (`J8`)** | ✅ Included | ✅ **Retained** (compact 6-pin SWD) |
| **On-board HMI (RGB LED, piezo buzzer, motor polarity LEDs)** | ✅ Included | ✅ **Retained** |
| **Motor power & `VM` output** | `XT30PW-M` connector | 🔧 **Direct solder pads** (`OUTA` / `OUTB` / `VM`) |
| **Differential RS-485 fieldbus (`THVD1400D` + `SM712`)** | ✅ Included | ❌ **Removed** (PCB area reduction) |
| **Absolute encoder SPI2 / I²C1 port (`AS5047P` / `AS5600`)** | ✅ Included | ❌ **Removed** (PCB area reduction) |

---

## 2. Overview & Applications

Built around an **STM32G070CBT6** microcontroller (ARM Cortex-M0+ @ $64\text{ MHz}$, internal HSI clock) and an integrated **DRV8874PWPR** H-bridge driver, the board integrates the essential power, protection, and signal-conditioning electronics required for precise DC actuator control:

- **Ruggedized or Redundant PWM / RC Actuator:** Driven via PWM duty-cycle or standard RC servo pulses ($1\text{–}2\text{ ms}$) across a dual-channel high-speed optocoupler (`ACPL-064L-500E`, 10 MBd), supporting a secondary fail-safe command channel.
- **Compact Closed-Loop Servo Control:** Position, velocity, and torque PID regulation using hardware quadrature decoding (`TIM3`), mechanical end-stop homing, and cycle-by-cycle motor current sensing (`IPROPI`).

---

## 3. Electrical Characteristics

The input stage is rated for **2S or 3S LiPo** battery packs (or regulated DC supplies). An **LTC4365TS8** controller driving back-to-back N-Channel MOSFETs (**SiS412DN**) provides hardware disconnect during undervoltage, overvoltage, or reverse-polarity events, while an **SMBJ15CA** TVS diode clamps transients to protect the $+3.3\text{ V}$ regulator.

| Parameter | Symbol | Min | Typ | Max | Unit | Conditions / Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Input supply voltage** | $V_{\text{IN}}$ | $5.90$ | $7.4\text{–}11.1$ | **$14.75$** | $\text{V}$ | Compatible with 2S ($8.4\text{ V}$) & 3S ($12.6\text{ V}$) LiPo |
| **Reverse polarity rating** | $V_{\text{REV}}$ | **$-40$** | — | — | $\text{V}$ | Blocked by back-to-back N-MOSFETs |
| **Undervoltage cutoff** | $V_{\text{UVLO}}$ | — | $5.90$ | — | $\text{V}$ | Turns on at $6.20\text{ V}$ (default resistor network) |
| **Overvoltage cutoff** | $V_{\text{OVLO}}$ | — | **$14.75$** | — | $\text{V}$ | Recovers at $14.01\text{ V}$ (`SMBJ15CA` TVS clamp) |
| **Regulated motor current** | $I_{\text{TRIP}}$ | — | **$4.58$** | **$4.58$** | $\text{A}$ | $V_{\text{REF}} = 2.50\text{ V}$, $R_{\text{IPROPI}} = 1.2\text{ k}\Omega$ (~2.5–3 A continuous thermal) |
| **Peak motor current** | $I_{\text{PEAK}}$ | — | — | **$6.0$** | $\text{A}$ | `DRV8874` silicon current limit |
| **Input power** | $P_{\text{IN}}$ | — | $50.8$ | $67.5$ | $\text{W}$ | At $I_{\text{TRIP}} = 4.58\text{ A}$ (up to $88.5\text{ W}$ peak at $6\text{ A}$) |
| **Logic rail voltage** | $V_{\text{3V3}}$ | $3.28$ | $3.30$ | $3.32$ | $\text{V}$ | $\pm 0.4\%$ accuracy (`MCP1703A`, SOT-223 package) |
| **Available $+3.3\text{ V}$ current** | $I_{\text{OUT(3V3)}}$ | — | — | **$250$** | $\text{mA}$ | Total board ($\approx 50\text{ mA}$) + external encoder |
| **Shutdown quiescent current** | $I_{\text{SHDN}}$ | — | — | **$< 10$** | $\mu\text{A}$ | `SHDN_EXT` pin pulled to `GND` |

> **Threshold & Motor Current Customization (`R23`):** The UVLO/OVLO window is adjustable (2S/3S LiPo) via divider `R35–R37` on `Power.kicad_sch`. The `DRV8874` hardware current limit $I_{\text{TRIP}}$ is set via `R23` (`R_IPROPI`, with $V_{\text{REF}} = 2.50\text{ V}$):
> - `2.49 kΩ` → **$2.21\text{ A}$** (`1.13 V/A`): small gearmotors (`N20`, `JGB37-520`, `JGY-370`)
> - `1.2 kΩ` *(default)* → **$4.58\text{ A}$** (`0.55 V/A`): versatile up to high-torque gearmotors (`JGA25-370`, `JGB37-555`)
> - `1.0 kΩ` → **$5.50\text{ A}$** (`0.455 V/A`): peaks up to `5.5 A` (`5840-31ZY`, manage ~`2.5–3 A` continuous thermal limit in firmware via `ADC1_IN10`)

---

## 4. Interfaces & Connectors

All retained external I/Os feature electrostatic discharge (ESD) protection, reverse-wiring tolerance, and filtering against motor PWM switching noise ($32\text{ kHz}$). The $+3.3\text{ V}$ sensor supply output (`J9`) is current-limited by a $22\ \Omega$ series resistor, while logic inputs pass through hardware RC low-pass filters followed by non-inverting Schmitt-trigger buffers (**SN74LVC2G17DBV**).

| Connector | Interface | Signal / Protocol | Conditioning & Protection | Compatibility |
| :--- | :--- | :--- | :--- | :--- |
| **`J1`** | `XT30PW-M` (2-pin) | Main power input $V_{\text{IN}}$ | `SMBJ15CA` TVS, `SiS412DN` N-MOSFETs | 2S–3S LiPo battery ($15\text{ A}$ cont.) |
| **`J2`** | `TC2030-NL` (6-pin) | SWD (`SWDIO`/`SWCLK`) + `NRST` | No-legs spring-pin footprint (2×3) | ST-LINK/V3 (flashing & debugging) |
| **`J3` / `J4` / `J11`** | `SolderTab` pads (`2.6×4.2 mm`) | Motor outputs `OUTA` / `OUTB` + `VM` rail | Antiparallel polarity/PWM LEDs ($2\text{ k}\Omega$) | Brushed DC motor (direct wire solder) |
| **`J5` / `J6`** | `JST-GH` (2-pin) | $2\times$ Limit switches (`TRIG1` / `TRIG2`) | `USBLC6-2SC6`, $2.2\text{ k}\Omega$ pull-up, RC ($160\text{ Hz}$) + Schmitt | Min / Max mechanical end-stops |
| **`J7`** | `JST-GH` (3-pin) | Board enable (`SHDN_EXT`) + $+3.3\text{ V}$ LED ($470\ \Omega$) | $510\text{ k}\Omega$ pull-up to $V_{\text{IN}}$ (`LTC4365`) | Hardware power / sleep switch |
| **`J8`** | `JST-GH` (4-pin) | `MCU_FAULT`, `DIAG_TX` (`USART2`), `POWER_FAULT` | `SN74LVC2G17`, $100\ \Omega$, `USBLC6-2SC6` + `LTC4365 ~FAULT` | Host monitoring & serial diagnostics |
| **`J9`** | `JST-GH` (4-pin) | Quadrature encoder A/B ($3.3\text{–}5\text{ V}$) | `USBLC6-2SC6`, $+3.3\text{ V}$ ($22\ \Omega$), RC ($160\text{ kHz}$) + Schmitt | Hall-effect incremental encoders |
| **`J10`** | `JST-GH` (4-pin) | $2\times$ Isolated PWM / GPIO ($3.3\text{–}5\text{ V}$) | Dual `ACPL-064L-500E`, `180 Ω + 470 Ω`, `ESD5Z3.3T1G` | PWM/RC setpoint, redundant input |

### Detailed Connector Pinout

| Connector | Pin 1 | Pin 2 | Pin 3 | Pin 4 | Pin 5 | Pin 6 | Wiring Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`J2`** (`TC2030-NL`) | `+3V3` | `SWDIO` | `NRST` | `SWCLK` | `GND` | `NC` (`SWO`) | 6-pin no-legs SWD footprint |
| **`J5`** (Limit 1) | `TRIG1` | `GND` | — | — | — | — | Dry contact to `GND` (`2.2 kΩ` onboard pull-up) |
| **`J6`** (Limit 2) | `TRIG2` | `GND` | — | — | — | — | Dry contact to `GND` (`2.2 kΩ` onboard pull-up) |
| **`J7`** (Enable/Sleep) | `LED +3V3` (`470 Ω`) | `SHDN_EXT` | `GND` | — | — | — | ⚠️ **Do not bridge Pin 1 to Pin 2**: tie Pin 2 to `GND` for OFF, leave floating for ON |
| **`J8`** (Diag & Faults) | `MCU_FAULT_EXT` | `DIAG_TX_EXT` | `POWER_FAULT_EXT` | `GND` | — | — | `DIAG_TX` = 3.3 V `USART2_TX`; `POWER_FAULT` = open-drain (`LTC4365`) |
| **`J9`** (Encoder) | `+3V3` (`22 Ω`) | `ENC_A` | `ENC_B` | `GND` | — | — | Populate `R2`/`R11` (`2.2 kΩ`, `DNP` by default) for open-collector encoders |
| **`J10`** (Opto PWM) | `OPTO1_P` (+) | `OPTO1_N` (−) | `OPTO2_P` (+) | `OPTO2_N` (−) | — | — | Close solder jumper **`JP1`** to tie `OPTO1_N` and `OPTO2_N` together |

---

## 5. MCU Pinout (`STM32G070CBT6` — LQFP48)

| Functional Block | Signal | Pin | Peripheral | Function |
| :--- | :--- | :---: | :--- | :--- |
| **Motor Driver** | `PH/IN2_MCU` | `PA8` (28) | `TIM1_CH1` | Direction (`PH`) or secondary PWM |
| | `EN/IN1_MCU` | `PA9` (29) | `TIM1_CH2` | Primary motor PWM ($32\text{ kHz}$) |
| | `NSLEEP_MCU` | `PC6` (30) | `GPIO_Output` | H-bridge enable / sleep control |
| | `PMODE_MCU` | `PC7` (31) | `GPIO_Output` | `PH/EN` (`0`) or `PWM` (`1`) mode select |
| | `NFAULT_MCU` | `PA10` (32) | `GPIO_EXTI10` | Driver fault interrupt (falling edge) |
| | `IPROPI_MCU` | `PB2` (21) | `ADC1_IN10` | Motor current sense ($0.55\text{ V/A}$, $16\text{ kHz}$ RC filter) |
| **Supervision** | `ADC_VM` | `PA0` (11) | `ADC1_IN0` | Bus voltage $V_M$ measurement ($68\text{ k}\Omega / 18\text{ k}\Omega$ divider) |
| | `FAULT_MCU_EXT` | `PA1` (12) | `GPIO_Output` | Buffered MCU fault output to `J8.1` |
| | `DIAG_TX` | `PA2` (13) | `USART2_TX` | Diagnostic serial TX output to `J8.2` |
| **Encoder** | `TIM_ENC_A` / `B` | `PA6` (17), `PA7` (18) | `TIM3_CH1/CH2` | Hardware X4 quadrature decoding |
| **Optocouplers** | `OPTO1_MCU` / `OPTO2_MCU` | `PB14` (26), `PB15` (27) | `TIM15_CH1/CH2` | PWM Input Capture / redundant command (active-LOW) |
| **Limit Switches** | `TRIG1_MCU` / `TRIG2_MCU` | `PD2` (40), `PD3` (41) | `GPIO_EXTI2/EXTI3` | End-stop interrupts (active-LOW, non-inverting) |
| **HMI** | `BLUE` / `RED` / `GREEN` | `PC13`, `PC14`, `PC15` | `GPIO_Output` | 8-color RGB LED (common anode, active-LOW) |
| | `BUZZER_MCU` | `PA4` (15) | `TIM14_CH1` | $4\text{ kHz}$ piezo buzzer PWM drive |
| **Debug** | `SWDIO` / `SWCLK` | `PA13` (35), `PA14` (36) | `SYS_SWD` | Programming and hardware debugging (`J2` TC2030) |

---

## 6. KiCad Architecture & Repository Structure

The hardware is designed in **KiCad 10.0** using a streamlined root sheet and three hierarchical sub-sheets, paired with the **STM32CubeMX** configuration file (`KinetiCoreDC.ioc`):

```text
KinetiCoreDC-Light/
├── KinetiCoreDC-Light.kicad_pro # KiCad 10.0 project file
├── KinetiCoreDC-Light.kicad_sch # Sheet 1/4: STM32G070CBT6 MCU & hierarchy
├── Interface.kicad_sch          # Sheet 2/4: Optocouplers, quadrature encoder, limit switches
├── Power.kicad_sch              # Sheet 3/4: LTC4365, 3.3V LDO, DRV8874, RGB LED, buzzer
├── Connector.kicad_sch          # Sheet 4/4: XT30 input, motor solder pads, JST-GH, Tag-Connect
├── KinetiCoreDC-Light.kicad_pcb # Compact PCB layout
├── KinetiCoreDC.ioc             # STM32CubeMX hardware pinout & peripheral config
├── Document/                    # Component datasheets (Datasheet/README.md), PDF schematics, and diagrams
├── lib/                         # Local symbols, footprints, and 3D STEP models
├── scripts/                     # Automated JLCPCB / LCSC BOM stock verification script
├── .kibot/                      # KiBot configuration (ERC, PDF, iBoM, JLCPCB pack, 3D)
├── .github/workflows/           # GitHub Actions CI (KiCad 10 + weekly LCSC stock monitor)
├── README.md                    # French documentation
├── README.en.md                 # English documentation
└── LICENSE                      # CERN-OHL-S-2.0 License
```

### BOM, Datasheets & Continuous Integration (CI)

- **Datasheets:** All active component datasheets are indexed in [Document/Datasheet/README.md](Document/Datasheet/README.md).
- **BOM & LCSC:** Every component carries standardized `Manufacturer`, `MPN`, and `LCSC` fields (prioritizing **JLCPCB Basic Parts**).
- **KiBot CI & LCSC Stock Check:** On every `push`, `PR`, and Monday morning schedule, the [KiBot Hardware CI](.github/workflows/kibot.yml) workflow runs **KiCad 10** ERC/DRC checks, builds manufacturing outputs (**Schematic PDF**, **iBoM**, **JLCPCB Gerbers/BOM/CPL**, **STEP/3D renders**), and publishes a **live JLCPCB / LCSC stock report** with automatic low-stock and out-of-stock warnings.