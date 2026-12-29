"""Arte única "Check-up 2027 do homem 40+" (reusa o estilo de build.py)."""
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build.py')).read()
exec(src[:src.index('S=[]')])   # css, foot, bm
css+=".pf{width:170px;height:170px;border-radius:50%;background:url(foto/perfil.jpg) center/cover;box-shadow:0 0 0 7px #000,0 0 0 13px #ff2a2f;flex:none}"
rows=[('40+','#0f9d58','#fff','<b>Pressão, glicemia,<br>colesterol e cintura</b>','Teste de hepatite C, uma vez na vida'),
('45+','#f5b800','#000','<b>Próstata</b>, se você é negro ou tem pai ou irmão com a doença','Intestino: pergunte ao seu médico'),
('50+','#1ea0ff','#000','<b>Conversa sobre a próstata</b> e teste de sangue oculto nas fezes (FIT)','Vacina do herpes-zóster'),
('JÁ','#ff2a2f','#fff','<b>Sangue na urina ou nas fezes, jato fraco ou ereção que falha</b>','Não espere o check-up')]
r=''.join(f'<div style="display:flex;margin-bottom:14px;background:#161616;border-radius:22px;overflow:hidden;min-height:182px"><div class="a" style="width:210px;flex:none;display:flex;align-items:center;justify-content:center;font-size:92px;background:{c};color:{f}">{a}</div><div style="flex:1;padding:18px 28px;display:flex;flex-direction:column;justify-content:center"><div style="font-size:37px;font-weight:600;line-height:1.26">{t}</div><div style="font-size:32px;color:#c4c4c4;line-height:1.3;margin-top:6px">{u}</div></div></div>' for a,c,f,t,u in rows)
h=f'''<div class="s"><div class="c" style="padding:58px 54px 0"><div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:26px"><div><div class="a" style="font-size:146px;line-height:1.24;white-space:nowrap">Check-up <span class="r">2027</span></div><div style="font-size:41px;font-weight:800">O que o homem 40+ precisa marcar</div></div></div>{r}
<div style="display:flex;align-items:center;gap:36px;margin:32px 13px 0"><div class="pf"></div><div style="flex:1"><div class="a" style="font-size:58px;line-height:1.3;white-space:nowrap"><span class="r">Salva</span> e manda para um amigo</div><div style="font-size:31px;font-weight:700;margin-top:6px">@dreduardogrohs</div><div style="font-size:22px;color:#bbb;white-space:nowrap;margin-top:4px">Dr. Eduardo Gröhs · Urologista · CRM-RS 23362 | RQE 15244</div></div></div></div></div>'''
open('checkup.html','w').write('<!doctype html><meta charset=utf8><style>'+css+'</style>'+h)
