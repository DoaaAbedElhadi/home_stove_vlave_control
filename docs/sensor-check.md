# Sensor check

Date: 2026-12-31. Recovered `temp_sens.py` was read. It was not changed. No new module was written. Nothing was written to the pyboard. The valve was not run.

## 1. What the recovered code reads

The live read path is MAX6675-style K type data. It is not MAX31865 data.

The only MAX31865 text in the recovered file is a comment:

```
# from adafruit_max31865 import MAX31865
```

That comment is a naming leftover. The live code never imports or calls MAX31865.

Quoted bit math from recovered `SENSOR.temp_c`:

```
temp = data[0] << 8 | data[1]
if temp & 0x0001:
    return config.temp_sens.fault_data  # Fault reading data.
temp >>= 2
if temp & 0x2000:
    temp -= 16384  # Sign bit set, take 2's compliment.
return round(self.tc.correction(int(temp * 0.25)))
```

The read itself:

```
data = bytearray(4)
self.cs.low()
self.spi.readinto(data)
self.cs.high()
temp = self.temp_c(data)
```

Why this is not MAX31865:

- Official MAX31865 sheet: RTD-to-digital converter for PT100 to PT1000. SPI uses address writes. Config is register `00h` / write `80h`. RTD data is in registers `01h` and `02h`. The 15-bit value is a resistance ratio. Fault is bit D0 of the RTD LSBs register. Temperature comes from Callendar-Van Dusen, or from the rough line `Temperature ≈ (ADC code/32) – 256`. Nominal resolution is 0.03125°C.
- Recovered code never writes a register. It never uses a resistance ratio. It never uses Callendar-Van Dusen. It multiplies by `0.25`. That `0.25` is the MAX6675 step, not an RTD step.

Why this is MAX6675-style, and still a real mismatch:

Official MAX6675 sheet, serial word:

- 16 clock cycles.
- D15 dummy sign bit, always 0.
- D14–D3: 12-bit temperature, MSB first.
- D2: high when the thermocouple input is open.
- D1: device ID, low.
- D0: three-state.
- All zeros = 0°C. All ones = +1023.75°C. Each count is 0.25°C.
- Datasheet decode: take D14–D3, then multiply by 0.25. In bits: `(word >> 3) & 0x0FFF`, then `* 0.25`. Open detect is `word & 0x0004` (D2).

Recovered decode:

- Uses the first 16 bits. That matches a MAX6675 word length.
- Multiplies by `0.25`. That matches MAX6675 resolution.
- Fault check is `temp & 0x0001`. That is D0, the three-state bit. The sheet says open detect is D2.
- Then `temp >>= 2`, not `>> 3`. After `>> 2`, the 12-bit value sits one bit too high, so the raw number is about twice the datasheet temperature.
- Then old factors run: sensor 1 `0.441871 * temp + 0.646635`, sensor 2 `0.44858 * temp + 1.38136`. Those factors sit on top of the doubled raw number.

Worked example, using a datasheet MAX6675 word for 25.00°C (`0x0320`):

- Datasheet decode: 25.00°C.
- Recovered raw after `>> 2` and `* 0.25`: 50.
- After sensor 1 correction and `round`: 23.
- If D2 is set (open probe), recovered code still returns a temperature. Datasheet decode would treat that as open.
- If D0 is set, recovered code returns fault `-254`. The sheet does not name D0 as the open bit.

So this is not only a naming issue.

- The MAX31865 comment is naming only.
- The live path is a real mismatch with both chips: it is not MAX31865 math, and it is not the MAX6675 bit math from the sheet.

An earlier recovery note said the SPI decode matches MAX31865-style RTD data. That claim does not match the quoted bit math.

A new module is needed later, if the board must follow the MAX6675 sheet. Do not edit recovered `temp_sens.py`. Do not write that new module in this step. The old factors belong to the old decode. A new decode cannot keep those factors as if they were datasheet facts.

## 2. Official sheets

### MAX6675

Official sheet: Analog Devices / Maxim, MAX6675, Cold-Junction-Compensated K-Thermocouple-to-Digital Converter (0°C to +1024°C), Rev 3, 6/21.

https://www.analog.com/media/en/technical-documentation/data-sheets/max6675.pdf

What the sheet says:

- Direct digital conversion of a type-K thermocouple.
- Cold-junction compensation.
- SPI-compatible, read-only, 12-bit.
- Resolution 0.25°C.
- Reads as high as +1024°C. Hot junction 0°C to +1023.75°C.
- Chip ambient / cold end: −20°C to +85°C.
- Supply VCC: 3.0 V to 5.5 V.
- Open thermocouple: bit D2 goes high. T− must be grounded for that detector.
- Pins: GND, T−, T+, VCC, SCK, CS, SO. No data-in pin. Read uses CS, SCK, and SO.
- Conversion time 0.17 s to 0.22 s.
- Temperature error, TA = +25°C, 0°C to +700°C: ±8 LSB at 3.3 V, ±9 LSB at 5 V. 1 LSB = 0.25°C, so ±8 LSB is ±2°C.
- Cold-junction compensation error: ±3.0°C, TA = −20°C to +85°C.
- The sheet gives no user calibration steps, no offset register, and no gain register.
- Best cold-junction result: thermocouple cold junction and the MAX6675 at the same temperature. Keep heat sources away from the chip.

Seller notes for the MAX6675 board, written next to the sheet, not as sheet facts:

- 0–800°C. Sheet: 0°C to +1024°C.
- 0.25°C resolution. Sheet: same.
- 3–5.5 V. Sheet: 3.0 V to 5.5 V.
- SPI 3 wire. Sheet: CS, SCK, SO.
- Cold junction. Sheet: yes.
- Break detect. Sheet: open thermocouple on D2.

### K type probe

No maker datasheet was given for this probe. The official type-K source used here is IEC 60584-1:2013, Thermocouples – Part 1: EMF specifications and tolerances.

https://webstore.iec.ch/en/publication/2521

What IEC 60584-1 says:

- Type K: nickel-chromium / nickel-aluminium.
- EMF tables use a 0°C reference junction.
- Type K polynomial range in this edition: up to 1 300°C.
- Table 12 tolerances apply to new wire, normally 0.13 mm to 3.2 mm diameter. They do not allow for drift in use.
- Type K Class 1: ±1.5°C or ±0.004 × |t|, whichever is greater, −40°C to 1 000°C.
- Type K Class 2: ±2.5°C or ±0.0075 × |t|, whichever is greater, −40°C to 1 200°C.
- Type K Class 3: ±2.5°C or ±0.015 × |t|, −200°C to 40°C.
- The seller probe class was not stated. Do not assume Class 1 or Class 2.

IEC 60584-3:2021 covers extension and compensating cables. Type KX cable: same alloys as type K, Class 1 ±1.5°C, Class 2 ±2.5°C, cable range −25°C to +200°C. The seller did not say the 1.5 m lead is KX.

Seller notes for the probe, not IEC facts:

- K type.
- 0–600°C.
- 2 wires.
- 1.5 m.
- Probe 6 mm.

IEC 60584-1 does not state 6 mm, 1.5 m, or 0–600°C.

MAX31865 sheet, used only to compare the recovered code:

https://www.analog.com/media/en/technical-documentation/data-sheets/MAX31865.pdf

## 3. Calibration note

The MAX6675 sheet does not give a calibration method. IEC 60584-1 gives type-K tolerances. It does not give a home calibration method.

Doaa thinks the sensors may need calibration. That is a thought to check. It is not a proven fault.

Project check, not a datasheet method:

1. Keep the controller off the heating system.
2. Use room temperature, or cold or hot water that Doaa brings.
3. Put the probe tip and the other thermometer in the same water, or both in room air. Doaa named the other thermometer `c_sens`.
4. Wait until both readings settle.
5. Write both numbers, the time, and which probe and which board were used.
6. Check each sensor and its board on its own.

Where each one can be checked:

- Sensor 1 is installed on the upper hot outlet tube. It cannot come to the bench. Check it in place, with the other thermometer at that same place.
- Sensor 2 can be tested offline.
- The spare K type 200 mm probe can be tested offline.

A check of sensor 2, or of the spare probe, does not prove the same result for sensor 1. A check of one board does not prove the other board.

Do not copy old `FACTOR_1` / `FIX_1` / `FACTOR_2` / `FIX_2` onto a new decode. Those numbers belong to the recovered math.

This step did not run a full calibration. Doaa named the other thermometer `c_sens`. Later readings were recorded. They are a record only. They are not a calibration, and they are not a calibration fix.

Earlier board readings:

- Other thermometers: 21.6, 22.6, 23
- Sensor 1 shows 26
- Sensor 2 shows 25

Cold-water check, 2026-12-31:

- Both sensors and another thermometer were in cold water.
- The other thermometer showed 12.
- After a long time, sensor 1 showed 16.
- After a long time, sensor 2 showed 15.
- This is a recorded reading. It is not a calibration fix.
- No offset was added.

Later recorded reading, 2026-12-31:

- Doaa named the other thermometer `c_sens`.
- `c_sens` showed 13.8.
- Sensor 1 showed 17.
- Sensor 2 showed 16.
- Close relays stayed on.
- This is a recorded reading only. It is not a calibration fix.
- No offset was added.

Live readings after the freeze fix and the faster display change, 2026-12-31. `c` is `c_sens`. `1` is sensor 1 display. `2` is sensor 2 display.

- c=16.2 1=20 2=19
- c=32 1=32 2=32
- c=37.1 1=38 2=37
- c=39.4 1=41 2=40
- c=40.9 1=44 2=42
- c=44.5 1=45 2=44
- c=40.9 1=42 2=42
- c=54.3 1=54 2=55
- c=58.2 1=58 2=58
- c=56.8 1=56 2=56
- c=56.2 1=55 2=54
- c=55.5 1=54 2=53
- c=56.8 1=58 2=58
- c=50.4 1=51 2=51
- c=59.6 1=60 2=60
- c=61.9 1=64 2=64
- c=63.5 1=66 2=65

- Displays follow `c_sens` up and down.
- Freeze looks fixed. Displays follow temperature.
- Faster display shows the latest sample about every 0.25 s.
- Most gaps are about 1 to 3 degrees.
- Cold start was high (16.2 vs 20 and 19).
- Gap is not constant, so calibration stays open.
- This is a recorded reading only. It is not a calibration fix.
- No offset was added.

Current status, 2026-12-31:

- Freeze looks fixed. Displays follow temperature.
- Faster display shows the latest sample about every 0.25 s.
- Calibration is still open.
- Doaa is not fully sure about `c_sens`.
- No offset was added.

Do not invent a calibration method or an offset from these numbers. Calibration stays pending.

## Pins, for a later test

- Sensor 1: chip select `X5`, SO `X7`, SCK `X6`. Bus `SPI(1)`.
- Sensor 2: chip select `Y5`, SO `Y7`, SCK `Y6`. Bus `SPI(2)`.
- Mode: `X1`.

## How to test later

Do not write files to the board in this step. Do not run the valve.

When a later session can run a sensor read:

1. Keep the controller off the heating system.
2. Read one sensor at a time.
3. Compare with the other thermometer, `c_sens`, as above.
4. Record the raw SPI bytes if a later tool can print them. The recovered display value is after the old decode and the old factors.
5. Do not treat this note as a finished calibration.
