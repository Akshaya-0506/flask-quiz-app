from flask import Flask, render_template, request

app = Flask(__name__)

python_questions = [
    {"question": "Which keyword is used to define a function?", "options": ["func","def","define","function"], "answer": "def"},
    {"question": "Which data type is immutable?", "options": ["List","Set","Tuple","Dict"], "answer": "Tuple"},
    {"question": "What is the output of 2**3?", "options": ["6","8","9","Error"], "answer": "8"},
    {"question": "Which keyword is used for loop?", "options": ["for","while","loop","repeat"], "answer": "for"},
    {"question": "Which symbol is used for comments?", "options": ["//","#","/*","--"], "answer": "#"},
    {"question": "Which function gives length?", "options": ["count()","length()","len()","size()"], "answer": "len()"},
    {"question": "Which is a Python framework?", "options": ["Flask","Spring","React","Angular"], "answer": "Flask"},
    {"question": "Which file extension for Python?", "options": [".java",".py",".html",".exe"], "answer": ".py"},
    {"question": "Which keyword is used to handle exception?", "options": ["try","catch","error","handle"], "answer": "try"},
    {"question": "Which is mutable?", "options": ["Tuple","String","List","Int"], "answer": "List"},
]

java_questions = [
    {"question": "Which keyword is used to inherit a class?", "options": ["extends","implements","this","super"], "answer": "extends"},
    {"question": "Which method is entry point?", "options": ["start()","main()","run()","init()"], "answer": "main()"},
    {"question": "Which is not OOP concept?", "options": ["Encapsulation","Inheritance","Compilation","Polymorphism"], "answer": "Compilation"},
    {"question": "Which symbol is used to end statement?", "options": [";",":",".",","], "answer": ";"},
    {"question": "Which data type stores true/false?", "options": ["int","boolean","char","float"], "answer": "boolean"},
    {"question": "Which keyword creates object?", "options": ["new","create","object","class"], "answer": "new"},
    {"question": "Which package contains Scanner?", "options": ["java.io","java.util","java.lang","java.sql"], "answer": "java.util"},
    {"question": "Which loop is entry controlled?", "options": ["for","do-while","while","both"], "answer": "for"},
    {"question": "Which keyword handles exception?", "options": ["catch","throw","try","all"], "answer": "try"},
    {"question": "Which access specifier is most restricted?", "options": ["public","private","protected","default"], "answer": "private"},
]

@app.route("/")
def select():
    return render_template("select.html")

@app.route("/quiz", methods=["POST"])
def quiz():
    topic = request.form["topic"]
    questions = python_questions if topic == "python" else java_questions
    return render_template("quiz.html", questions=questions, topic=topic)

@app.route("/result", methods=["POST"])
def result():
    topic = request.form["topic"]
    questions = python_questions if topic == "python" else java_questions
    score = 0

    for i, q in enumerate(questions):
        if request.form.get(f"q{i}") == q["answer"]:
            score += 1

    return render_template("result.html", score=score, total=len(questions), topic=topic)

if __name__ == "__main__":
    app.run(debug=True)
