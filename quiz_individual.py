import random

class QuizIndividual:
    def __init__(self, problem, answer, incorrect1, incorrect2):
        self.problem = problem
        self.options = [answer, incorrect1, incorrect2]
        self.answer = answer

    def show_problem_options(self):
        print(self.problem)
        random.shuffle(self.options)
        for i, option in enumerate(self.options):
            print(str(i + 1) + '.' + option)

    def correct(self, input_answer):
        if input_answer == '1' or input_answer == '2' or input_answer == '3':
            print('あなたの解答：' + input_answer)
            input_answer_int = int(input_answer)
            input_answer_word = self.options[input_answer_int -1]
            if input_answer_word == self.answer:
                print('正解です！')
                return True
            else:
                print('不正解です...')
                return False
        else:
            print('正しく入力してください')

    def show_correct_number(correct_number):
        print('正解数は' + str(correct_number) + '/2問でした！')