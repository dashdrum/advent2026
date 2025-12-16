import unittest

class TestConvertNumber(unittest.TestCase):

	def test_unpack(self):
		id_ranges = unpack_ranges(ranges)
		self.assertEqual(id_ranges[0],'11-22','Bad ID Range ' + id_ranges[0])
		self.assertEqual(id_ranges[len(id_ranges) - 1],'2121212118-2121212124',
			'Bad ID Range ' + id_ranges[len(id_ranges) - 1])

	def test_process_id_range(self):
		self.assertEqual(process_id_range('11-22'),(2,33),'Bad invalid count in range')		
		self.assertEqual(process_id_range('95-115'),(2,210),'Bad invalid count in range')	
		self.assertEqual(process_id_range('1188511880-1188511890'),(1,1188511885),'Bad invalid count in range')
		self.assertEqual(process_id_range('2121212118-2121212124'),(1,2121212121),'Bad invalid count in range')
		self.assertEqual(process_id_range('1698522-1698528'),(0,0),'Bad invalid count in range')
		self.assertEqual(process_id_range('565653-565659'),(1,565656),'Bad invalid count in range')
		self.assertEqual(process_id_range('446443-446449'),(1,446446),'Bad invalid count in range')

	def test_process_id(self):
		self.assertEqual(invalid_id(11),True,'Wrong invalid result')
		self.assertEqual(invalid_id(12),False,'Wrong invalid result')
		self.assertEqual(invalid_id(111),True,'Wrong invalid result')
		self.assertEqual(invalid_id(112),False,'Wrong invalid result')
		self.assertEqual(invalid_id(446446),True,'Wrong invalid result')
		self.assertEqual(invalid_id(446443),False,'Wrong invalid result')

def unpack_ranges(ranges):
	return ranges.split(',')

def invalid_id(id):
	#  Convert to string, compare adjacent substrings by length (1 thru half of length plus 1)
	#  If repeat found, continue thru end of string to rule out partial repeats
	idstr = str(id)
	for i in range(1,len(idstr) // 2 + 1):  # substr length
		for j in range(0, len(idstr) - i,i): # starting point
			if idstr[j:j+i] != idstr[j+i:j+(i*2)]:
				break  
		else:
			return True      # ID is invalid
	return False         # ID is valid

def process_id_range(id_range):
	invalid_count = 0
	invalid_total = 0
	start, stop = id_range.split('-')
	for id in range(int(start), int(stop) + 1):
		if invalid_id(id):
			# print(id)
			invalid_count += 1
			invalid_total += id
	return invalid_count, invalid_total

def process_data_file():
	with open('day02.data','r') as range_file:
		return range_file.read()

# Example data
ranges = '''11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124'''

if __name__ == '__main__':
	# unittest.main()
	ranges = process_data_file()		
	id_ranges = unpack_ranges(ranges)
	invalid_count = invalid_total = 0;
	for id_range in id_ranges:
		range_invalid_count, range_invalid_total = process_id_range(id_range)
		invalid_count += range_invalid_count
		invalid_total += range_invalid_total
	print(invalid_count, 'Invalid IDs found')
	print('Totaling', invalid_total)