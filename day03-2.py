import unittest

class TestConvertNumber(unittest.TestCase):

	def test_get_joltage(self):
		self.assertEqual(get_joltage(banks[0]),987654321111,'Wrong answer')
		self.assertEqual(get_joltage(banks[1]),811111111119,'Wrong answer')
		self.assertEqual(get_joltage(banks[2]),434234234278,'Wrong answer')
		self.assertEqual(get_joltage(banks[3]),888911112111,'Wrong answer')
		self.assertEqual(get_joltage('111111123456789'),111123456789,'Wrong answer')
		self.assertEqual(get_joltage('123456789999999'),456789999999,'Wrong answer')
		self.assertEqual(get_joltage('999999999999999'),999999999999,'Wrong answer')
		self.assertEqual(get_joltage('919191919191919'),999919191919,'Wrong answer')
		self.assertEqual(get_joltage('191919191919191'),999191919191,'Wrong answer')
		self.assertEqual(get_joltage('999999991111111'),999999991111,'Wrong answer')
		self.assertEqual(get_joltage('432432432432432'),443432432432,'Wrong answer')
		self.assertEqual(get_joltage('123123123123123'),323123123123,'Wrong answer')
		long_bank = '8879295676472661376616867284483222277533464815636138425232993434286212329432338327371364266252457516'
		self.assertEqual(get_joltage(long_bank),999998776676,'Wrong answer')
		long_bank = '9999999999998888888888887777777777776666666666665555555555554444444444443333333333332222222222221111'
		self.assertEqual(get_joltage(long_bank),999999999999,'Wrong answer')
		long_bank = '1122334455667788991122334455667788991122334455667788991122334455667788991122334455667788991122334455'
		self.assertEqual(get_joltage(long_bank),999999999955,'Wrong answer')

def get_joltage(bank):
	# start at the right of the bank and turn on battery_count digits
	# for each digit to the left 
	# 	if higher than MSD
	#   	turn on new battery
	#   	go thru exisiting switch plan to find lowest digit and turn it off
	# compute joltage from final switch plan

	# print('Bank:',bank)

	# convert bank to list and get the length
	bank = list(bank)
	lb = len(bank)

	# initialize switch_plan where x = on/off (1,0)
	switch_plan = [0 for i in range(lb)]

	# Note that len(bank) == len(switch_plan)

	# Load initial plan
	for d in range(0,lb):
		bank[d] = int(bank[d])  # Convert to integer
		# turn on the right most digits
		if d >= lb - battery_count:
			switch_plan[d] = 1
	# print(switch_plan)

	# Place better digits
	for bi in range(lb-battery_count -1,-1,-1):		
		# Get index of MSD
		mi = 0
		for si in range(bi,lb):
			if switch_plan[si] == 1:
				mi = si
				break
		# print(bi,bank[bi],mi,bank[mi])

		if bank[bi] >= bank[mi]:	
			# If the new digit is higher than the msd, turn it on
			switch_plan[bi] = 1

			# Find first instance of lowest digit 
			ld = 10
			li = bi + 1
			for si in range(li,lb):
				# found lower digit? 
				if bank[si] < ld and switch_plan[si] == 1:
					ld = bank[si]
					li = si
			# Turn off that lowest digit
			switch_plan[li] = 0

	# compute joltage
	# print(switch_plan)
	joltage = 0
	power = battery_count - 1
	for si in range(0,lb):
		if switch_plan[si] == 1:
			joltage += bank[si] * 10**power
			power -= 1
	# print('Joltage:',joltage)
	return joltage
		
def process_banks_file():
	banks = []
	with open('day03.data','r') as banks_file:
		for line in banks_file:
			banks.append(line.strip())
	return banks

banks = ['987654321111111','811111111111119','234234234234278','818181911112111']
battery_count = 12

if __name__ == '__main__':
	# unittest.main()
	banks = process_banks_file()
	total_joltage = 0
	for bank in banks:
		total_joltage += get_joltage(bank)
	print('Total joltage is', total_joltage)