"""Optional browser console for live mongosh output. Run on a freshly loaded database."""
import subprocess,os,pathlib,json
from playwright.sync_api import sync_playwright
out=pathlib.Path('docs/midterm/evidence')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':960,'height':1000},device_scale_factor=1.3)
 for f in sorted(pathlib.Path('queries/midterm').glob('q*.js')):
  page.set_content("""<style>body{margin:0}main{padding:16px;background:#161616;color:white;font:23px/1.25 monospace;overflow-wrap:anywhere}div{color:#dddddd;margin-bottom:8px}samp{white-space:pre-wrap}</style><main><div></div><samp></samp></main>""")
  page.locator('div').evaluate('(e,t)=>e.textContent=t','mongosh  /  job_portal  /  '+f.name)
  # Use a local display function to serialize actual result objects compactly.
  js='globalThis.printjson = value => print(JSON.stringify(value)); load('+json.dumps(str(f))+');'
  result=subprocess.run(['mongosh',os.environ['MONGODB_URI'],'--quiet','--eval',js],timeout=40,check=True,capture_output=True,text=True)
  print(f.name,result.stdout,flush=True)
  page.locator('samp').evaluate('(e,t)=>e.textContent=t',result.stdout.strip().splitlines()[0])
  page.locator('main').screenshot(path=str(out/(f.stem+'.png')))
 b.close()
