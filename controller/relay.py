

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
