from flask import Flask, render_template, request
from lims_api_client_qbench.integrator import sync_single_sample

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        sample_id = int(request.form.get("sample_id"))
        result = sync_single_sample(sample_id)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
