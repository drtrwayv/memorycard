#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, QRadioButton, QPushButton, QLabel, QButtonGroup)
from random import *

class Question:
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

q1 = Question('Государственный язык Канады?', 'Канадский', 'Французский', 'Американский', 'Русский')
q2 = Question('Как дела у носорогов?', 'Плохо', 'Клево', 'Ужасно', 'Отвратительно')
q3 = Question('Зачем люд дышат?', 'Послезавтра', 'Чтобы выжить', 'Потому что они зайки', 'Москва')
q4 = Question('Почему?', 'Нет причины', 'Потому что пасмурно', 'Да', 'Нет')
q5 = Question('Кто говорит мышкой в потолок?', 'Нет', 'Никто', 'Да', 'Парк отдыха')

qwerf = []
qwerf.append(q1)
qwerf.append(q2)
qwerf.append(q3)
qwerf.append(q4)
qwerf.append(q5)

def showcorrect(res):
    label2.setText(res)
    show_result()

def check_answer():
    if answers[0].isChecked():
        showcorrect('Правильно')
    elif answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
        showcorrect('Неправильно')
    window_score += 1

def ask(question: Question):
    shuffle(answers)
    answers[0].setText(question.right_answer)
    answers[1].setText(question.wrong1)
    answers[2].setText(question.wrong2)
    answers[3].setText(question.wrong3)
    label.setText(question.question)
    label2.setText(question.right_answer)
    show_question()

def show_result():
    RadioGroupBox.hide()
    RadioGroupBox2.show()
    but.setText('Следующий вопрос')

def show_question():
    RadioGroupBox.show()
    RadioGroupBox2.hide()
    but.setText('Ответить') 
    RadioButton1.setExclusive(False)
    rbtn1.setChecked(False)
    rbtn2.setChecked(False)
    rbtn3.setChecked(False)
    rbtn4.setChecked(False)
    RadioButton1.setExclusive(True)

def start_test():
    if but.text() == 'Ответить':
        check_answer()
    else:
        next_question()

def next_question():
    cur_question = randint(0, len(qwerf) - 1)
    q = qwerf[cur_question]
    ask(q)
    window_total += 1


app = QApplication([])
win = QWidget()

label = QLabel('Какой национальности не существует?')

#первый
RadioGroupBox = QGroupBox('Варианты ответа')

rbtn1 = QRadioButton('Энцы')
rbtn2 = QRadioButton('Смурфы')
rbtn3 = QRadioButton('Чулымцы')
rbtn4 = QRadioButton('Алеуты')

answers = [rbtn1, rbtn2, rbtn3, rbtn4]

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(rbtn1)
layout_ans2.addWidget(rbtn2)
layout_ans3.addWidget(rbtn3)
layout_ans3.addWidget(rbtn4)

layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)
#конец первого


#второй
RadioGroupBox2 = QGroupBox('Результат теста')

label1 = QLabel('Прав ты или нет?')
label2 = QLabel('Ответ будет тут!')

lv = QVBoxLayout()
lv.addWidget(label1)
lv.addWidget(label2)

RadioGroupBox2.setLayout(lv)
RadioGroupBox2.hide()
#конец второго


but = QPushButton('Ответить')
but.clicked.connect(start_test)
lay = QVBoxLayout()

lay.addWidget(label)
lay.addWidget(RadioGroupBox)
lay.addWidget(RadioGroupBox2)
lay.addWidget(but)

RadioButton1 = QButtonGroup()
RadioButton1.addButton(rbtn1)
RadioButton1.addButton(rbtn2)
RadioButton1.addButton(rbtn3)
RadioButton1.addButton(rbtn4)

win.setLayout(lay)

win.show()
app.exec_()
