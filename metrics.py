import psutil
import subprocess
import re
import json 
from datetime import datetime
def get_latency():

    try:

        result = subprocess.run(

            ["ping","-c","1","8.8.8.8"],

            capture_output=True,

            text=True

        )

        output = result.stdout

        match = re.search(r"time=(\d+\.\d+)", output)

        if match:

            return float(match.group(1))

    except:

        pass

    return None

def network():

    net = psutil.net_io_counters()

    return {

        "sent": net.bytes_sent,

        "recv": net.bytes_recv

    }

def get_metrics():

    return {

        "cpu": psutil.cpu_percent(interval=1),

        "ram": psutil.virtual_memory().percent,

        "latency": get_latency(),

        "network": network()

    }

def anomaly(data):

    alerts = []

    if data["cpu"] > 80:

        alerts.append("High CPU usage")

    if data["ram"] > 85:

        alerts.append("High RAM usage")

    if data["latency"] and data["latency"] > 120:

        alerts.append("High Network Latency")

    return alerts

# coleta dados
metrics = get_metrics()

print(metrics)

# CPU por core
per_core_usage = psutil.cpu_percent(interval=1, percpu=True)

print("CPU Usage Per Core:")

for i, usage in enumerate(per_core_usage):

    print(f" Core {i}: {usage}%")


# chama anomaly
alerts = anomaly(metrics)


# mostra alerta
if alerts:

    print("\n ALERTS:")

    for alert in alerts:

        print(alert)

else:

    print("\nSystem OK")

def edge_decision(alerts,data):

    if alerts:

        return "SEND_TO_CLOUD"

    if data["latency"] and data["latency"] > 120:

        return "WAIT_NETWORK"

    return "LOCAL_ONLY"
decision = edge_decision(alerts,metrics)
print("\nEDGE DECISION:",decision)

log = {

    "time":str(datetime.now()),

    "metrics":metrics,

    "alerts":alerts,

    "decision":decision

}

with open("edge_log.json","a") as f:

    f.write(json.dumps(log)+"\n")