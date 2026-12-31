from config import config

def clamp_position(position, full_travel=None):
    if full_travel is None:
        full_travel = config.fau.open_travel_time
    if position < 0:
        return 0
    if position > full_travel:
        return full_travel
    return position

def proportion_position(
    measured_temp,
    set_temp=None,
    low_temp=None,
    high_temp=None,
    open_travel_time=None,
):
    if low_temp is None:
        low_temp = config.tmp_set.min

    if set_temp is None:
        if high_temp is None:
            set_temp = config.tmp_set.max
        else:
            set_temp = high_temp
    if high_temp is None:
        high_temp = config.tmp_set.max
    if set_temp > high_temp:
        set_temp = high_temp
    if open_travel_time is None:
        open_travel_time = config.fau.open_travel_time

    if measured_temp <= low_temp:
        position = 0
    elif set_temp <= low_temp or measured_temp >= set_temp:
        position = open_travel_time
    else:
        open_part = (measured_temp - low_temp) / float(set_temp - low_temp)
        position = open_part * open_travel_time
    return clamp_position(position, open_travel_time)

def valve_is_open(current_position):
    return current_position > 0

def measured_temp_for_valve(
    sensor_1,
    sensor_2,
    set_temp,
    current_position,
    two_sensor_mode,
    low_temp=None,
):
    if low_temp is None:
        low_temp = config.tmp_set.min

    if not two_sensor_mode or sensor_2 is None:
        return sensor_1

    if valve_is_open(current_position):
        return sensor_1

    if sensor_2 >= set_temp:
        return sensor_2

    if sensor_1 > low_temp:
        return low_temp
    return sensor_1

def target_position(
    sensor_1,
    set_temp,
    sensor_2=None,
    current_position=0,
    two_sensor_mode=False,
):
    measured = measured_temp_for_valve(
        sensor_1,
        sensor_2,
        set_temp,
        current_position,
        two_sensor_mode,
    )
    return proportion_position(measured, set_temp=set_temp)
