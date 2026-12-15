from quiz_individual import QuizIndividual

correct_number = 0

quiz_individual1 = QuizIndividual('富士山の標高は何mですか？', '3,776m', 
                                  '5,776m', '2,776m')

quiz_individual1.show_problem_options()

input_answer1 = input('問1の答えを入力してください：')
is_correct1 = quiz_individual1.correct(input_answer1)
if is_correct1:
    correct_number += 1

quiz_individual2 = QuizIndividual('帯を結ぶ時に形を整えて締める道具は次のうちどれでしょう？',
                                   '帯枕', '帯板', '腰紐')

quiz_individual2.show_problem_options()

input_answer2 = input('問2の答えを入力してください：')
is_correct2 = quiz_individual2.correct(input_answer2)
if is_correct2:
    correct_number += 1

QuizIndividual.show_correct_number(correct_number)
