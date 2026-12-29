import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

d = {'名稱':"Amin",
     '年齡':18,
     '興趣':['電腦', '運動']}

print(json.dumps(d, ensure_ascii = False))