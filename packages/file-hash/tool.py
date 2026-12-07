import hashlib
def run(a):
 with open(a[0],"rb") as f: h=hashlib.file_digest(f,"sha256").hexdigest()
 return {"sha256":h,"matches":h.lower()==a[1].lower() if len(a)>1 else None}

if __name__ == "__main__":
 import argparse,json
 p=argparse.ArgumentParser(description='Verificação SHA-256 de arquivos')
 p.add_argument("args",nargs="*")
 print(json.dumps(run(p.parse_args().args),ensure_ascii=False,indent=2,default=str))
