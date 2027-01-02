# Agent Handoff: 3-Way Valve & Temperature Controller Setup

> **Correction, 2027-01-02:** The relay REX-C100 fits this valve for on/off control. Use F (heat) action: relay on when cold (valve closes), off when hot (valve opens). Keep L1 powered on terminal 2 and feed live through the REX relay to terminal 3. Set P = 0. The `Start > Stop` check in section 4 is cooling action and is wrong for this wiring. For an XH-W3001/W3002, start must be below stop. See `HANDOFF.md`.

## 1. Original Goal & Desired Logic
- **Objective:** Control a 3-way valve using temperature thresholds $T_H$ and $T_L$ (with $T_H > T_L$):
  - At or above $T_H$: open / cut off current.
  - At or below $T_L$: close / complete electric circuit.
- **Sourcing:** User wanted a ready-to-buy option on AliExpress (and also shared existing parts they already own).

## 2. Actual Hardware Identified
### Valve / Actuator
- **Belimo LR230** (230V AC, 50/60Hz, 12VA, 1W, 4 Nm, 80–110 s travel).
- **Important correction:** Earlier described as an analog proportional 0–220V valve, **but** the Belimo LR230 is a **2-position (open/close / 3-point) non-spring-return actuator**, not a 0–220V proportional analog valve.
- **Terminals (per label):** `1` = `N`, `2` = `L1` (permanent Live), `3` = switched control leg (`0%` / `100%` travel indicators).

### Existing Controller & Relays on Hand
- **REX-C100FK02-V\*NN DN:** 100–240V AC PID controller, Type K thermocouple input (`9`/`10+`), **SSR voltage pulse output** (`4+`/`5-`, $0/12\text{ V DC}$, load resistance $> 600\ \Omega$, ~20 mA max).
- **Fotek SSR-40 DA:** 3–32V DC input to 24–380V AC output solid-state relay (note: AC SSRs can exhibit off-state leakage current; keep mains/low-voltage wiring enclosed).
- **2-Channel 5V Relay Module (SRD-05VDC-SL-C):** 5V DC coils (~70–71.4 mA each, $70\ \Omega$), PC817C optocouplers, active-LOW logic, `JD-VCC` jumper. **Not a direct drop-in** for REX-C100 `4+`/`5-` (voltage, current, and polarity mismatch).

### AliExpress Options Reviewed
- **LY2NJ / HH62P + PTF08A socket (DC 12V coil option):** 8-pin DPDT, 10A 250V AC contacts. Listing notes $\le 0.9\text{ W}$ DC coil power ($I = 0.9 / 12 = 75\text{ mA}$, $R \approx 160\ \Omega$ at 12V), which still exceeds the REX-C100's safe drive limit without buffering/separate supply + flyback diode. Note contradictory listing metadata (e.g., SPDT vs. DPDT).
- **1-Channel 30A Relay Module (SLA-12VDC-SL-C):** Optocoupler + H/L jumper, bare PCB with exposed mains traces; 12V coil (~160 Ω / ~75 mA) still needs careful drive/isolation verification.
- **XH-W3001 vs. XH-W3002 (220–230V AC variants):**
  - Both are 2-position on/off controllers (NTC 10K probe, -50 °C to 110 °C, 10A output) — **no proportional positioning**.
  - **XH-W3001:** 2 buttons (Up/Down), direct start/stop entry.
  - **XH-W3002:** 3 buttons (Up/Down/SET), `P0`–`P3` menu (adds offset calibration and delayed start).

## 3. Key Compatibility Findings
1. **Direct REX-C100 $\rightarrow$ 12V/5V relay coil is risky:** REX-C100 SSR output expects $> 600\ \Omega$ (~20 mA), whereas typical 12V LY2NJ/SLA coils draw ~75 mA.
2. **Proportional vs. On/Off:** A 0–10V PID + phase-angle dimmer is not needed for the LR230's 2-position behavior.
3. **Safety:** All 230V AC mains work requires breaker lockout, verification of zero voltage, fusing/RCD protection, strain relief, and an insulated enclosure (no bare PCBs or loose adapters).

## 4. Recommended Next Steps for the Next Agent
1. Confirm which exact port/direction (`0%` vs. `100%`) the LR230 must take at $T_H$ and $T_L$ (and whether a changeover/SPDT/DPDT relay is needed).
2. Choose one path:
   - **Path A (Simplest swap):** Order **XH-W3001** or **XH-W3002** (220–230V AC SKU + NTC 10K probe) and wire the switched leg to LR230 control terminal `3` (verify `Start > Stop` behavior on the bench).
   - **Path B (Reuse REX-C100):** Buffer the 12V coil (e.g., separate 12V supply + transistor/MOSFET + flyback diode, or a qualified low-current interface relay) to switch the LR230 cleanly without SSR leakage.
3. Produce a final, verified terminal-by-terminal wiring diagram for the chosen path.