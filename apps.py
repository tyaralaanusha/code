from test_flask import Flask, render_template, request, jsonify
import sys
import io
import contextlib

app = Flask(__name__)

EXERCISES = [
    {"id": 1, "title": "Print Hello", "desc": "Write code to print 'Hello World'"},
    {"id": 2, "title": "Add Numbers", "desc": "Take two numbers and print their sum"},
    {"id": 3, "title": "Factorial", "desc": "Find factorial of a number using loops"},
]


@app.route("/")
def home():
    return render_template("home.html", exercises=EXERCISES)


@app.route("/run", methods=["POST"])
def run_code():
    code = request.json.get("code", "")
    captured_output = io.StringIO()
    error_message = None
    hint = None

    safe_globals = {"__builtins__": {
        "print": print, "range": range, "len": len}}

    try:
        with contextlib.redirect_stdout(captured_output):
            exec(code, safe_globals)
    except Exception as e:
        error_message = str(e)
        hint = generate_hint(error_message)

    return jsonify({
        "output": captured_output.getvalue(),
        "error": error_message,
        "hint": hint
    })


def generate_hint(error):
    if "SyntaxError" in error:
        return "Check your brackets, quotes, and indentation."
    if "NameError" in error:
        return "Did you forget to define a variable before using it?"
    if "TypeError" in error:
        return "Check the data types you're using (e.g., int + string won't work)."
    return "Try reading the error message carefully and fix step by step."


if __name__ == "__main__":
    app.run(debug=True)

