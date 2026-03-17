import argparse
from recon.utils import load_yaml, read_json, write_json, now
from analyse.utils import index_hosts, index_ports
from analyse.scoring import get_severity


def compare(old, new, config):
    findings = []

    old_hosts = index_hosts(old)
    new_hosts = index_hosts(new)

    for ip in new_hosts:
        if ip not in old_hosts:
            findings.append({
                "type": "new_host",
                "ip": ip,
                "severity": get_severity(config, "new_host")
            })

    for ip in old_hosts:
        if ip not in new_hosts:
            findings.append({
                "type": "removed_host",
                "ip": ip,
                "severity": get_severity(config, "removed_host")
            })

    for ip in new_hosts:
        if ip in old_hosts:
            old_ports = index_ports(old_hosts[ip])
            new_ports = index_ports(new_hosts[ip])

            for port in new_ports:
                if port not in old_ports:
                    findings.append({
                        "type": "new_port",
                        "ip": ip,
                        "port": port,
                        "severity": get_severity(config, "new_port")
                    })

            for port in old_ports:
                if port not in new_ports:
                    findings.append({
                        "type": "removed_port",
                        "ip": ip,
                        "port": port,
                        "severity": get_severity(config, "removed_port")
                    })

    return findings


def run_diff(config_path):
    config = load_yaml(config_path)

    old = read_json(f"{config['storage']['snapshots_dir']}/snapshot_old.json")
    new = read_json(f"{config['storage']['snapshots_dir']}/snapshot.json")

    findings = compare(old, new, config)

    report = {
        "time": now(),
        "findings": findings
    }

    write_json(f"{config['storage']['reports_dir']}/report.json", report)
    print("Report generated")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    args = parser.parse_args()

    run_diff(args.config)