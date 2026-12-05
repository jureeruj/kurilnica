import json,os
d=os.path.dirname(os.path.abspath(__file__))
r=lambda f:open(os.path.join(d,f)).read()
s=r('app.src.html')
s=s.replace('__BLANK__',r('parts/blank.svg')).replace('__FULL__',r('parts/full.svg')).replace('__RAZLAGA__',r('parts/razlaga.html'))
import sys
own,rep=(sys.argv[1:3]+['',''])[:2] if len(sys.argv)>2 else ('','kurilnica-podatki')
s=s.replace('__OWNER__',own).replace('__REPO__',rep)
s=s.replace('__CHIPS__',r('parts/chips.json').replace('<','\\u003c'))
open(os.path.join(d,'index.html'),'w').write(s)
print(len(s))
