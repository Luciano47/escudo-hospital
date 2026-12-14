"""Escudo Hospital - protecao defensiva/educacional de sistemas hospitalares.
Nao controla hospital real. Protege, em simulacao:
- banco de dados de pacientes (acesso por perfil, minimo necessario)
- maquinas de exames (lista branca de portas/equipamentos)
- entradas e saidas (negar por padrao)
- informacao so para acompanhante autorizado com codigo
- anti-golpe por telefone/celular: hospital nunca pede Pix/senha/codigo
"""
import hashlib, hmac, time
from mosca_seguranca import MoscaSeguranca

PERFIS = {
    "medico": {"prontuario", "exames", "prescricao"},
    "enfermagem": {"prontuario", "sinais_vitais"},
    "recepcao": {"cadastro", "agendamento"},
    "acompanhante": {"estado_geral"},
    "visitante": set(),
}
PORTAS_EXAMES = {104: "DICOM", 443: "HTTPS seguro", 8443: "HTTPS alternativo"}
PORTAS_BLOQUEADAS = {23:"Telnet",21:"FTP",3306:"MySQL exposto",5432:"PostgreSQL exposto",27017:"MongoDB exposto",6379:"Redis exposto",3389:"RDP exposto"}
GOLPE = ["pix", "transferencia urgente", "senha", "codigo do banco", "pague agora", "taxa de liberacao", "deposite", "cartao de credito por telefone"]

class EscudoHospital:
    def __init__(self):
        self.pacientes = {}      # id -> {nome, estado, acompanhante_hash}
        self.bloqueados = set()
        self.tentativas = {}
        self.auditoria = []
        self.mosca = MoscaSeguranca()  # mosca sempre ativa

    def _hash(self, texto):
        return hashlib.sha256(texto.encode()).hexdigest()

    def registrar_paciente(self, pid, nome, estado, codigo_acompanhante):
        # guarda so o hash do codigo do acompanhante, nunca o codigo puro
        self.pacientes[pid] = {"nome": nome, "estado": estado, "acompanhante": self._hash(codigo_acompanhante)}
        return "REGISTRADO"

    def acesso_banco(self, perfil, recurso):
        self.mosca.vigiar(perfil, f"acesso {recurso}")
        ok = recurso in PERFIS.get(perfil, set())
        self.auditoria.append((time.time(), perfil, recurso, ok))
        return "PERMITIDO" if ok else "NEGADO"

    def porta_exame(self, porta):
        if porta in PORTAS_BLOQUEADAS:
            return "BLOQUEADA"
        return "LIBERADA" if porta in PORTAS_EXAMES else "BLOQUEADA POR PADRAO"

    def entrada_saida(self, direcao, autorizado):
        return "LIBERADA" if autorizado else "BLOQUEADA"

    def info_paciente(self, pid, codigo_acompanhante):
        p = self.pacientes.get(pid)
        if not p:
            return "PACIENTE NAO ENCONTRADO"
        if hmac.compare_digest(p["acompanhante"], self._hash(codigo_acompanhante)):
            return f"Estado geral: {p['estado']}"  # so estado geral, sem prontuario
        self.tentativas[pid] = self.tentativas.get(pid, 0) + 1
        if self.tentativas[pid] >= 3:
            self.bloqueados.add(pid)
            return "BLOQUEADO E ALERTA"
        return "NEGADO: so acompanhante autorizado"

    def anti_golpe_telefone(self, mensagem):
        self.mosca.vigiar("telefone", mensagem)
        m = mensagem.lower()
        if any(g in m for g in GOLPE):
            return "GOLPE PROVAVEL: hospital nao pede Pix, senha ou codigo. Desligue e ligue no numero oficial."
        return "SEM SINAL DE GOLPE: confirme sempre no numero oficial do hospital."

if __name__ == "__main__":
    e = EscudoHospital()
    e.registrar_paciente("P1", "Paciente Exemplo", "estavel", "codigo-secreto")
    print(e.info_paciente("P1", "codigo-secreto"))
    print(e.info_paciente("P1", "errado"))
    print(e.anti_golpe_telefone("faca um pix urgente"))
    print(e.porta_exame(23), e.porta_exame(104))
