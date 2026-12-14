# Escudo Hospital 🏥🛡️

Proteção defensiva e educacional dos sistemas de hospital:

- **Banco de dados de pacientes**: acesso por perfil (médico, enfermagem, recepção, acompanhante), só o mínimo necessário, com auditoria.
- **Máquinas de exames**: só portas da lista branca (DICOM 104, HTTPS 443/8443); Telnet, FTP, bancos expostos e RDP bloqueados.
- **Entradas e saídas**: negar por padrão, liberar só autorizado.
- **Paciente**: informação (só estado geral) apenas para o **acompanhante autorizado** com código — guardado só como hash SHA-256. Três tentativas erradas bloqueiam e alertam.
- **Anti-golpe por telefone/celular**: hospital não pede Pix, senha, código do banco nem taxa de liberação. Se pedirem, é golpe provável: desligue e ligue no número oficial.

> Programa educacional/defensivo. Não controla hospital real nem substitui a segurança oficial (LGPD, prontuário eletrônico, equipe de TI).

## Rodar
```bash
python3 escudo_hospital.py
python3 testar_100.py
```
Teste de prova: **100/100**.

## Aberto para estudantes e universidades
Bem-vindos 🎓 Estudem, testem e melhorem. Licença MIT.
