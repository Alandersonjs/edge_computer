from flask import Flask, jsonify

import psutil
import subprocess
import re
from datetime import datetime


app = Flask(__name__)


def latency():
    try:
        result = subprocess.run(
            ["ping","-c","1","8.8.8.8"],
            capture_output=True,
            text=True
        )

        match = re.search(
            r"time=(\d+\.\d+)",
            result.stdout
        )

        if match:
            return float(match.group(1))

    except:
        pass

    return None


def metrics():

    return {

        "cpu":psutil.cpu_percent(interval=1),

        "ram":psutil.virtual_memory().percent,

        "latency":latency()

    }


def anomaly(data):

    alerts=[]

    if data["cpu"]>80:

        alerts.append("CPU HIGH")

    if data["ram"]>85:

        alerts.append("RAM HIGH")

    if data["latency"] and data["latency"]>120:

        alerts.append("NETWORK LATENCY HIGH")

    return alerts


def decision(alerts,data):

    if alerts:

        return "SEND_TO_CLOUD"

    return "LOCAL_ONLY"



@app.route("/status")

def status():

    data = metrics()

    alerts = anomaly(data)

    edge = decision(alerts,data)

    return jsonify({

        "time":str(datetime.now()),

        "metrics":data,

        "alerts":alerts,

        "edge_decision":edge

    })


@app.route("/health")

def health():

    return jsonify({"status":"running"})


if __name__=="__main__":

    app.run(

        host="0.0.0.0",

        port=5000

    )