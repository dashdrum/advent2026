import unittest

class TestConvertNumber(unittest.TestCase):

	def test_parse_move(self):
		self.assertEqual(parse_move('L68'),(-1,68),'Parse error')
		self.assertEqual(parse_move('R48'),(1,48),'Parse error')
		self.assertEqual(parse_move('X11'),(0,11),'Parse error')
		self.assertEqual(parse_move('LOL'),(-1,0),'Parse error')
		self.assertEqual(parse_move('L100'),(-1,100),'Parse error')
		self.assertEqual(parse_move('R9942'),(1,9942),'Parse error')

	def test_compute_next_move(self):
		print('Example values')
		self.assertEqual(compute_next_move(50,'L68'), (82,1), 'Compute Move error')
		self.assertEqual(compute_next_move(82,'L30'),(52,0), 'Compute Move error')
		self.assertEqual(compute_next_move(52,'R48'),(0,1), 'Compute Move error')
		self.assertEqual(compute_next_move(0,'L5'),(95,0), 'Compute Move error')
		self.assertEqual(compute_next_move(95,'R60'), (55,1), 'Compute Move error')
		self.assertEqual(compute_next_move(55,'L55'), (0,1), 'Compute Move error')
		self.assertEqual(compute_next_move(0,'L1'), (99,0), 'Compute Move error')
		self.assertEqual(compute_next_move(99,'L99'),(0,1), 'Compute Move error')
		self.assertEqual(compute_next_move(0,'R14'),(14,0), 'Compute Move error')
		self.assertEqual(compute_next_move(14,'L82'),(32,1), 'Compute Move error')			
		self.assertEqual(compute_next_move(50,'R1000'), (50,10), 'Compute Move error')	
		print('#-------------------------------------------------------------------#')
		# self.assertEqual(compute_next_move(52,'L52'), (0,1), 'Compute Move error')
		# self.assertEqual(compute_next_move(50,'R942'), (92,9), 'Compute Move error')
		# self.assertEqual(compute_next_move(50,'R3'), (53,0), 'Compute Move error')	
		# self.assertEqual(compute_next_move(15,'L410'), (5,4), 'Compute Move error')
		# self.assertEqual(compute_next_move(55,'L755'), (0,8), 'Compute Move error')
		# self.assertEqual(compute_next_move(15,'L420'), (95,5), 'Compute Move error')

		print('Start at zero')
		self.assertEqual(compute_next_move(0,'L5'),(95,0), 'Compute Move error')
		self.assertEqual(compute_next_move(0,'R14'),(14,0), 'Compute Move error')	
		self.assertEqual(compute_next_move(0,'L100'), (0,1), 'Compute Move error')			
		self.assertEqual(compute_next_move(0,'L125'), (75,1), 'Compute Move error')	
		self.assertEqual(compute_next_move(0,'R100'), (0,1), 'Compute Move error')		
		self.assertEqual(compute_next_move(0,'R625'), (25,6), 'Compute Move error')	
		print('Start at > 0')
		self.assertEqual(compute_next_move(82,'L30'),(52,0), 'Compute Move error')	
		self.assertEqual(compute_next_move(55,'L55'), (0,1), 'Compute Move error')	
		self.assertEqual(compute_next_move(14,'L82'),(32,1), 'Compute Move error')	
		self.assertEqual(compute_next_move(50,'L123'), (27,1), 'Compute Move error')
		self.assertEqual(compute_next_move(99,'L99'),(0,1), 'Compute Move error')	
		self.assertEqual(compute_next_move(23,'L125'), (98,2), 'Compute Move error')
		self.assertEqual(compute_next_move(52,'R47'),(99,0), 'Compute Move error')	
		self.assertEqual(compute_next_move(52,'R49'),(1,1), 'Compute Move error')	
		self.assertEqual(compute_next_move(52,'R347'),(99,3), 'Compute Move error')	
		self.assertEqual(compute_next_move(52,'R249'),(1,3), 'Compute Move error')	
		print('End at zero')
		# self.assertEqual(compute_next_move(5,'L5'),(0,1), 'Compute Move error')
		self.assertEqual(compute_next_move(86,'R14'),(0,1), 'Compute Move error')	
		# self.assertEqual(compute_next_move(11,'L111'), (0,2), 'Compute Move error')			
		self.assertEqual(compute_next_move(65,'R735'), (0,8), 'Compute Move error')	


	def test_run_combination(self):
		print('#-------------------------------------------------------------------#')
		self.assertEqual(run_combination(moves),6,'Wrong count')

def parse_move(move_in):
	# Returns direction and distance in integer form
	direction = 1 if move_in[0:1] == 'R' else (-1 if move_in[0:1] == 'L' else 0)
	try:
		distance = int(move_in[1:])
	except ValueError:
		distance = 0
	return direction, distance

def compute_next_move(position_in, move_in):
	# Returns the new position and the zero count for the move
	position = position_in
	move_zero_count = 0
	direction, distance = parse_move(move_in)
	full_turns = distance // 100
	move_zero_count += full_turns
	remainder = distance % 100
	position += remainder * direction
	if position == 0 and direction == -1 and remainder == position_in and remainder != 0:
		move_zero_count += 1
	elif position < 0:
		position = 100 - abs(position)
		if position_in > 0:
			# We only want to count when the dial has passed zero along the way
			# Not when it starts at zero
			move_zero_count += 1
	elif position > 99:
		position = position - 100
		move_zero_count += 1
	print('In:',position_in,move_in,"Dir:", direction, 'Distance',distance, 'Full turns',full_turns, 'Remainder',remainder,'Pos:', position,'Zeros',move_zero_count)
	return position, move_zero_count

def run_combination(moves):
	zero_count = 0
	position = start
	for move in moves:
		position, move_zero_count = compute_next_move(position, move)
		zero_count += move_zero_count
	return zero_count

def process_moves_file():
	moves = []
	with open('day01.data','r') as moves_file:
		for line in moves_file:
			moves.append(line.strip())
	return moves

start = 50
# for testing
moves = ['L68','L30','R48','L5','R60','L55','L1','L99','R14','L82']

if __name__ == '__main__':
	#unittest.main()
	moves = process_moves_file()
	print(run_combination(moves), 'Zeros found')



''' Cases:

	Start at zero:
		Go left up to 99 clicks - 0
		Go right up to 99 clicks - 0
		Go left 100 clicks - 1
		Go left more than 100 clicks - //100
		Go right 100 clicks - 1
		Go right more than 100 clicks - //100

	Start at > 0:
		Go left less than start - 0
		Go left same as start - 1
		Go left more than start and less than 100 - 1
		Go left with remainder less than start - //100
		Go left with remainder same as start - //100 + 1
		Go left with remainder more than start - //100 + 1
		Go right new position < 100 - 0
		Go right new position > 100 - 1
		Go right > 100 with new position < 100 - //100
		Go right > 100 with new position > 100 - //100 + 1

	End at zero:
		Go left up to 99 clicks (start = distance)- 1
		Go right up to 99 clicks (start + distance = 100)- 1
		Go left more than 100 clicks (start = remainder) - //100 + 1
		Go right more than 100 clicks (remainder + start = 100) - //100 + 1
'''