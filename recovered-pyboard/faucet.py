from config import config
from machine import Pin
from time import sleep
from relay import RELAY


class FAU():

	def __init__(self):
		self.ctr_1 = Pin(Pin.board.X12, Pin.OUT)
		self.ctr_2 = Pin(Pin.board.X11, Pin.OUT)
		self.relay_1 = RELAY(self.ctr_1, active_low = True)
		self.relay_2 = RELAY(self.ctr_2, active_low = True)

		self.close(config.fau.range)

		self.current_position = 0
		self.lower_position = config.fau.lower_position

	def close(self, time):
		self.relay_1.activate()
		self.relay_2.activate()
		sleep(time)
		self.relay_1.deactivate()
		self.relay_2.deactivate()

	def open(self, time):
		self.relay_2.deactivate()
		self.relay_1.activate()
		sleep(time)
		self.relay_1.deactivate()

	def positioning(self, new_position):
		if new_position > self.current_position:
			if new_position > config.fau.range:
				new_position = config.fau.range
			self.open(new_position - self.current_position)
		elif new_position < self.current_position:
			if new_position < self.lower_position:
				new_position = self.lower_position
			self.close(self.current_position - new_position)

		self.current_position = new_position

	def get_current_position(self):
		return self.current_position

	def set_lowr_position(self, update, inc, dec):
		if inc and not dec and not self.lower_position >= config.fau.range:
			self.lower_position += 1
		elif dec and not inc and not self.lower_position <= 0:
			self.lower_position -= 1
		if update:
			self.positioning(self.lower_position)
		return self.lower_position
