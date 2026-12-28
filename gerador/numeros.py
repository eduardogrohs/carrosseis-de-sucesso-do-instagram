"""Carrossel "8 números que todo homem 40+ precisa saber" (reusa o estilo de build.py)."""
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build.py')).read()
exec(src[:src.index('S=[]')])   # css, foot, bm
css+='''
.k{margin-bottom:var(--g,56px)}.kh{display:flex;align-items:baseline;gap:22px}.kh .n{width:auto}
.p{display:flex;gap:12px;margin:18px 0 16px}.p div{flex:1;border-radius:16px;padding:12px 4px 14px;text-align:center;font-weight:800;font-size:35px;line-height:1.2;white-space:nowrap}
.p small{display:block;font-size:24px;font-weight:700}
.g{background:#0f9d58}.y{background:#f5b800;color:#000}.v{background:#e0161c}.u{border:3px solid #1ea0ff}
'''
def k(n,t,u,vals,d,lab=('Ideal','Atenção','Alto'),cl='gyv'):
  return f'<div class="k"><div class="kh"><div class="n">{n}</div><div class="t">{t}</div><div class="e" style="margin:0">{u}</div></div><div class="p">'+''.join(f'<div class="{c}"><small>{l}</small>{v}</div>' for c,l,v in zip(cl,lab,vals))+f'</div><div class="d">{d}</div></div>'
def pg(h1,h2,b): return f'<div class="s"><div class="c" style="padding:44px 72px 0"><div class="a" style="font-size:104px;line-height:1.3"><span class="r">{h1}</span><br>{h2}</div><div style="height:5px;background:#ff2a2f;width:300px;margin:14px 0 34px"></div>{b}</div>{foot}</div>'
S=[]
S.append(f'''<div class="s"><div style="position:absolute;left:0;top:0;width:1080px;height:1000px;background:url(foto/retrato.jpg);background-size:1080px;background-position:0 -190px"></div><div style="position:absolute;inset:0;background:linear-gradient(#0000 34%,#000 62%)"></div>
<div style="position:absolute;left:60px;right:60px;bottom:140px;text-align:center"><div class="a r" style="font-size:184px;line-height:1.1">8 números</div><div class="a" style="font-size:88px;margin:0 0 22px;white-space:nowrap">que todo homem 40+</div><div class="a tag" style="font-size:80px;white-space:nowrap">precisa saber de cabeça</div></div>{foot}</div>''')
S.append(pg('Coração','e vasos','<div style="--g:26px">'+
 k(1,'Pressão','mmHg',('&lt; 120/80','120–139/80–89','≥ 140/90'),'Pressão alta costuma não dar sintoma.')
+k(2,'Triglicerídeos','jejum, mg/dL',('&lt; 150','150–199','≥ 200'),'Sobem com álcool, açúcar e gordura na barriga.')
+k(3,'Colesterol LDL','meta por risco, mg/dL',('&lt; 115','&lt; 70','&lt; 50'),'Quem já teve infarto tem meta mais baixa.',('Risco baixo','Risco alto','Muito alto'),'uuu')+'</div>'))
S.append(pg('Açúcar','no sangue',
 k(4,'Glicemia','jejum, mg/dL',('&lt; 100','100–125','≥ 126'),'Mostra o açúcar no momento da coleta.')
+k(5,'Glicada','HbA1c',('&lt; 5,7%','5,7–6,4%','≥ 6,5%'),'Mostra a média dos últimos 2 a 3 meses.')
+'<div class="d" style="font-size:38px">Açúcar alto machuca vasos e nervos. <b class="r" style="font-weight:800">A ereção depende dos dois.</b></div>'))
S.append(pg('Barriga','e peso',
 k(6,'Cintura','cm',('&lt; 94','94–101','≥ 102'),'Meça entre a última costela e o osso do quadril, soltando o ar.')
+k(7,'IMC','kg/m²',('18,5–24,9','25–29,9','≥ 30'),'Não separa músculo de gordura. Por isso a cintura entra junto.')))
S.append(pg('Testosterona','total',
 f'<div class="kh"><div class="n">8</div><div class="t">Considerada baixa</div></div><div class="a b" style="font-size:190px;white-space:nowrap;margin:16px 0 24px">&lt; 300 <span style="font-size:76px;text-transform:none">ng/dL</span></div>'
 +''.join(f'<div class="it" style="margin-bottom:26px"><div style="color:#ff2a2f;font-weight:800;font-size:44px;line-height:1.1">•</div><div class="d" style="font-size:40px">{t}</div></div>' for t in ('Em <b>2 exames</b>, em dias diferentes.','Colhidos <b>pela manhã</b>.','E <b>com sintomas</b>. Número sozinho não fecha diagnóstico.'))))
rows=[('Pressão','&lt; 120/80','120–139/80–89','≥ 140/90'),('Triglicerídeos','&lt; 150','150–199','≥ 200'),('Glicemia','&lt; 100','100–125','≥ 126'),('Glicada','&lt; 5,7%','5,7–6,4%','≥ 6,5%'),('Cintura (cm)','&lt; 94','94–101','≥ 102'),('IMC','18,5–24,9','25–29,9','≥ 30')]
S.append(f'''<div class="s"><div class="c" style="padding:66px 60px 0"><div style="display:flex;align-items:center;justify-content:space-between"><div class="a" style="font-size:104px;white-space:nowrap"><span class="r">Salva</span> esta tabela</div>{bm.format(80,"#ff2a2f")}</div>
<table style="width:100%;border-collapse:separate;border-spacing:0;margin-top:34px;text-align:center;font-size:33px;font-weight:700"><tr class="a" style="font-size:40px"><td></td><td class="g" style="padding:10px 0 14px">Ideal</td><td class="y">Atenção</td><td class="v">Alto</td></tr>'''+''.join('<tr><td class="a" style="text-align:left;font-size:39px;border-bottom:2px solid #444;padding:20px 0;white-space:nowrap">'+a+'</td>'+''.join(f'<td style="border-bottom:2px solid #444;border-left:2px solid #444;white-space:nowrap;padding:0 10px">{x}</td>' for x in v)+'</tr>' for a,*v in rows)+f'''</table>
<div style="font-size:31px;line-height:1.45;margin-top:30px"><b class="b">LDL:</b> meta &lt; 115, &lt; 70 ou &lt; 50, conforme o risco.<br><b class="b">Testosterona:</b> baixa se &lt; 300 em 2 manhãs, com sintomas.</div><div style="font-size:26px;color:#aaa;margin-top:18px">Referência geral. Um exame alterado costuma precisar ser repetido.</div></div>{foot}</div>''')
S.append(f'''<div class="s"><div style="padding:215px 72px 0;text-align:center"><div style="font-size:50px;font-weight:700;line-height:1.35">Os vasos do pênis são finos.<br>Muitas vezes, <span class="r">a ereção avisa<br>antes do coração.</span></div>
<div class="a" style="font-size:112px;line-height:1.32;margin-top:80px">Qual número<br><span class="r">você não sabe?</span></div><div class="a tag" style="font-size:88px;margin:44px 0 60px">Comenta NÚMEROS</div>
<div style="font-size:38px;font-weight:700">Link na bio para agendar a teleconsulta</div><div style="font-size:27px;color:#bbb;margin-top:18px">Dr. Eduardo Gröhs · Urologista · CRM-RS 23362 | RQE 15244</div></div></div>''')
open('numeros.html','w').write('<!doctype html><meta charset=utf8><style>'+css+'</style>'+''.join(S))
