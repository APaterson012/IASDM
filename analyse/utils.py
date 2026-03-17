def index_hosts(snapshot):
    return {host["ip"]: host for host in snapshot.get("hosts", [])}


def index_ports(host):
    return {port["port"]: port for port in host.get("ports", [])}