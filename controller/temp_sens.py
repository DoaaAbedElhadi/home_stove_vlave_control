from tm1637 import TM1637
from machine import Pin
from machine import SPI
from config import config
from time import sleep
import _thread
from time import time

# from adafruit_max31865 import MAX31865

class TempCorrection():
    FACTOR_1 = 0.441871
    FIX_1 = 0.646635
    FACTOR_2 = 0.44858
    FIX_2 = 1.38136

    # FACTOR_1 = 1
    # FIX_1 = 0
    # FACTOR_2 = 1
    # FIX_2 = 0

    # S_FACTOR_1 = -0.00012848
    # FACTOR_1 = 0.462111
    # FIX_1 = -0.129625

    # S_FACTOR_2 = -0.000248844
    # FACTOR_2 = 0.486389
    # FIX_2 = -0.0155035

    def __init__(self, sensor):
        self.sensor = sensor

    def correction(self, temp):
        factor = eval('TempCorrection.FACTOR_{0}'.format(self.sensor))
        fix = eval('TempCorrection.FIX_{0}'.format(self.sensor))
        t = factor * temp + fix
        # print('{}:{} => {}'.format(self.sensor, temp, t))
        # s_factor = eval('TempCorrection.S_FACTOR_{0}'.format(self.sensor))
        # factor = eval('TempCorrection.FACTOR_{0}'.format(self.sensor))
        # fix = eval('TempCorrection.FIX_{0}'.format(self.sensor))
        # t = s_factor * pow(temp, 2) + factor * temp + fix
        return t


class DISPLAY():
    CLK_PIN = {}
    CLK_PIN[1] = Pin.board.Y1
    CLK_PIN[2] = Pin.board.X9
    DIO_PIN = {}
    DIO_PIN[1] = Pin.board.Y2
    DIO_PIN[2] = Pin.board.X10
    DEVICES = {}
    ACTIVE_SENSORS = 1
    VAL1 = config.temp_sens.fault_data
    VAL2 = config.temp_sens.fault_data

    def __init__(self, sensor = None):

        self.sensor = sensor
        print('Init display {}, DIO:{}, CLK:{}'.format(self.sensor, DISPLAY.DIO_PIN[self.sensor], DISPLAY.CLK_PIN[self.sensor]))
        if self.sensor > 2:
            print('Max available sensors are 2 and not {}!'.format(self.sensor))

        self.display = TM1637(
                                clk = DISPLAY.CLK_PIN[self.sensor],
                                dio = DISPLAY.DIO_PIN[self.sensor])
        DISPLAY.DEVICES[self.sensor] = self.display
        DISPLAY.VAL = config.temp_sens.fault_data
        self.display.show('')
        self.display.show(str(DISPLAY.VAL))

    def display_temp(self, temp):
        self.display.show('')
        self.display.temperature(temp)
        # if DISPLAY.ACTIVE_SENSORS == 1:
        #     self.display.show('')
        #     self.display.temperature(temp)
        # elif DISPLAY.ACTIVE_SENSORS == 2:
        #     try:
        #         exec('DISPLAY.VAL{} = {}'.format(self.sensor, temp))
        #     except Exception as e:
        #         self.display.show('')
        #         self.display.show(config.temp_sens.fault_data_str)
        #         print('Max available sensors are 2 and not {}!'.format(self.sensor))
        #         print(e)
        #         return
        #     # self.display.temperature2(DISPLAY.VAL1, DISPLAY.VAL2)
        #     self.display.show('')
        #     self.display.show(str(DISPLAY.VAL1) + str(DISPLAY.VAL2))
        # else:
        #     print('Max available sensors are 2 and not {}!'.format(DISPLAY.ACTIVE_SENSORS))
        #     print('Resetting it to 2.')
        #     DISPLAY.ACTIVE_SENSORS = 2

    @staticmethod
    def reset_display(num):
        display = DISPLAY.DEVICES[num]
        display.show('')
        display.show(config.temp_sens.fault_data_str)


class SENSOR:
    MEASUREMENT_PERIOD_MS = 1000
    # SCK_PIN = Pin(Pin.board.Y6, Pin.OUT)
    # SO_PIN = Pin(Pin.board.Y7, Pin.IN)

    def __init__(self, spi_num, cs):

        self.spi_num = spi_num
        self.cs = cs

        self.tc = TempCorrection(self.spi_num)

        self.spi = SPI(self.spi_num)

        self.display = DISPLAY(self.spi_num)

        self.temp_samples = []
        self.temp = config.temp_sens.fault_data

        _thread.start_new_thread(self._read, [])

    def temp_c(self, data):
        temp = data[0] << 8 | data[1]
        if temp & 0x0001:
            # print('[SENSOR {}]: Failed to read data [{}]'.format(self.spi_num, data))
            return config.temp_sens.fault_data  # Fault reading data.
        temp >>= 2
        if temp & 0x2000:
            temp -= 16384  # Sign bit set, take 2's compliment.
        return round(self.tc.correction(int(temp * 0.25)))

    def temp_add(self, temp):
        self.temp_samples.append(temp)
        if len(self.temp_samples) > config.temp_sens.len_array:
            self.temp_samples = self.temp_samples[-config.temp_sens.len_array:]
        self.temp = int(sum(self.temp_samples) / len(self.temp_samples))

    def _read(self):
        while True:
            try:
                # print('SL: {}'.format(time()))
                data = bytearray(4)
                self.cs.low()
                self.spi.readinto(data)
                self.cs.high()
                temp = self.temp_c(data)
                self.temp_add(temp)
                # print('SLEEP: {}'.format(config.temp_sens.sample_interval))
                sleep(config.temp_sens.sample_interval)
            except Exception as e:
                print(e)
            # finally:
            #     print('EL: {}'.format(time()))

    def get_temp(self):
        print(self.temp)
        print(self.temp_samples)
        self.display.display_temp(self.temp)
        return self.temp

