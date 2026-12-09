# Curso ZARKO CRM

![Logotipo ZARKO](logo.webp)

Página oficial de vendas do curso **Como Vender o Seu Serviço**, em português do Brasil.

Domínio de produção: [curso.grupozarko.com.br](https://curso.grupozarko.com.br/)

A landing page apresenta cinco módulos, uma calculadora interativa, a oferta do curso com isenção do setup de implantação do CRM ZARKO e os links originais para WhatsApp e guia gratuito.

## Arquivos

- `index.html`: página original com metadados SEO, Open Graph e Twitter Cards.
- `logo.webp`: logotipo original fornecido pela ZARKO, também utilizado como favicon.
- `generate-og.py`: gera uma imagem PNG de 1200 × 630 pixels a partir do logotipo original, centralizado sobre fundo azul-marinho.
- `Dockerfile`: gera a imagem social na etapa de build e serve a página com Nginx. Python e Pillow não são necessários no contêiner final.

## Deploy no Coolify

Crie uma aplicação a partir do repositório público `https://github.com/jm181987/curso-zarko-crm`.

| Configuração | Valor |
| --- | --- |
| Branch | main |
| Build Pack | Dockerfile |
| Base Directory | / |
| Dockerfile Location | /Dockerfile |
| Ports Exposes | 80 |
| Domains | https://curso.grupozarko.com.br |

Não requer banco de dados, Metabase nem variáveis de ambiente. O build precisa baixar as imagens base e a biblioteca Pillow. O contêiner final serve arquivos estáticos.

## DNS e HTTPS

No Registro.br (ou provedor DNS autoritativo), adicione um registro A para `curso` apontando ao IPv4 público do servidor Coolify. Mantenha os demais registros existentes. Configure o domínio com HTTPS no Coolify e mantenha as portas 80 e 443 acessíveis para emissão e renovação do certificado TLS pelo proxy.

## Compartilhamento em redes sociais

- Título: Como Vender o Seu Serviço | ZARKO CRM
- Descrição: Aprenda a vender serviços com um método comercial em 5 módulos. Na compra do curso, ganhe a isenção do setup de implantação do CRM ZARKO.
- URL canônica: https://curso.grupozarko.com.br/
- Imagem Open Graph e Twitter Cards: https://curso.grupozarko.com.br/og-image.png
- Idioma: pt_BR
- Dimensões da imagem: 1200 × 630 (PNG)

A imagem social é gerada durante o build Docker. Após o deploy, confirme que o domínio e a imagem retornam HTTP 200 e que o certificado HTTPS está válido. Redes sociais podem manter a prévia anterior em cache; utilize seus validadores de compartilhamento quando disponíveis.

## Teste local

```sh
docker build -t curso-zarko-crm .
docker run --rm -p 8080:80 curso-zarko-crm
```

Abra http://localhost:8080 e http://localhost:8080/og-image.png.

Os textos, estilos, funcionalidades e links externos da página original foram preservados.
