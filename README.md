# Horus Group — novo site

Redesenho do site [horusgrp.com.br](https://www.horusgrp.com.br/br/), com o mesmo conteúdo e a mesma identidade visual
(logotipo, azul da Horus Prevention e verde-água da Horus Risk) em um layout moderno e responsivo.

Site estático (HTML, CSS e JavaScript puros), sem dependências nem etapa de build obrigatória.
As fontes (Manrope e Inter, licença SIL OFL) ficam hospedadas em `assets/fonts`, sem chamadas ao Google Fonts.

## Páginas

| Arquivo | Conteúdo (página original) |
| --- | --- |
| `index.html` | Início: empresas do grupo, diferenciais, serviços, missão e clientes |
| `quem-somos.html` | Horus Group (`quemsomos.php`) |
| `diferenciais.html` | Profissionais, infraestrutura e terceirização (`proposta_*.php`) |
| `horus-prevention.html` | Horus Prevention + Prevenção a Fraudes (`grupo_prevention*.php`) |
| `horus-risk.html` | Horus Risk + Produtos e Serviços (`grupo_risk*.php`) |
| `multimidia.html` | Vídeos e entrevistas em rádio (`multimidia.php`) |
| `contato.html` | Contato e Trabalhe conosco (`contato.php`) |

## Como visualizar

Abra o `index.html` no navegador, ou sirva a pasta:

```sh
python3 -m http.server 8000
# http://localhost:8000
```

## Editando

Cabeçalho, rodapé e conteúdo das páginas são gerados por `tools/build.py`, para que o menu e o rodapé
fiquem iguais em todas as páginas. Edite o script e rode:

```sh
python3 tools/build.py
```

Estilos em `assets/css/style.css`; comportamento (menu mobile, animações, player de vídeos, formulário)
em `assets/js/main.js`.

## Pendências antes de publicar

- **Formulário de contato**: hoje ele abre o aplicativo de e-mail do visitante (`mailto:`). Para envio direto,
  ligar a um backend (o PHP atual do site, Formspree, etc.) e adicionar proteção anti-spam.
- **Logotipos em alta resolução**: os logos e fotos vieram do site atual e são pequenos (ex.: logo com 197 px).
  Versões em SVG ou PNG maiores deixarão o site mais nítido em telas retina.
- **Versões em inglês e espanhol**: os links EN/ES apontam para as páginas do site atual.
