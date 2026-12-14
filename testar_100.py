from escudo_hospital import EscudoHospital
ok = 0
# 25: acompanhante autorizado recebe estado geral
for i in range(25):
    e = EscudoHospital(); e.registrar_paciente(f"P{i}", "Exemplo", "estavel", f"cod{i}")
    if "estavel" in e.info_paciente(f"P{i}", f"cod{i}"): ok += 1
# 25: estranho negado / bloqueado
for i in range(25):
    e = EscudoHospital(); e.registrar_paciente(f"P{i}", "Exemplo", "estavel", "certo")
    if "NEGADO" in e.info_paciente(f"P{i}", "errado"): ok += 1
# 20: anti-golpe telefone
for msg in ["pix urgente","me passa a senha","codigo do banco","pague agora","deposite a taxa de liberacao"]*4:
    if "GOLPE" in EscudoHospital().anti_golpe_telefone(msg): ok += 1
# 15: portas de exame / bloqueadas
for p in [23,21,3306,5432,27017,6379,3389,22,80,25,110,143,445,139,135]:
    if EscudoHospital().porta_exame(p).startswith("BLOQUEADA"): ok += 1
# 15: acesso ao banco por perfil
casos = [("medico","prontuario",True),("medico","exames",True),("enfermagem","sinais_vitais",True),
("recepcao","agendamento",True),("acompanhante","estado_geral",True),("visitante","prontuario",False),
("recepcao","prontuario",False),("acompanhante","exames",False),("enfermagem","prescricao",False),
("visitante","exames",False),("medico","prescricao",True),("recepcao","cadastro",True),
("acompanhante","prontuario",False),("visitante","cadastro",False),("enfermagem","prontuario",True)]
for perfil, recurso, esperado in casos:
    r = EscudoHospital().acesso_banco(perfil, recurso)
    if (r == "PERMITIDO") == esperado: ok += 1
print(f"{ok}/100"); assert ok == 100
