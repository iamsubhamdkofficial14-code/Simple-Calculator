from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculator():

    result = ""

    if request.method == "POST":

        choice = request.form["choice"]
        no_1 = float(request.form["no_1"])
        no_2 = float(request.form["no_2"])

        if choice == "1":
            result = no_1 + no_2

        elif choice == "2":
            result = no_1 - no_2

        elif choice == "3":
            result = no_1 * no_2

        elif choice == "4":
            if no_2 == 0:
                result = "Division not possible"
            else:
                result = no_1 / no_2

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)