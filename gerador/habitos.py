"""Carrossel "7 hábitos para uma ereção melhor em 2027" (reusa o estilo de build.py).

foto/perfil_recorte.jpg é o círculo de 320 px do slide 1 de CARROSSEL_ERECAO_POR_IDADE:
convert slide_1.png -crop 320x320+380+66 +repage foto/perfil_recorte.jpg
"""
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build.py')).read()
exec(src[:src.index('S=[]')])   # css, foot, bm
css+='''
.av{background:url(foto/perfil_recorte.jpg) center/cover!important}
.pf{width:320px;height:320px;border-radius:50%;background:url(foto/perfil_recorte.jpg) center/cover;box-shadow:0 0 0 10px #000,0 0 0 18px #ff2a2f}
.h{margin-bottom:50px}.hh{display:flex;align-items:center;gap:28px;margin-bottom:18px}.hn{font-family:A;font-size:150px;line-height:1.1;color:#ff2a2f;flex:none}
.ht{font-family:A;text-transform:uppercase;font-size:76px;line-height:1.3}.h .d{font-size:39px;line-height:1.36}
.go{background:#141414;border-left:12px solid #1ea0ff;border-radius:22px;padding:22px 30px 26px;margin-top:24px;font-size:36px;line-height:1.32}.go b{color:#1ea0ff;font-weight:800}
.ck{width:104px;height:104px;border:8px solid #fff;border-radius:22px;display:flex;align-items:center;justify-content:center}.ck.on{background:#ff2a2f;border-color:#ff2a2f}
'''
tick='<svg width="72" viewBox="0 0 24 24"><path d="M4 13l5 5L20 6" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def h(n,t,d,g): return f'<div class="h"><div class="hh"><div class="hn">{n}</div><div class="ht">{t}</div></div><div class="d">{d}</div><div class="go"><b>Comece por aqui:</b> {g}</div></div>'
def pg(*x): return f'<div class="s"><div class="c" style="padding:44px 72px 0">{"".join(x)}</div>{foot}</div>'
S=[]
S.append(f'''<div class="s"><div class="c" style="padding:120px 50px 0;text-align:center"><div style="display:flex;justify-content:center;gap:24px;margin-bottom:50px">{f'<div class="ck on">{tick}</div>'+'<div class="ck"></div>'*6}</div>
<div class="a r" style="font-size:250px;line-height:1.3;white-space:nowrap">7 hábitos</div><div class="a" style="font-size:118px;line-height:1.34;white-space:nowrap;margin-bottom:44px">para uma ereção<br>melhor</div><div class="a tag" style="font-size:120px;margin:0 22px">em 2027</div></div>{foot}</div>''')
S.append(pg(h(1,'Mexa o corpo','Ereção depende de fluxo de sangue. Exercício aeróbico regular ajuda os vasos a trabalhar melhor.','caminhada rápida de 40 minutos, 4 vezes por semana. Parado há tempo? Aumente aos poucos.'),
 h(2,'Durma de verdade','Dormir pouco derruba a disposição e pode baixar a testosterona.','hora fixa para deitar. Se você ronca alto e acorda cansado, investigue apneia.')))
S.append(pg(h(3,'Meça a cintura','Gordura na barriga anda junto com testosterona mais baixa e vasos piores.','passe a fita hoje. A partir de <strong>94 cm</strong>, atenção. A partir de <strong>102 cm</strong>, alto.'),
 h(4,'Largue cigarro e vape','A nicotina contrai os vasos. E vape não é saída: o uso diário também foi associado a falha na ereção.','marque a data para parar e peça ajuda. Existe tratamento.')))
S.append(f'''<div class="s"><div class="c" style="padding:300px 100px 0"><div style="width:230px;height:230px;border-radius:50%;background:#ff2a2f;display:flex;align-items:center;justify-content:center">{bm.format(92,"#fff")}</div>
<div style="font-size:64px;font-weight:800;line-height:1.22;margin-top:60px"><span class="r">ANTES DE CONTINUAR...</span><br><span class="b">salva este post</span> e escolhe <span style="white-space:nowrap">1 hábito</span> para começar em janeiro.</div><div style="font-size:40px;color:#bbb;margin-top:40px">Um só. Faltam 3 na lista.</div></div>{foot}</div>''')
S.append(pg(h(5,'Cheque seus números','Pressão, glicose e colesterol altos machucam os vasos, quase sempre sem sintoma. A ereção pode avisar antes do coração.','marque o check-up ainda em janeiro.'),
 h(6,'Maneire no álcool','Uma dose pode até relaxar. O excesso atrapalha a ereção na hora e, com o tempo, a saúde toda.','defina dias sem álcool na semana.')))
S.append(pg('<div class="hh" style="margin-top:20px"><div class="hn" style="font-size:300px">7</div><div class="ht" style="font-size:98px">Tire a pressão<br>do desempenho</div></div>',
 '<div class="d" style="font-size:43px;line-height:1.4;margin-bottom:46px">O medo de falhar põe o corpo em alerta. E corpo em alerta <b class="r" style="font-weight:800">atrapalha a ereção.</b></div>',
 ''.join(f'<div class="it" style="margin-bottom:28px"><div style="color:#ff2a2f;font-weight:800;font-size:46px;line-height:1.1">•</div><div class="d" style="font-size:41px">{t}</div></div>' for t in ('<b>Converse</b> com a sua parceria, fora da cama.','<b>Vá sem pressa.</b> Sexo não é só penetração.','<b>Uma falha isolada</b> acontece com quase todo homem.')),
 '<div class="go" style="margin-top:44px;font-size:40px"><b>Falha que se repete?</b> Não culpe só a ansiedade. Pode haver causa física.</div>'))
S.append(f'''<div class="s"><div class="c" style="padding:110px 50px 0;text-align:center"><div class="pf" style="margin:0 auto 54px"></div><div style="font-size:46px;font-weight:700;line-height:1.35">Se a falha se repete, não é frescura.<br><span class="r">Investigue.</span></div><div class="a" style="font-size:104px;line-height:1.32;margin-top:38px;white-space:nowrap">Qual hábito<br><span class="r">vem primeiro?</span></div><div class="a tag" style="font-size:92px;margin:34px 22px 48px">Comenta 2027</div>
<div style="font-size:38px;font-weight:700">Link na bio para agendar a teleconsulta</div><div style="font-size:27px;color:#bbb;margin-top:18px">Dr. Eduardo Gröhs · Urologista · CRM-RS 23362 | RQE 15244</div></div></div>''')
open('habitos.html','w').write('<!doctype html><meta charset=utf8><style>'+css+'</style>'+''.join(S))
