import subprocess,time,os,sys,json
from datetime import datetime
CONFIG_FILE="/sdcard/Download/.painrejoin_config.json"
R='\033[0;31m';G='\033[0;32m';Y='\033[1;33m';C='\033[0;36m';W='\033[1;37m';M='\033[0;35m';B='\033[0;34m';DIM='\033[2m';BLD='\033[1m';NC='\033[0m'
GAMES={"1":("Anime Last Stand","13723575198"),"2":("Anime Vanguard","18534064446"),"3":("Bee Swarm Simulator","1537690962"),"4":("Blox Fruit","2753915549"),"5":("Bubble Gum Sim INFINITY","12651633742"),"6":("Fisch","16732694052"),"7":("Grow a Garden","126884695634316"),"8":("Jail Break","606849621"),"9":("King Legacy","5779314949"),"10":("Meme Sea","15532962292"),"11":("Pet Go","103865863320"),"12":("Pet Simulator 99","8737899170"),"13":("Da Hood","2788229376"),"14":("Murder Mystery 2","142823291"),"15":("Brookhaven","4924922222"),"16":("Other/Private Server","CUSTOM")}
DEFAULT={"place_id":"","game_name":"","check_interval":30,"rejoin_delay":12,"webhook_url":"","auto_clear_cache":False,"clear_interval":300,"private_link":"","auto_scripts":[]}
def clear():os.system("clear")
def now():return datetime.now().strftime("%H:%M:%S")
def log(m,c=W):print(f"{c}[{now()}] {m}{NC}")
def run(cmd):
 try:r=subprocess.run(cmd,shell=True,capture_output=True,text=True,timeout=10);return r.stdout+r.stderr
 except:return ""
def load_cfg():
 if os.path.exists(CONFIG_FILE):
  try:
   with open(CONFIG_FILE) as f:return{**DEFAULT,**json.load(f)}
  except:pass
 return DEFAULT.copy()
def save_cfg(c):
 with open(CONFIG_FILE,"w") as f:json.dump(c,f,indent=2,ensure_ascii=False)
def banner():
 clear()
 print(f"{R}╔══════════════════════════════════════════════╗")
 print(f"║  {W}{BLD} ██████╗  █████╗ ██╗███╗  ██╗{R}             ║")
 print(f"║  {W}{BLD} ██╔══██╗██╔══██╗██║████╗ ██║{R}             ║")
 print(f"║  {W}{BLD} ██████╔╝███████║██║██╔██╗██║{R}             ║")
 print(f"║  {W}{BLD} ██╔═══╝ ██╔══██║██║██║╚████║{R}             ║")
 print(f"║  {W}{BLD} ██║     ██║  ██║██║██║ ╚███║{R}             ║")
 print(f"║  {W}{BLD} ╚═╝     ╚═╝  ╚═╝╚═╝╚═╝  ╚══╝{R}            ║")
 print(f"╠══════════════════════════════════════════════╣")
 print(f"║  {C}REJOIN ROBLOX TOOL{R}  |  {G}Version 1.0{R}         ║")
 print(f"║  {DIM}Termux + UGPhone / CloudPhone{NC}{R}              ║")
 print(f"╚══════════════════════════════════════════════╝{NC}")
def div(t=""):
 if t:pad=(46-len(t)-2)//2;print(f"{DIM}{'-'*pad} {W}{t} {DIM}{'-'*pad}{NC}")
 else:print(f"{DIM}{'-'*46}{NC}")
def main_menu(cfg):
 banner()
 g=cfg.get("game_name") or f"{R}Chua chon{NC}"
 p=cfg.get("place_id") or f"{R}Chua co{NC}"
 wh=f"{G}Da cai{NC}" if cfg.get("webhook_url") else f"{R}Chua cai{NC}"
 cc=f"{G}[BAT]{NC}" if cfg.get("auto_clear_cache") else f"{R}[TAT]{NC}"
 sc=len(cfg.get("auto_scripts",[]))
 print();div("MENU CHINH")
 print(f"  {DIM}Game    : {W}{g}");print(f"  {DIM}Place ID: {W}{p}");print(f"  {DIM}Webhook : {wh}");div()
 print(f"  {G}[1]{W} Start Auto Rejoin")
 print(f"  {Y}[2]{W} Chon Game / Cai dat")
 print(f"  {C}[3]{W} Xem danh sach game")
 print(f"  {M}[4]{W} Auto Execute Script [{sc}]")
 print(f"  {B}[5]{W} Webhook Discord [{wh}]")
 print(f"  {Y}[6]{W} Auto Clear Cache [{cc}]")
 print(f"  {R}[7]{W} Thoat");div()
 return input(f"{Y}Nhap (1-7): {W}").strip()
def auto_setup(cfg):
 banner();div("CHON GAME");print()
 for k,(name,pid) in GAMES.items():
  ps=pid if pid!="CUSTOM" else "Tu nhap"
  print(f"  {C}[{k:>2}]{W} {name:<32} {DIM}{ps}{NC}")
 print();div()
 choice=input(f"{Y}Nhap so game: {W}").strip()
 if choice in GAMES:
  name,pid=GAMES[choice]
  if pid=="CUSTOM":
   link=input(f"{Y}Nhap Place ID hoac link: {W}").strip()
   if not link:log("Huy.",R);time.sleep(1);return cfg
   if "roblox.com/games/" in link:
    try:pid=link.split("/games/")[1].split("/")[0];name=f"Custom({pid})"
    except:pid=link;name="Custom"
   elif link.isdigit():pid=link;name=f"Custom({pid})"
   else:pid=link;name="Private Server"
   cfg["private_link"]=link
  else:cfg["private_link"]=""
  cfg["place_id"]=pid;cfg["game_name"]=name
  ci=input(f"{Y}Check moi ? giay (mac dinh 30): {W}").strip()
  rd=input(f"{Y}Rejoin delay ? giay (mac dinh 12): {W}").strip()
  cfg["check_interval"]=int(ci) if ci.isdigit() else 30
  cfg["rejoin_delay"]=int(rd) if rd.isdigit() else 12
  save_cfg(cfg);print();log(f"Da chon: {name}",G);log(f"Place ID: {pid}",C)
 else:log("Khong hop le!",R)
 time.sleep(2);return cfg
def show_list():
 banner();div("DANH SACH GAME");print()
 for k,(name,pid) in GAMES.items():print(f"  {C}[{k:>2}]{W} {name:<32} {DIM}{pid if pid!='CUSTOM' else 'Tu nhap'}{NC}")
 print();div();input(f"{DIM}Enter de quay lai...{NC}")
def send_wh(url,title,desc,color=3066993):
 if not url:return
 try:
  import urllib.request as ur
  p=json.dumps({"embeds":[{"title":title,"description":desc,"color":color,"footer":{"text":f"PAINREJOIN v1.0 - {now()}"}}]}).encode()
  req=ur.Request(url,data=p,headers={"Content-Type":"application/json"},method="POST")
  ur.urlopen(req,timeout=5)
 except:pass
def setup_webhook(cfg):
 banner();div("WEBHOOK DISCORD")
 print(f"\n  {DIM}Hien tai: {W}{cfg.get('webhook_url') or 'Chua co'}{NC}\n")
 url=input(f"{Y}Dan URL (Enter bo qua): {W}").strip()
 if url:
  send_wh(url,"Connected!","PAINREJOIN v1.0 da ket noi Discord!",3066993)
  cfg["webhook_url"]=url;save_cfg(cfg);log("Da luu webhook!",G)
 else:log("Khong thay doi.",Y)
 time.sleep(2);return cfg
def manage_scripts(cfg):
 scripts=cfg.get("auto_scripts",[])
 while True:
  banner();div("AUTO EXECUTE SCRIPTS");print()
  if not scripts:print(f"  {DIM}Chua co script.{NC}")
  else:
   for i,s in enumerate(scripts,1):
    st=f"{G}[BAT]" if s.get("enabled",True) else f"{R}[TAT]"
    print(f"  {C}[{i}]{W} {s['name']:<25} {st}{NC}")
  print();div()
  print(f"  {G}[A]{W} Them script")
  if scripts:print(f"  {Y}[T]{W} Bat/Tat");print(f"  {R}[X]{W} Xoa")
  print(f"  {DIM}[0] Quay lai{NC}");div()
  ch=input(f"{Y}Lua chon: {W}").strip().upper()
  if ch=="0":break
  elif ch=="A":
   n=input(f"{Y}Ten: {W}").strip();s=input(f"{Y}Script: {W}").strip()
   if n and s:scripts.append({"name":n,"content":s,"enabled":True});cfg["auto_scripts"]=scripts;save_cfg(cfg);log(f"Them: {n}",G);time.sleep(1)
  elif ch=="T" and scripts:
   idx=input(f"{Y}So thu tu: {W}").strip()
   if idx.isdigit() and 1<=int(idx)<=len(scripts):
    s=scripts[int(idx)-1];s["enabled"]=not s.get("enabled",True);cfg["auto_scripts"]=scripts;save_cfg(cfg);log("OK",G);time.sleep(1)
  elif ch=="X" and scripts:
   idx=input(f"{Y}So thu tu: {W}").strip()
   if idx.isdigit() and 1<=int(idx)<=len(scripts):
    rm=scripts.pop(int(idx)-1);cfg["auto_scripts"]=scripts;save_cfg(cfg);log(f"Da xoa: {rm['name']}",R);time.sleep(1)
 return cfg
def toggle_cache(cfg):
 cfg["auto_clear_cache"]=not cfg.get("auto_clear_cache",False)
 if cfg["auto_clear_cache"]:
  s=input(f"{Y}Moi ? giay (mac dinh 300): {W}").strip()
  cfg["clear_interval"]=int(s) if s.isdigit() else 300
  log(f"BAT moi {cfg['clear_interval']}s",G)
 else:log("DA TAT",Y)
 save_cfg(cfg);time.sleep(1.5);return cfg
def do_clear():
 for p in["/data/data/com.roblox.client/cache","/data/data/com.roblox.client/code_cache","/sdcard/Android/data/com.roblox.client/cache"]:run(f"rm -rf {p}/* 2>/dev/null")
def open_roblox(cfg):
 pid=cfg.get("place_id","")
 if not pid:return
 prv=cfg.get("private_link","")
 if prv and ("privateServerLinkCode" in prv or prv.startswith("http")):run(f'am start -a android.intent.action.VIEW -d "{prv}"')
 else:run(f'am start -a android.intent.action.VIEW -d "roblox://placeId={pid}"')
def is_running():return "com.roblox.client" in run("dumpsys activity activities")
def start_rejoin(cfg):
 if not cfg.get("place_id"):banner();print();log("Chua chon game! Vao [2] truoc.",R);time.sleep(2);return
 wh=cfg.get("webhook_url","");ci=cfg.get("check_interval",30);rd=cfg.get("rejoin_delay",12)
 cc=cfg.get("auto_clear_cache",False);cl=cfg.get("clear_interval",300)
 rc=0;retry=0;lc=time.time();st=time.time()
 clear()
 print(f"{G}╔══════════════════════════════════════════════╗")
 print(f"║      AUTO REJOIN DANG CHAY...                ║")
 print(f"╚══════════════════════════════════════════════╝{NC}")
 print(f"  {DIM}Game    : {W}{cfg['game_name']}{NC}")
 print(f"  {DIM}Place ID: {W}{cfg['place_id']}{NC}")
 print(f"  {DIM}Check   : {W}moi {ci}s{NC}")
 print(f"  {Y}Nhan Ctrl+C de dung{NC}");print(f"{DIM}{'-'*46}{NC}")
 send_wh(wh,"PAINREJOIN - BAT DAU",f"Game: {cfg['game_name']}\nID: {cfg['place_id']}",3066993)
 log("Mo Roblox lan dau...",C);open_roblox(cfg);log(f"Cho {rd+8}s de load...",Y);time.sleep(rd+8)
 try:
  while True:
   e=int(time.time()-st);up=f"{e//3600:02d}:{(e%3600)//60:02d}:{e%60:02d}"
   if cc and(time.time()-lc)>=cl:log("Xoa cache...",Y);do_clear();log("Xoa xong!",G);lc=time.time()
   if is_running():
    retry=0;print(f"\r{G}[{now()}] Dang chay | {up} | Rejoin: {rc}x{NC}  ",end="",flush=True)
   else:
    print();retry+=1;log(f"Roblox tat! Thu {retry}/3",R)
    if retry>=3:run("am force-stop com.roblox.client");time.sleep(3);retry=0
    log(f"Cho {rd}s...",Y);time.sleep(rd)
    open_roblox(cfg);rc+=1;log(f"Rejoin lan {rc}!",G)
    send_wh(wh,f"Rejoin lan {rc}",f"Game: {cfg['game_name']}\nUptime: {up}",16776960)
    time.sleep(rd+8)
   time.sleep(ci)
 except KeyboardInterrupt:
  e=int(time.time()-st);up=f"{e//3600:02d}:{(e%3600)//60:02d}:{e%60:02d}"
  print(f"\n");print(f"{DIM}{'-'*46}{NC}")
  print(f"  {Y}Dung | Uptime: {W}{up} {Y}| Rejoin: {W}{rc} lan{NC}")
  print(f"{DIM}{'-'*46}{NC}")
  send_wh(wh,"PAINREJOIN - DUNG",f"Uptime: {up} | Rejoin: {rc} lan",15158332)
  input(f"\n{DIM}Enter de quay lai...{NC}")
def main():
 cfg=load_cfg()
 while True:
  ch=main_menu(cfg)
  if ch=="1":start_rejoin(cfg)
  elif ch=="2":cfg=auto_setup(cfg)
  elif ch=="3":show_list()
  elif ch=="4":cfg=manage_scripts(cfg)
  elif ch=="5":cfg=setup_webhook(cfg)
  elif ch=="6":cfg=toggle_cache(cfg)
  elif ch=="7":clear();print(f"\n{G}Tam biet! 👋{NC}\n");sys.exit(0)
  else:log("Khong hop le!",R);time.sleep(0.8)
if __name__=="__main__":main()
