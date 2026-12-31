# Valve step time

This note keeps the valve step time formula. Use it later when you need the same numbers.

## Formula

```
position = (measured_temp - low_temp) / (set_temp - low_temp) * open_travel_time
```

## Travel times

- `open_travel_time` is 105 seconds
- `close_travel_time` is 105 seconds

## Step time for 1 degree

```
step time for 1 degree = open_travel_time / (set_temp - low_temp)
```

## Example

Low 40 and set 55 gives `105 / 15 = 7` seconds per degree.

## Ends

- At the low temperature the valve is closed
- At the set temperature the valve is fully open

## Live board

The live board lower limit is 40. The high limit is 99.

The set temperature stays between 40 and 99.

Live set temperature is 61. Doaa said 61 is OK.

Low 40 and set 61 gives `105 / 21 = 5` seconds per degree.

Step time for 1 degree = `105 / (set - low)`.
