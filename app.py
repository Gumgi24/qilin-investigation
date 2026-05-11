from flask import Flask, render_template, request, make_response, Response

app = Flask(__name__)

NOVA_HEADERS = {
    "X-Nova-Index": "voir politique d'indexation",
    "X-Qilin-Drift": "7",
    "X-Nova-Classification": "public-restreint",
}

VALID_RESPONSES = {
    "lak3r4-qilin",
    "lak3r4-qilin.novacorporation.cc",
}


def with_headers(response):
    for key, value in NOVA_HEADERS.items():
        response.headers[key] = value
    return response


@app.after_request
def add_nova_headers(response):
    return with_headers(response)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/audit")
def audit():
    return render_template("audit.html")


@app.route("/annexes/architecture")
def architecture():
    return render_template("architecture.html")


@app.route("/annexes/synchronisation")
def synchronisation():
    return render_template("synchronisation.html")


@app.route("/annexes/relais")
def relais():
    return render_template("relais.html")


@app.route("/robots.txt")
def robots():
    content = (
        "User-agent: *\n"
        "Disallow: /telemetrie/\n"
        "Disallow: /noyau/\n"
        "Disallow: /admin/\n"
        "\n"
        "# NovaCorp Compliance:\n"
        "# Les journaux de dérive QILIN-7 ne doivent pas être indexés.\n"
        "# Dernier flux concerné : /telemetrie/qilin-7.log\n"
    )
    return Response(content, mimetype="text/plain")


@app.route("/telemetrie/qilin-7.log")
def telemetrie():
    content = (
        "[QILIN-7 TELEMETRY STREAM]\n"
        "source=orbital-node\n"
        "classification=restreint\n"
        "encoding=rotation\n"
        "drift=+7\n"
        "integrity=degraded\n"
        "\n"
        "payload:\n"
        "YLSHPZ=SHR3Y4-XPSPU;WVYAHPS=LEALYUL;KVTHPUL=UVCHJVYWVYHAPVU.JJ\n"
    )
    return Response(content, mimetype="text/plain")


@app.route("/liaison", methods=["GET", "POST"])
def liaison():
    result = None
    success = False

    if request.method == "POST":
        answer = request.form.get("identifiant", "").strip().lower()
        if answer in VALID_RESPONSES:
            success = True
            result = "confirmed"
        else:
            result = "denied"

    return render_template("liaison.html", result=result, success=success)


if __name__ == "__main__":
    app.run(debug=True, port=8010)
