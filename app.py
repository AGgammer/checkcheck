from flask import Flask, request

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="el">
<head>
    <meta charset="UTF-8">
    <title>Cloud Calculator</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 400px; margin: 50px auto; text-align: center; }
        input, select, button { padding: 10px; margin: 5px; font-size: 16px; width: 80%; }
        button { background-color: #28a745; color: white; border: none; cursor: pointer; }
        button:hover { background-color: #218838; }
        .result { margin-top: 20px; font-size: 20px; font-weight: bold; color: #333; }
    </style>
</head>
<body>
    <h2>☁️ Cloud Calculator</h2>
    <form method="POST">
        <input type="number" step="any" name="num1" placeholder="Πρώτος αριθμός" required><br>
        <select name="operation">
            <option value="add">Πρόσθεση (+)</option>
            <option value="sub">Αφαίρεση (-)</option>
            <option value="mul">Πολλαπλασιασμός (*)</option>
            <option value="div">Διαίρεση (/)</option>
            <option value="sqr">Τετράγωνο (^2)</option>
        </select><br>
        <input type="number" step="any" name="num2" placeholder="Δεύτερος αριθμός" required><br>
        <button type="submit">Υπολογισμός</button>
    </form>
    <div class="result">{{ result }}</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = ""
    if request.method == "POST":
        try:
            num1 = float(request.form.get("num1"))
            num2 = float(request.form.get("num2"))
            op = request.form.get("operation")

            if op == "add":
                res = num1 + num2
            elif op == "sub":
                res = num1 - num2
            elif op == "mul":
                res = num1 * num2
            elif op == "sqr":
                res = num1 * num1
            elif op == "div":
                if num2 == 0:
                    return HTML_TEMPLATE.replace("{{ result }}", "Σφάλμα: Διαίρεση με το 0!")
                res = num1 / num2

            result = f"Αποτέλεσμα: {res}"
        except ValueError:
            result = "Παρακαλώ βάλτε έγκυρους αριθμούς."

    return HTML_TEMPLATE.replace("{{ result }}", result)

if __name__ == "__main__":
    app.run(debug=True)
