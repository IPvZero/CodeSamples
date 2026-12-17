import os
from hmac import compare_digest
from flask import abort, request
from flask import Flask, render_template
from nornir import InitNornir
from nornir_scrapli.tasks import send_command
from nornir.core.filter import F

app = Flask(__name__)
nr = InitNornir(config_file="config.yaml")


@app.before_request
def protect_lab_data():
    if request.path in {"/", "/greeting"}:
        return
    token = os.environ.get("LAB_VIEW_TOKEN")
    supplied = request.headers.get("Authorization", "")
    if not token or not compare_digest(supplied.encode(), f"Bearer {token}".encode()):
        abort(403)


@app.after_request
def prevent_cache(response):
    response.headers["Cache-Control"] = "no-store"
    return response


@app.route("/")
def homepage_test():
    return render_template("base.html")


@app.route("/greeting")
def say_hello():
    return "Hello There!"


@app.route("/hosts/inventory")
def get_all_inventory():
    return render_template("inventory.html", my_list=nr.inventory.hosts.values())


@app.route("/all/running")
def get_all_running():
    results = nr.run(task=send_command, command="show run")
    my_list = [v.scrapli_response.result for v in results.values()]
    return render_template("running.html", my_list=my_list)


@app.route("/all/version")
def get_all_version():
    results = nr.run(task=send_command, command="show version")
    my_list = [v.scrapli_response.genie_parse_output() for v in results.values()]
    return render_template("version.html", my_list=my_list)


@app.route("/hosts/<hostname>/version")
def get_host_version(hostname):
    filtered = nr.filter(F(hostname=hostname))
    results = filtered.run(task=send_command, command="show version")
    my_list = [v.scrapli_response.genie_parse_output() for v in results.values()]
    return render_template("version.html", my_list=my_list)


if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=False)
