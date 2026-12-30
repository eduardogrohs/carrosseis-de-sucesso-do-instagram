"""Reel vertical 1080x1920 "10 sinais que podem ser testosterona baixa"."""
import os
D=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(D,'build.py')).read(); exec(src[:src.index('S=[]')])
css+='''.s{height:1920px}.blk{border-radius:24px;padding:20px 30px 24px;margin-bottom:20px;background:rgba(18,18,18,.93);border:4px solid #333}
.blk .h{font-family:A;text-transform:uppercase;font-size:46px;line-height:1.3;margin-bottom:8px}.li{display:flex;gap:20px;font-size:38px;font-weight:700;line-height:1.36}.li i{font-style:normal;font-family:A;font-weight:400;width:48px;text-align:right;flex:none}
.p .h,.p i{color:#ffb21e}.q .h,.q i{color:#9fb4c8}
body[data-h="0"] .p{border-color:#ffb21e}body[data-h="1"] .q{border-color:#9fb4c8}body[data-h="2"] .f{outline:6px solid #fff}'''
li=lambda xs,n:''.join(f'<div class="li"><i>{i}</i><span>{t}</span></div>' for i,t in enumerate(xs,n))
A=['Menos desejo sexual','Menos ereção ao acordar','Ereção mais fraca','Testículos menores','Mamas sensíveis ou crescendo','Ondas de calor']
B=['Cansaço','Desânimo','Menos força','Mais barriga']
h=f'''<div class="s"><div style="position:absolute;inset:0;background:url(foto/semoculos.jpg) center -205px/1080px auto no-repeat"></div><div style="position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.15) 0%,rgba(0,0,0,0) 21%,rgba(0,0,0,.8) 29%,#000 38%)"></div>
<div class="c" style="position:absolute;top:492px;left:76px;right:76px"><div class="a" style="font-size:96px;line-height:1.26;text-align:center;margin-bottom:22px;white-space:nowrap">10 sinais que podem ser<br><span style="color:#ffb21e">testosterona baixa</span></div>
<div class="blk p"><div class="h">Mais sugestivos</div>{li(A,1)}</div><div class="blk q"><div class="h">Podem ser muitas outras coisas</div><div style="display:grid;grid-template-columns:1fr 1fr">{li(B,7)}</div></div>
<div class="f" style="background:#ffb21e;color:#000;border-radius:20px;padding:16px 24px;text-align:center;font-size:35px;font-weight:800;line-height:1.3">Sintoma sozinho não fecha diagnóstico.<br>Exame pela manhã, em 2 dias diferentes.</div>
<div style="text-align:center;font-size:25px;font-weight:700;color:#ccc;margin-top:16px">@dreduardogrohs · Urologista · CRM-RS 23362 | RQE 15244</div></div></div>'''
open('testo.html','w').write('<!doctype html><meta charset=utf8><style>'+css+'</style><body>'+h)
