import unittest

class TestConvertNumber(unittest.TestCase):

	def test_convert(self):
		current_number = start

		current_number += -68
		self.assertEqual(convert_number(current_number),82,'Wrong answer')
		current_number += -30
		self.assertEqual(convert_number(current_number),52,'Wrong answer')
		current_number += 48
		self.assertEqual(convert_number(current_number),0,'Wrong answer')
		current_number += -5
		self.assertEqual(convert_number(current_number),95,'Wrong answer')
		current_number += 60
		self.assertEqual(convert_number(current_number),55,'Wrong answer')
		current_number += -55
		self.assertEqual(convert_number(current_number),0,'Wrong answer')
		current_number += -1
		self.assertEqual(convert_number(current_number),99,'Wrong answer')
		current_number += -99
		self.assertEqual(convert_number(current_number),0,'Wrong answer')
		current_number += 14
		self.assertEqual(convert_number(current_number),14,'Wrong answer')
		current_number += -82
		self.assertEqual(convert_number(current_number),32,'Wrong answer')

	def test_next_move(self):
		self.assertEqual(compute_next_move('L68'),-68,'Wrong move')
		self.assertEqual(compute_next_move('R48'),48,'Wrong move')
		self.assertEqual(compute_next_move('X11'),None,'Wrong move')
		self.assertEqual(compute_next_move('LOL'),None,'Wrong move')

	def test_run_combination(self):
		self.assertEqual(run_combination(moves),3,'Wrong count')


def convert_number(num_in):
	if num_in in range(0,100):
		return num_in
	if num_in < 0:
		num_in = 100 - abs(num_in)
	elif num_in > 99:
		num_in = num_in - 100
	return convert_number(num_in)

def compute_next_move(move_in):
	direction = move_in[0:1]
	distance = move_in[1:]
	# print(move_in,direction,distance)
	if direction not in ('L','R'):
		return None
	if distance.isnumeric() == False:
		return None
	move_out = int(distance)
	if direction == 'L':
		move_out *= -1
	return move_out

def run_combination(moves):
	zero_count = 0
	position = start
	for move in moves:
		position = convert_number(position + compute_next_move(move))
		if position == 0:
			zero_count += 1
	return zero_count

def process_moves_file():
	moves = []
	with open('day01.data','r') as moves_file:
		for line in moves_file:
			moves.append(line.strip())
	print(run_combination(moves),'Zeros found')



start = 50
# moves = ['L68','L30','R48','L5','R60','L55','L1','L99','R14','L82']

if __name__ == '__main__':
	# unittest.main()
	process_moves_file()