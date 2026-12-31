

class RELAY():

	def __init__(self, ctr, active_low):

		self.ctr = ctr
		self.active_low = active_low

	def activate(self):
		if self.active_low:
			print('{}: activate, set to 0'.format(self.ctr))
			self.ctr.value(0)
		else:
			print('{}: activate, set to 1'.format(self.ctr))
			self.ctr.value(1)

	def deactivate(self):
		if self.active_low:
			print('{}: deactivate, set to 1'.format(self.ctr))
			self.ctr.value(1)
		else:
			print('{}: deactivate, set to 0'.format(self.ctr))
			self.ctr.value(0)

	def is_on(self):
		# On means the relay is active. Active-low pins read 0 when on.
		value = self.ctr.value()
		if self.active_low:
			return value == 0
		return value == 1
