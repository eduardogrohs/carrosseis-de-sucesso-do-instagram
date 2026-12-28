"""Carrossel "Sua ereção aos 20, 30, 40, 50 e 60+" (reusa o estilo de build.py)."""
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build.py')).read()
exec(src[:src.index('S=[]')])   # css, foot, bm
css+='''
.av{background:url(foto/perfil.jpg) center 0/86px!important}
.pf{width:320px;height:320px;border-radius:50%;background:url(foto/perfil.jpg) center/cover;border:0;box-shadow:0 0 0 10px #000,0 0 0 18px #ff2a2f}
.big{font-size:230px;line-height:1.05;color:#ff2a2f}.box{border-radius:22px;padding:24px 32px 28px;margin-bottom:24px;background:#141414;border-left:12px solid}
.box .h{font-weight:800;font-size:34px;margin-bottom:8px}.box .d{font-size:38px;line-height:1.32}
.n1{border-color:#0f9d58}.n1 .h{color:#2fcf80}.n2{border-color:#f5b800}.n2 .h{color:#f5b800}.n3{border-color:#1ea0ff}.n3 .h{color:#1ea0ff}
'''
def dec(i,sub,a,b,c):
  bx=lambda k,h,t:f'<div class="box {k}"><div class="h">{h}</div><div class="d">{t}</div></div>'
  return f'''<div class="s"><div class="c" style="padding:62px 72px 0"><div style="display:flex;align-items:center;gap:34px;margin-bottom:26px"><div><div style="font-weight:800;font-size:36px;color:#bbb">AOS</div><div class="a big">{i}</div></div><div style="font-weight:800;font-size:50px;line-height:1.2;padding-top:40px">{sub}</div></div>
{bx('n1','O que costuma ser normal',a)}{bx('n2','Não ignore',b)}{bx('n3','O que fazer',c)}</div>{foot}</div>'''
S=[]
cols=['#ffffff','#ffd0d1','#ff9a9c','#ff6165','#ff2a2f']
nums=''.join(f'<span style="color:{c}">{n}</span>' for n,c in zip((20,30,40,50,'60+'),cols))
S.append(f'''<div class="s"><div style="padding:66px 50px 0;text-align:center"><div class="pf" style="margin:0 auto 26px"></div><div class="a" style="font-size:212px;line-height:1.3;white-space:nowrap">Sua ereção</div>
<div style="font-weight:800;font-size:46px;color:#bbb;margin:4px 0 2px">aos</div>
<div class="a" style="display:flex;justify-content:center;gap:30px;font-size:156px;line-height:1.2;margin-bottom:36px">{nums}</div>
<div class="a tag" style="font-size:74px;white-space:nowrap">o que é normal em cada idade</div></div>{foot}</div>''')
S.append(dec('20','Rápida, mas não à prova de falha.','Ereção rápida. A segunda vez pode vir em poucos minutos.','Falhar com frequência. Ansiedade, álcool e sono ruim pesam, mas também pode haver causa física.','Não tome comprimido por conta própria. Procure a causa.'))
S.append(dec('30','“Sou novo demais para isso.” Será?','A segunda vez começa a demorar mais para vir.','Num estudo italiano, <b>1 em cada 4</b> homens que procuraram o médico por falha tinha até 40 anos.','Olhe para sono, peso, cigarro e álcool. Se repetir, investigue.'))
S.append(dec('40','A ereção pode avisar antes do coração.','Precisar de um pouco mais de tempo e de estímulo.','Falha que se repete. Pode ser o primeiro sinal de problema nos vasos.','Meça pressão, glicemia, colesterol e cintura. Dor no peito ou falta de ar no esforço: procure atendimento logo.'))
S.append(dec('50','Mais lenta é uma coisa. Falhar sempre é outra.','Ereção um pouco menos firme e intervalo maior entre uma vez e outra.','Dos 40 aos 70, cerca de <b>metade</b> dos homens tem algum grau de dificuldade. Comum não é sem solução.','Converse sobre a próstata aos 50. Aos 45, se você é negro ou tem pai ou irmão com câncer de próstata.'))
S.append(dec('60+','A vida sexual não tem data para acabar.','Precisar de toque direto. O intervalo pode passar de um dia.','Achar que acabou. Num estudo, só <b>15 em cada 100</b> homens de 70 anos tinham falha completa.','Leve a lista de remédios à consulta. Quem usa nitrato não pode tomar tadalafila.'))
rows=[('20','Rápida, recupera em minutos','Falhar com frequência'),('30','Segunda vez demora mais','Achar que é novo demais'),('40','Pede mais tempo e estímulo','Falha que se repete: vasos'),('50','Menos firme, intervalo maior','Falhar quase sempre'),('60+','Pede toque direto','Achar que acabou')]
S.append(f'''<div class="s"><div class="c" style="padding:66px 60px 0"><div style="display:flex;align-items:center;justify-content:space-between"><div class="a" style="font-size:104px;white-space:nowrap"><span class="r">Salva</span> este resumo</div>{bm.format(80,"#ff2a2f")}</div>
<table style="width:100%;border-collapse:separate;border-spacing:0;margin-top:40px;font-size:35px;font-weight:700;line-height:1.25"><tr class="a" style="font-size:42px;text-align:center"><td style="width:150px"></td><td style="background:#0f9d58;padding:12px 0 16px">Normal</td><td style="background:#f5b800;color:#000">Não ignore</td></tr>'''+''.join(f'<tr><td class="a r" style="font-size:74px;border-bottom:2px solid #444;padding:14px 0">{a}</td>'+''.join(f'<td style="border-bottom:2px solid #444;border-left:2px solid #444;padding:14px 22px;width:405px">{x}</td>' for x in v)+'</tr>' for a,*v in rows)+f'''</table>
<div style="font-size:42px;font-weight:800;line-height:1.35;margin-top:44px;text-align:center">A idade explica ficar mais lento.<br><span class="r">Não explica parar de funcionar.</span></div></div>{foot}</div>''')
S.append(f'''<div class="s"><div style="padding:130px 60px 0;text-align:center"><div class="pf" style="margin:0 auto 60px"></div><div class="a" style="font-size:118px;line-height:1.32">Em que fase<br><span class="r">você está?</span></div><div class="a tag" style="font-size:92px;margin:40px 0 50px">Comenta IDADE</div>
<div style="font-size:38px;font-weight:700">Link na bio para agendar a teleconsulta</div><div style="font-size:27px;color:#bbb;margin-top:18px">Dr. Eduardo Gröhs · Urologista · CRM-RS 23362 | RQE 15244</div></div></div>''')
open('decadas.html','w').write('<!doctype html><meta charset=utf8><style>'+css+'</style>'+''.join(S))
