from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/assessment')
def assessment():
    return render_template('assessment.html')

@app.route('/result', methods=['POST'])
def result():
    total = 0
    answered = 0
    for i in range(1, 13):
        val = request.form.get(f'q{i}')
        if val:
            total += int(val)
            answered += 1

    if answered == 0:
        return render_template('assessment.html', error="Please answer all questions.")

    avg = total / answered

    if avg <= 1:
        category = "Low Stress"
        message = "You're doing well! Keep maintaining your routine."
    elif avg <= 2:
        category = "Moderate Stress"
        message = "You're managing okay, but consider small breaks and check-ins with yourself."
    else:
        category = "High Stress"
        message = "It might help to talk to someone you trust or a counselor. You're not alone."

    return render_template('result.html', category=category, message=message, score=round(avg, 1))

if __name__ == '__main__':
    app.run(debug=True)
    if __name__ == '__main__':
    app.run(debug=True)