import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),"node_modules","@fontsource")
css=f'''
@font-face{{font-family:A;src:url(file://{F}/anton/files/anton-latin-400-normal.woff2)}}
@font-face{{font-family:M;font-weight:500;src:url(file://{F}/montserrat/files/montserrat-latin-500-normal.woff2)}}
@font-face{{font-family:M;font-weight:700;src:url(file://{F}/montserrat/files/montserrat-latin-700-normal.woff2)}}
@font-face{{font-family:M;font-weight:800;src:url(file://{F}/montserrat/files/montserrat-latin-800-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{background:#333}}
.s{{width:1080px;height:1350px;background:#000;color:#fff;position:relative;overflow:hidden;font-family:M;font-weight:500}}
.a{{font-family:A;font-weight:400;text-transform:uppercase;line-height:1.12}} .r{{color:#ff2a2f}} .b{{color:#1ea0ff}}
.tag{{background:#1ea0ff;color:#000;border-radius:18px;padding:10px 28px 14px;text-align:center}}
.foot{{position:absolute;left:72px;right:72px;bottom:44px;display:flex;align-items:center;gap:18px;font-size:27px;font-weight:700;color:#cfcfcf}}
.av{{width:68px;height:68px;border-radius:50%;border:3px solid #ff2a2f;background:url(foto/retrato.jpg);background-size:100px;background-position:-17px -23px}}
.arr{{margin-left:auto;color:#ff2a2f;font-family:A;font-size:32px}}
.it{{display:flex;gap:30px;margin-bottom:34px}} .n{{font-family:A;font-size:68px;color:#1ea0ff;line-height:1;width:84px;flex:none;text-align:right}}
.t{{font-weight:800;font-size:44px;line-height:1.15}} .e{{font-size:31px;color:#b9b9b9;margin:4px 0 8px}} .d{{font-size:35px;line-height:1.32}}
'''
foot='<div class="foot"><div class="av"></div>@dreduardogrohs<span class="arr">ARRASTA →</span></div>'
def lst(h1,h2,items):
  gap=30 if len(items)>3 else 62
  return f'<div class="s"><div style="padding:66px 72px 0"><div class="a" style="font-size:104px"><span class="r">{h1}</span><br>{h2}</div><div style="height:5px;background:#ff2a2f;width:300px;margin:22px 0 40px"></div>'+''.join(f'<div class="it" style="margin-bottom:{gap}px"><div class="n">{n}</div><div><div class="t">{t}</div><div class="e">{e}</div><div class="d">{d}</div></div></div>' for n,t,e,d in items)+f'</div>{foot}</div>'
bm='<svg width="{0}" viewBox="0 0 24 30"><path fill="{1}" d="M2 0h20v30L12 21 2 30z"/></svg>'
S=[]
S.append(f'''<div class="s" style="background:#000 url(capa.jpg) no-repeat;background-size:1080px;background-position:0 -190px">
<div style="position:absolute;inset:0;background:linear-gradient(#0000 42%,#000 62%)"></div>
<div style="position:absolute;left:60px;right:60px;bottom:140px;text-align:center"><div class="a r" style="font-size:176px;line-height:1.1">10 remédios</div>
<div class="a" style="font-size:91px;margin:0 0 22px">que podem derrubar a</div><div class="a tag" style="font-size:80px;white-space:nowrap">ereção (e ninguém avisa)</div></div>{foot}</div>''')
S.append(lst('Remédios','para pressão',[
(1,'Betabloqueadores','propranolol, atenolol, metoprolol','São os mais associados à queda da ereção. O nebivolol costuma se sair melhor.'),
(2,'Diuréticos tiazídicos','hidroclorotiazida, clortalidona','Ligação antiga, mas os estudos recentes divergem.'),
(3,'Espironolactona','','Bloqueia parte da ação da testosterona. Pode baixar o desejo e aumentar as mamas.'),
(4,'Clonidina e metildopa','','Agem no cérebro e podem reduzir desejo e ereção.')]))
S.append(f'''<div class="s"><div style="padding:350px 110px 0"><div style="width:230px;height:230px;border-radius:50%;background:#ff2a2f;display:flex;align-items:center;justify-content:center">{bm.format(92,"#fff")}</div>
<div style="font-size:62px;font-weight:800;line-height:1.2;margin-top:60px"><span class="r">ANTES DE CONTINUAR...</span><br><span class="b">salva este post</span> e leva a lista na sua próxima consulta.</div><div style="font-size:38px;color:#bbb;margin-top:40px">Faltam 6 remédios.</div></div>{foot}</div>''')
S.append(lst('Remédios para','mente e dor',[
(5,'Antidepressivos','sertralina, paroxetina, fluoxetina, escitalopram','Podem reduzir o desejo, atrasar o orgasmo e atrapalhar a ereção.'),
(6,'Antipsicóticos','risperidona, haloperidol','Podem elevar a prolactina, e prolactina alta derruba desejo e testosterona.'),
(7,'Opioides de uso contínuo','morfina, metadona, tramadol','Usados por muito tempo, podem baixar a testosterona.')]))
S.append(lst('Próstata,','cabelo e enjoo',[
(8,'Finasterida e dutasterida','próstata aumentada e queda de cabelo','Uma parte dos homens relata menos desejo, ereção mais fraca e menos sêmen.'),
(9,'Bloqueio hormonal','câncer de próstata','Corta a testosterona de propósito. O efeito na ereção é esperado e deve ser conversado antes.'),
(10,'Metoclopramida','enjoo e má digestão','Pode elevar a prolactina, principalmente com uso prolongado.')]))
S.append(f'''<div class="s"><div style="padding:80px 72px 0"><div class="a" style="font-size:118px;white-space:nowrap"><span class="r">Não pare</span><br>por conta própria</div>
<div style="font-size:40px;line-height:1.4;margin:34px 0 50px">Parar de repente um remédio de pressão ou um antidepressivo pode ser <b style="font-weight:800">mais perigoso que a falha na ereção.</b></div>'''+''.join(f'<div class="it" style="margin-bottom:40px"><div class="n">{n}</div><div class="d" style="font-size:38px;padding-top:6px">{t}</div></div>' for n,t in [(1,'<b>Anote</b> quando começou o remédio e quando a ereção mudou.'),(2,'<b>Leve a lista completa</b> à consulta, com as doses.'),(3,'<b>Pergunte:</b> dá para trocar ou ajustar? Muitas vezes dá.')])+f'''</div>{foot}</div>''')
S.append(f'''<div class="s"><div style="position:absolute;left:0;top:0;width:1080px;height:1000px;background:url(foto/retrato.jpg);background-size:1080px;background-position:0 -190px"></div><div style="position:absolute;inset:0;background:linear-gradient(#0000 34%,#000 66%)"></div>
<div style="position:absolute;left:60px;right:60px;bottom:78px;text-align:center"><div class="a" style="font-size:88px;white-space:nowrap">Você toma <span class="r">algum desses?</span></div><div class="a tag" style="font-size:84px;margin:24px 0 34px">Comenta REMÉDIO</div>
<div style="font-size:36px;font-weight:700">Link na bio para agendar a teleconsulta</div><div style="font-size:27px;color:#bbb;margin-top:16px">Dr. Eduardo Gröhs · Urologista · CRM-RS 23362 | RQE 15244</div></div></div>''')
rows=[('Pressão','mmHg','&lt; 120/80','120–139 / 80–89','≥ 140/90'),('Glicemia','jejum, mg/dL','&lt; 100','100–125','≥ 126'),('Glicada','HbA1c','&lt; 5,7%','5,7–6,4%','≥ 6,5%'),('Triglicerídeos','jejum, mg/dL','&lt; 150','150–199','≥ 200'),('Cintura','cm','&lt; 94','94–101','≥ 102'),('IMC','kg/m²','18,5–24,9','25–29,9','≥ 30')]
T=f'''<div class="s" style="height:1920px"><div style="position:absolute;right:120px;top:130px">{bm.format(64,"#fff")}</div>
<div style="padding:270px 60px 0"><div class="a" style="font-size:118px;text-align:center;line-height:1.14">Os números do<br><span class="r">homem 40+</span></div>
<table style="width:100%;border-collapse:separate;border-spacing:0;margin-top:44px;text-align:center;font-size:33px;font-weight:700"><tr class="a" style="font-size:42px"><td></td><td style="color:#fff;background:#0f9d58;border-radius:14px 0 0 0;padding:12px 0 16px">Ideal</td><td style="background:#f5b800;color:#000">Atenção</td><td style="background:#e0161c;border-radius:0 14px 0 0">Alto</td></tr>'''+''.join(f'<tr>'+f'<td style="text-align:left;border-bottom:2px solid #444;padding:21px 0"><div class="a" style="font-size:41px">{a}</div><div style="font-size:23px;font-weight:500;color:#aaa">{b}</div></td>'+''.join(f'<td style="border-bottom:2px solid #444;border-left:2px solid #444;white-space:nowrap;padding:0 12px">{x}</td>' for x in (c,d,e))+'</tr>' for a,b,c,d,e in rows)+f'''</table>
<div style="margin-top:34px;display:flex;gap:24px"><div style="flex:1;border:3px solid #1ea0ff;border-radius:18px;padding:20px 24px"><div class="a b" style="font-size:40px">Colesterol LDL</div><div style="font-size:27px;line-height:1.38">A meta muda com o risco:<br><b>baixo &lt; 115 · alto &lt; 70<br>muito alto &lt; 50</b></div></div>
<div style="flex:1;border:3px solid #1ea0ff;border-radius:18px;padding:20px 24px"><div class="a b" style="font-size:40px">Testosterona total</div><div style="font-size:27px;line-height:1.38">Baixa: <b>&lt; 300 ng/dL</b> em 2 exames pela manhã, <b>com sintomas</b></div></div></div>
<div style="text-align:center;font-size:24px;color:#aaa;margin-top:26px">Referência geral. O diagnóstico é feito na consulta.<br>Dr. Eduardo Gröhs · @dreduardogrohs</div></div></div>'''
open('i.html','w').write('<!doctype html><meta charset=utf8><style>'+css+'</style>'+''.join(S)+T)
