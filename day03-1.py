import unittest

class TestConvertNumber(unittest.TestCase):

	def test_get_joltage(self):
		self.assertEqual(get_joltage(banks[0]),98,'Wrong answer')
		self.assertEqual(get_joltage(banks[1]),89,'Wrong answer')
		self.assertEqual(get_joltage(banks[2]),78,'Wrong answer')
		self.assertEqual(get_joltage(banks[3]),92,'Wrong answer')

def get_joltage(bank):
	digit1 = digit2 = index1 = index2 = 0
	for index, character in enumerate(bank):
		if int(character) > digit1 and index + 1 < len(bank):
			digit2 = index2 = 0
			digit1 = int(character)
			index1 = index
		elif int(character) > digit2:
			digit2 = int(character)
			index2 = index
	if index1 < index2:
		return (digit1 * 10) + digit2
	else:
		return (digit2 * 10) + digit1
		
def process_banks_file():
	banks = []
	with open('day03.data','r') as banks_file:
		for line in banks_file:
			banks.append(line.strip())
	return banks

banks = ['987654321111111','811111111111119','234234234234278','818181911112111']
total_joltage = 0

if __name__ == '__main__':
	# unittest.main()
	banks = process_banks_file()
	for bank in banks:
		total_joltage += get_joltage(bank)
	print('Total joltage is', total_joltage)