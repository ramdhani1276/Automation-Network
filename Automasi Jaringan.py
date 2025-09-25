import paramiko
import datetime

print("Automasi Jaringan Mikrotik Client Dengan SSH\n")

def login():
    try:
        hostname = input("Masukan IP address router: ")
        port = int(input("Masukan port SSH router: "))
        username = input("Masukan login router: ")
        password = input("Masukan password router: ")
                    
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(hostname, port, username, password)
        print("Login berhasil.")

        ### Setting DNS & Firewall NAT Internet
        dns_nat = ["interface ethernet set ether1 name=ether1-internet", "ip dns set allow-remote-requests=yes",
                   "ip firewall nat add chain=srcnat out-interface=ether1-internet action=masquerade"]
        for nat in dns_nat:
            stdin, stdout, stderr = client.exec_command(nat)
            print(stdout.read().decode())

        stdin, stdout, stderr = client.exec_command("interface print")
        print("Interface List\n")
        print(stdout.read().decode())

        stdin, stdout, stderr = client.exec_command("ip dns print")
        print("IP DNS\n")
        print(stdout.read().decode())

        stdin, stdout, stderr = client.exec_command("ip firewall nat print")
        print("IP Firewall NAT\n")
        print(stdout.read().decode())
        
        nama_id = input("Masukan identitas Mikrotik client: ")
        system_id = ["system identity set name={}".format(nama_id), "system identity print"]
        for system in system_id:
            stdin, stdout, stderr = client.exec_command(system)
            print(stdout.read().decode())
                
        ### Setting IP Address
        ip_address = input("Masukan IP Address LAN dengan prefix: ")
        interface = input("Pilih interface yang akan digunakan: ")
        keterangan = input("Masukan comment pada Interface: ")
        
        setting_ip = ["ip address add address={} interface={} comment={}".format(ip_address, interface, keterangan),
                      "interface ethernet comment {} {}".format(interface, keterangan)]
        for ip in setting_ip:
            stdin, stdout, stderr = client.exec_command(ip)
            print(stdout.read().decode())

        stdin, stdout, stderr = client.exec_command("ip address print")
        print("IP Address List\n")
        print(stdout.read().decode())

        ### Firewall NAT IP Address lAN
        stdin, stdout, stderr = client.exec_command("ip firewall nat add chain=srcnat src-address={} action=masquerade".format(ip_address))
        print(stdout.read().decode())

        ### Setting DHCP Server
        nama_pool = input("Masukan nama DHCP pool: ")
        dhcp_server = input("Masukan nama DHCP Server: ")
        dhcp_network = input("Masukan DHCP network dengan prefix: ")
        dhcp_gateway = input("Masukan DHCP gateway: ")
        ip_pool = input("Masukan range IP DHCP pool: ")

        dhcp_setup = ["ip pool add name={} ranges={} next-pool=none".format(nama_pool, ip_pool), "ip dhcp-server add name={} interface={}\
                      lease-time=1d address-pool={} authoritative=yes bootp-support=static use-radius=no use-framed-as-classless=yes\
                      conflict-detection=yes".format(dhcp_server, interface, nama_pool), "ip dhcp-server enable {}".format(dhcp_server),
                      "ip dhcp-server network add address={} gateway={}".format(dhcp_network, dhcp_gateway)]
        for setup in dhcp_setup:
            stdin, stdout, stderr = client.exec_command(setup)
            print(stdout.read().decode())

        stdin, stdout, stderr = client.exec_command("ip dhcp-server print")
        print("IP DHCP Server List\n")
        print(stdout.read().decode())
              
        stdin, stdout, stderr = client.exec_command("ip dhcp-server network print")
        print("IP DHCP Network List\n")
        print(stdout.read().decode())
              
        stdin, stdout, stderr = client.exec_command("ip pool print")
        print("IP Pool List\n")
        print(stdout.read().decode())

        ### Setting Limit Bandwidth
        limit = input("Masukan nama queue interface LAN: ")
        max_limit = input("Masukan limit bandwidth interface LAN: ")
        simple_queues = ["queue simple add name={} target={} max-limit={}/{}".format(limit, dhcp_network, max_limit, max_limit)]
        for queue in simple_queues:
            stdin, stdout, stderr = client.exec_command(queue)
            print(stdout.read().decode())

        stdin, stdout, stderr = client.exec_command("queue simple print")
        print("Queue List\n")
        print(stdout.read().decode())
        
        def reconfig():
            stdin, stdout, stderr = client.exec_command("interface print")
            print("Interface List\n")
            print(stdout.read().decode())

            ### Setting IP Address
            ip_address = input("Masukan IP Address LAN dengan prefix: ")
            interface = input("Pilih interface yang akan digunakan: ")
            keterangan = input("Masukan comment pada Interface: ")
        
            setting_ip = ["ip address add address={} interface={} comment={}".format(ip_address, interface, keterangan),
                          "interface ethernet comment {} {}".format(interface, keterangan)]
            for ip in setting_ip:
                stdin, stdout, stderr = client.exec_command(ip)
                print(stdout.read().decode())

            stdin, stdout, stderr = client.exec_command("ip address print")
            print("IP Address List\n")
            print(stdout.read().decode())

            ### Firewall NAT IP Address lAN
            stdin, stdout, stderr = client.exec_command("ip firewall nat add chain=srcnat src-address={} action=masquerade".format(ip_address))
            print(stdout.read().decode())

            ### Setting DHCP Server
            nama_pool = input("Masukan nama DHCP pool: ")
            dhcp_server = input("Masukan nama DHCP Server: ")
            dhcp_network = input("Masukan DHCP network dengan prefix: ")
            dhcp_gateway = input("Masukan DHCP gateway: ")
            ip_pool = input("Masukan range IP DHCP pool: ")

            dhcp_setup = ["ip pool add name={} ranges={} next-pool=none".format(nama_pool, ip_pool), "ip dhcp-server add name={} interface={}\
                          lease-time=1d address-pool={} authoritative=yes bootp-support=static use-radius=no use-framed-as-classless=yes\
                          conflict-detection=yes".format(dhcp_server, interface, nama_pool), "ip dhcp-server enable {}".format(dhcp_server),
                          "ip dhcp-server network add address={} gateway={}".format(dhcp_network, dhcp_gateway)]
            for setup in dhcp_setup:
                stdin, stdout, stderr = client.exec_command(setup)
                print(stdout.read().decode())

            stdin, stdout, stderr = client.exec_command("ip dhcp-server print")
            print("IP DHCP Server List\n")
            print(stdout.read().decode())
              
            stdin, stdout, stderr = client.exec_command("ip dhcp-server network print")
            print("IP DHCP Network List\n")
            print(stdout.read().decode())
              
            stdin, stdout, stderr = client.exec_command("ip pool print")
            print("IP Pool List\n")
            print(stdout.read().decode())

            limit_lan = input("Masukan nama queue interface LAN: ")
            max_lan = input("Masukan limit bandwidth interface LAN: ")
            simple_queues = ["queue simple add name={} target={} max-limit={}/{}".format(limit_lan, dhcp_network, max_lan, max_lan)]
            for queue in simple_queues:
                stdin, stdout, stderr = client.exec_command(queue)
                print(stdout.read().decode())

            stdin, stdout, stderr = client.exec_command("queue simple print")
            print("Queue List\n")
            print(stdout.read().decode())

        def backup_file():
            tanggal = datetime.datetime.now()
            tanggal = tanggal.strftime("%d-%m-%Y")
            backup = ["system backup save name=Automasi-{}".format(tanggal), "export file=Automasi-{} verbose".format(tanggal)]
            for file in backup:
                stdin, stdout, stderr = client.exec_command(file)
                print(stdout.read().decode())

        penghitung = 0
        relogin = input("Apakah anda mau melakukan automasi pada port mikrotik yang lain(y/n)? ")
        while relogin == "y" or relogin == "Y":
            reconfig()
            penghitung += 1
            relogin = input("Apakah anda mau melakukan automasi pada port mikrotik yang lain(y/n)? ")
        else:
            backup_file()
            print("Automasi sudah selesai, terima kasih.")

        client.close()
    
    except:
        print("Terjadi kesalahan, silahkan periksa kembali input dan jaringan")

login_router = input("Apakah anda mau melakukan automasi jaringan mikrotik(y/n)? ")
if login_router == "y" or login_router == "Y":
    login()
else:
    print("Sampai jumpa, terima kasih.")