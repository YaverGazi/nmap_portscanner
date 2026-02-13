import nmap


def main():
    scanner = nmap.PortScanner()
    target = input("hedef ip..")
    print(f"\n{target} taraniyor...\n")

    scanner.scan(hosts=target, ports="1-1024", arguments="-sT")

    for host in scanner.all_hosts():
        print(f"Host :{host} Durum: {scanner[host].state()}")
        # print(f"Durum: {scanner[host].state()}")

        for proto in scanner[host].all_protocols():
            print(f"\n protokol: {proto}")
            ports = scanner[host][proto].keys()

            for port in ports:
                state = scanner[host][proto][port]["state"]
                if state == "open":
                    print(f"Port {port} open")


if __name__ == "__main__":
    main()
