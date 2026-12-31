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

Low 40 is now the live board lower limit. The example with low 40 and set 55 is the live formula.
