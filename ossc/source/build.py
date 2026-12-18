import base64,sys,os
d=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(d,'src','app.html')
src=open(p if os.path.exists(p) else os.path.join(d,'app.html')).read()
src=src.replace('/*FONT_HEAD*/',base64.b64encode(open(os.path.join(d,'intertight.woff2'),'rb').read()).decode())
open(sys.argv[1],'w').write(src)
