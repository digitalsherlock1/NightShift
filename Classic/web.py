import sys,subprocess,re,base64,pathlib
P=pathlib.Path
src=P('engine.cpp').read_text()
src=re.sub(r'^(void|int|const char\*) (\w+)\(',r'__attribute__((export_name("\2"))) \1 \2(',src,flags=re.M)
P('web.tmp.cpp').write_text(src)
subprocess.run([sys.argv[1],'cc','-target','wasm32-freestanding','-nostdlib','-Wl,--no-entry','-Os','web.tmp.cpp','-o','engine.wasm'],check=True)
P('web.tmp.cpp').unlink()
if P('design.html').exists():
    P('NightShift.html').write_text(P('design.html').read_text().replace('WASM_DATA',base64.b64encode(P('engine.wasm').read_bytes()).decode()))
