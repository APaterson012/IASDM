import socket
import argparse
import ipaddress
from recon.utils import load_yaml, write_json, now

def scan_host(ip, ports, timeout):
    results = []
    for port in ports:
        s = socket.socket()
        s.settimeout(timeout)
        try:
            s.connect((ip, port))
            results.append({
                "port": port
            })
        except:
            pass
        finally:
            s.close()
    return results

def run_scan(config_path):
    config = load_yaml(config_path)

    snapshot = {
        "time": now(),
        "hosts": []
    }

    for net in config["scan"]["targets"]:
        for ip in ipaddress.ip_network(net):
            ports = scan_host(str(ip), config["scan"]["ports"], config["scan"]["timeout_seconds"])
            if ports:
                snapshot["hosts"].append({
                    "ip": str(ip),
                    "ports": ports
                })

    path = f"{config['storage']['snapshots_dir']}/snapshot.json"
    write_json(path, snapshot)
    print("Saved:", path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    args = parser.parse_args()

    run_scan(args.config)