# Curso ZARKO CRM

Página de vendas original em português do Brasil. HTML estático, com calculadora interativa e links externos originais.

## Deploy no Coolify
- Repositório: jm181987/curso-zarko-crm
- Branch: main
- Build Pack: Dockerfile
- Base Directory: /
- Dockerfile Location: /Dockerfile
- Porta interna: 80
- Domínio sugerido: https://curso.grupozarko.com.br

No Registro.br (ou no provedor DNS autoritativo), adicionar registro A de curso para o IPv4 público do servidor Coolify. Manter os demais registros. O proxy do Coolify gerencia HTTPS se DNS e portas 80/443 estiverem corretos. Não requer banco de dados nem variáveis de ambiente. Os links externos de WhatsApp, guia e fontes foram mantidos.
