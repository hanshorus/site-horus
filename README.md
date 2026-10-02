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

## Pendências

| Status | Item | Como resolver |
| :---: | --- | --- |
| ⏳ Pendente | **Logotipos em melhor resolução.** Os atuais vieram do site antigo e são pequenos (o do Horus Group tem 197 × 76 px), por isso ficam levemente borrados em telas de alta resolução. | Receber os logos em SVG (ideal) ou PNG com fundo transparente, com pelo menos 600 px de largura, e substituir os arquivos abaixo **mantendo os mesmos nomes**. Nenhuma outra alteração é necessária. |
| ℹ️ Decidido | **Fotos.** Fotos reais da operação não podem ser usadas no momento (NDA). O site usa as fotos de banco de imagens do site antigo, só nas páginas internas. | Se houver fotos liberadas no futuro, substituir os arquivos em `assets/img/fotos/` mantendo os nomes. |
| ℹ️ Decidido | **Contato.** Sem formulário: o atendimento é por telefone/WhatsApp (+55 11 4858.5773) e e-mail (horus@horusgrp.com.br). | Número e e-mail ficam no topo de `tools/build.py` (`PHONE`, `TEL`, `WHATSAPP`, `EMAIL`). Altere ali e rode o script. |
| ⏳ Pendente | **Versões em inglês e espanhol.** Os links EN/ES apontam para o site antigo. | Traduzir as páginas quando o conteúdo em português estiver aprovado. |

### Arquivos de logotipo a substituir

| Arquivo | Onde aparece | Tamanho atual |
| --- | --- | --- |
| `assets/img/logo-horus-group.png` | Cabeçalho e rodapé de todas as páginas | 197 × 76 px |
| `assets/img/logo-horus-prevention.jpg` | Início, Quem somos e Horus Prevention | 250 × 101 px |
| `assets/img/logo-horus-risk.jpg` | Início, Quem somos e Horus Risk | 250 × 101 px |

> Se os novos logos vierem em outro formato (por exemplo `.svg`), troque a extensão nas referências de `tools/build.py` e rode `python3 tools/build.py`.
