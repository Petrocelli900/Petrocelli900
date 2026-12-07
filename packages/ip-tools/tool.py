import ipaddress
def run(a):
 n=ipaddress.ip_network(a[0],strict=False); return dict(network=str(n),addresses=n.num_addresses,netmask=str(n.netmask),last=str(n.broadcast_address))

if __name__ == "__main__":
 import argparse,json
 p=argparse.ArgumentParser(description='Calculadora de redes IPv4 e IPv6')
 p.add_argument("args",nargs="*")
 print(json.dumps(run(p.parse_args().args),ensure_ascii=False,indent=2,default=str))
