import csv
from PyQt6.QtWidgets import *
from gui import *

class Logic(QMainWindow, Ui_Student_Grade_Calculator):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.maximum_students = 3
        self.csv_file_name = 'Students_scores.csv' #set maximum students
        try:
            self.clear_csv_file()
        except Exception as e:
            msg = f'Error formating csv: {e}'
            print(msg)
            self.Ouput_calc.appendPlainText(f'Error in formating CSV: {e}')

        self.num_students = 0
        self.enter_stu = 0
        self.enter_name = []
        self.enter_score = []
        self.bestscore_out = 0

        self.output_logs = []

        #Hides all input boxes until how many students are inputted
        self.Student1_Name.hide()
        self.Name_1.hide()
        self.Student1_Score.hide()
        self.Submit_1.hide()
        self.Student2_Name.hide()
        self.Name_2.hide()
        self.Student2_Score.hide()
        self.Submit_2.hide()
        self.Student3_Name.hide()
        self.Name_3.hide()
        self.Student3_Score.hide()
        self.Submit_3.hide()


        self.Submit_button.clicked.connect(lambda: self.on_confirm_count()) #Helps with submission of how many rows need to show up after input
        self.Submit_1.clicked.connect(lambda: self.submit_student_1())
        self.Submit_2.clicked.connect(lambda: self.submit_student_2())
        self.Submit_3.clicked.connect(lambda: self.submit_student_3())
        self.Clear_button.clicked.connect(lambda: self.clear_button1()) #Clears entry from submission



    def clear_csv_file(self):
            with open(self.csv_file_name, 'w', newline='') as file_open:
                writercsv = csv.writer(file_open)
                writercsv.writerow(['Name','Score','Grade'])

#Show or Hides the name/score input boxes and submit button
    def on_confirm_count(self):
        try:
            count_students = int(self.Input_students.text())
        except ValueError:
            error_msg = 'Invalid input: Please enter valid number of students(max 3).'
            print(error_msg)
            self.Ouput_calc.appendPlainText(error_msg)
            return

#setting max and min of people to be inputted
        if not (1 <= count_students <= self.maximum_students):
            errormsg = f'Please enter a number between 1 and {self.maximum_students}.'
            print(errormsg)
            self.Ouput_calc.appendPlainText(errormsg)
            return

        self.num_students = count_students
        self.enter_stu = 0
        self.enter_name.clear()
        self.enter_score.clear()
        self.bestscore_out = 0
        self.output_logs.clear()
        self.Ouput_calc.clear()

        try:
            self.clear_csv_file()
        except Exception as e:
            error_message = f"Error resetting: {e}"
            print(error_message)
            self.Ouput_calc.appendPlainText(error_message)

      #Shows input boxes - depends on how many people are inputted

        if self.num_students >= 1:
            self.Student1_Name.show()
            self.Name_1.show()
            self.Student1_Score.show()
            self.Score_1.show()
            self.Submit_1.show()
        else:
            self.Student1_Name.hide()
            self.Name_1.hide()
            self.Student1_Score.hide()
            self.Score_1.hide()
            self.Submit_1.hide()

        if self.num_students >= 2:
            self.Student2_Name.show()
            self.Name_2.show()
            self.Student2_Score.show()
            self.Score_2.show()
            self.Submit_2.show()
        else:
            self.Student2_Name.hide()
            self.Name_2.hide()
            self.Student2_Score.hide()
            self.Score_2.hide()
            self.Submit_2.hide()

        if self.num_students >= 3:
            self.Student3_Name.show()
            self.Name_3.show()
            self.Student3_Score.show()
            self.Score_3.show()
            self.Submit_3.show()
        else:
            self.Student3_Name.hide()
            self.Name_3.hide()
            self.Student3_Score.hide()
            self.Score_3.hide()
            self.Submit_3.hide()

    def student_grade(self, score, best):
        if score >= best - 10:
            return 'A'
        if score >= best - 20:
            return 'B'
        if score >= best - 30:
            return 'C'
        if score >= best - 40:
            return 'D'
        else:
            return 'F'
#Assigns letter grade based on score

    def submit_student_1(self):
        self.submit_entry(1)

    def submit_student_2(self):
        self.submit_entry(2)

    def submit_student_3(self):
        self.submit_entry(3)

#Shows or hides inputs - depends on how many are inputted
    def submit_entry(self, student_number):
        try:
            if student_number == 1:
                name = self.Name_1.text().strip()
                score_text = self.Score_1.text()
                button = self.Submit_1
            elif student_number == 2:
                name = self.Name_2.text().strip()
                score_text = self.Score_2.text()
                button = self.Submit_2
            else:
                name = self.Name_3.text().strip()
                score_text = self.Score_3.text()
                button = self.Submit_3

            if name == '' or score_text == '':
                error_1='Both name and score fields are required'
                print(error_1)
                self.Ouput_calc.appendPlainText(error_1)
                return

            if not name.isalpha():
                error_1 = "Name must contain letters only"
                print(error_1)
                self.Ouput_calc.appendPlainText(error_1)
                return

            if not score_text.isdigit():
                error_1 = "Score must contain numbers only"
                print(error_1)
                self.Ouput_calc.appendPlainText(error_1)
                return

            score = int(score_text)
        except Exception:
            return

        try:
            self.enter_name.append(name)
            self.enter_score.append(score)
            self.enter_stu += 1
            self.bestscore_out = max(self.enter_score)


            self.output_logs.append(f'{name} score is {score} and grade is {self.student_grade(score, self.bestscore_out)}')
            self.Ouput_calc.setPlainText('\n'.join(self.output_logs))

            file_open = open(self.csv_file_name, 'a', newline='')
            csv.writer(file_open).writerow([name, score, self.student_grade(score, self.bestscore_out)])
            file_open.close()

            button.setEnabled(False)
            #Disable Submit button after each entry

            if self.enter_stu == self.num_students:
                average_grade = sum(self.enter_score)/ self.num_students
                average_overall = self.student_grade(average_grade, self.bestscore_out)
                self.output_logs.append(f'The average score is {average_grade:.2f}, a grade of {average_overall}')
                self.Ouput_calc.setPlainText('\n'.join(self.output_logs))
                file_open = open(self.csv_file_name, 'a', newline='')
                csv.writer(file_open).writerow(['Average', f'{average_grade:.2f}', average_overall])
                file_open.close()
        except Exception as e:
            error_mess = f'Error Recording Entry: {e}'
            print(error_mess)
            self.Ouput_calc.appendPlainText(error_mess)

    def clear_button1(self):
        try:
            self.Input_students.clear()
            self.Ouput_calc.setPlainText('')
            self.Name_1.clear()
            self.Score_1.clear()
            self.Name_2.clear()
            self.Score_2.clear()
            self.Name_3.clear()
            self.Score_3.clear()
           #Clears display for inputs and outputs

            #Hides every row again
            self.Student1_Name.hide()
            self.Name_1.hide()
            self.Student1_Score.hide()
            self.Score_1.hide()
            self.Submit_1.hide()

            self.Student2_Name.hide()
            self.Name_2.hide()
            self.Student2_Score.hide()
            self.Score_2.hide()
            self.Submit_2.hide()

            self.Student3_Name.hide()
            self.Name_3.hide()
            self.Student3_Score.hide()
            self.Score_3.hide()
            self.Submit_3.hide()

            self.num_students = 0
            self.enter_stu = 0
            self.enter_name.clear()
            self.enter_score.clear()
            self.bestscore_out = 0
            self.clear_csv_file()

        #Enables buttons again

            self.Submit_1.setEnabled(True)
            self.Submit_2.setEnabled(True)
            self.Submit_3.setEnabled(True)
        except Exception as e:
            ermsg = f'Failed to reset: {e}'
            print(ermsg)
            self.Ouput_calc.appendPlainText(ermsg)