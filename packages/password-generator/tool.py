import secrets,string
def run(a):
 n=int(a[0]) if a else 24
 if not 12<=n<=256: raise ValueError("Length must be 12-256")
 return "".join(secrets.choice(string.ascii_letters+string.digits+"!@#$%&*") for _ in range(n))

if __name__ == "__main__":
 import argparse,json
 p=argparse.ArgumentParser(description='Gerador de senhas com aleatoriedade criptográfica')
 p.add_argument("args",nargs="*")
 print(json.dumps(run(p.parse_args().args),ensure_ascii=False,indent=2,default=str))
