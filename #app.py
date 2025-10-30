# app.py
from flask import Flask, request, jsonify

app = Flask(__name__)
student_scores = []  # In-memory storage

# Add student marks
@app.route('/add-marks', methods=['POST'])
def add_marks():
    data = request.get_json()
    name = data['name']
    scores = data['scores']  # e.g., {'math': 90, 'science': 85, 'english': 78}
    student_scores.append({'name': name, 'scores': scores})
    return jsonify({'message': 'Marks added successfully'})

# Class average
@app.route('/class-average', methods=['GET'])
def class_average():
    subjects = ['math', 'science', 'english']
    averages = {}
    for subject in subjects:
        total = sum(s['scores'][subject] for s in student_scores)
        averages[subject] = round(total / len(student_scores), 2)
    return jsonify(averages)

# Topper
@app.route('/topper', methods=['GET'])
def topper():
    max_total = -1
    top_student = None
    for s in student_scores:
        total = sum(s['scores'].values())
        if total > max_total:
            max_total = total
            top_student = s['name']
    return jsonify({'name': top_student, 'total': max_total})

# All results
@app.route('/results', methods=['GET'])
def results():
    return jsonify(student_scores)

if __name__ == '__main__':
    app.run(debug=True)