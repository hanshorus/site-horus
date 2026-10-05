# Horus Group — novo site

Redesenho do site [horusgrp.com.br](https://www.horusgrp.com.br/br/), com o mesmo conteúdo e a mesma identidade visual
(logotipo, azul da Horus Prevention e verde-água da Horus Risk), em português, inglês e espanhol.

Site estático (HTML, CSS e JavaScript puros), sem dependências para hospedar.
As fontes (Manrope e Inter, licença SIL OFL) ficam em `assets/fonts`, sem chamadas ao Google Fonts.

## Páginas

| Página | Português (`/`) | Inglês (`/en/`) | Espanhol (`/es/`) | Página original |
| --- | --- | --- | --- | --- |
| Início | `index.html` | `index.html` | `index.html` | `index.php` |
| Quem somos | `quem-somos.html` | `about.html` | `quienes-somos.html` | `quemsomos.php` |
| Diferenciais | `diferenciais.html` | `differentiators.html` | `diferenciales.html` | `proposta_*.php` |
| Horus Prevention | `horus-prevention.html` | `horus-prevention.html` | `horus-prevention.html` | `grupo_prevention*.php` |
| Horus Risk | `horus-risk.html` | `horus-risk.html` | `horus-risk.html` | `grupo_risk*.php` |
| Multimídia | `multimidia.html` | `multimedia.html` | `multimedia.html` | `multimidia.php` |
| Contato | `contato.html` | `contact.html` | `contacto.html` | `contato.php` |

Também são gerados `sitemap.xml`, `robots.txt` e `br/index.html`, que redireciona o endereço antigo `/br/` para a nova página inicial.

## Como visualizar

Abra o `index.html` no navegador, ou sirva a pasta:

```sh
python3 -m http.server 8000
# http://localhost:8000
```

## Editando

| O que mudar | Onde |
| --- | --- |
| Textos (nos três idiomas), telefone, e-mail, vídeos e clientes | `tools/content.py` |
| Estrutura das páginas, cabeçalho, rodapé, sitemap | `tools/build.py` |
| Visual | `assets/css/style.css` |
| Comportamento (menu, animações, player de vídeos, pausa do carrossel) | `assets/js/main.js` |

Depois de editar `tools/content.py` ou `tools/build.py`, gere as páginas de novo (requer só Python 3):

```sh
python3 tools/build.py
```

Não edite os arquivos `.html` diretamente: eles são sobrescritos pelo script.

## Antes de publicar

- **Endereço do site.** Links canônicos, `hreflang`, `sitemap.xml` e imagens de compartilhamento usam
  `SITE_URL = "https://www.horusgrp.com.br"` (topo de `tools/content.py`). Se o site for publicado em outro
  endereço, altere ali e rode o script.
- **Traduções.** As versões em inglês e espanhol foram traduzidas a partir do texto em português e conferidas
  (nada ficou sem traduzir). Uma revisão por falante nativo é opcional.
- **Imagens de compartilhamento** (`assets/img/og-image-pt.png`, `-en.png`, `-es.png`): aparecem quando o link
  é enviado no WhatsApp, LinkedIn etc. Se a frase principal mudar, as imagens precisam ser refeitas.

## Pendências

| Status | Item | Como resolver |
| :---: | --- | --- |
| ✅ Melhorado | **Logotipos em melhor resolução.** Os logos do site antigo eram pequenos (o do Horus Group tinha 197 × 76 px). Foram ampliados 4× com IA (Real-ESRGAN) e ficam nítidos em telas de alta resolução. Ainda não são vetoriais. | Se a empresa tiver os arquivos originais (SVG, ou PNG com fundo transparente), substituir os arquivos abaixo **mantendo os mesmos nomes** e rodar `python3 tools/build.py` (para atualizar as dimensões nas páginas). |
| ℹ️ Decidido | **Fotos.** Fotos reais da operação não podem ser usadas no momento (NDA). O site usa as fotos de banco de imagens do site antigo, só nas páginas internas. | Se houver fotos liberadas no futuro, substituir os arquivos em `assets/img/fotos/` mantendo os nomes e rodar o script. |
| ℹ️ Decidido | **Contato.** Sem formulário: atendimento por telefone/WhatsApp (+55 11 4858.5773) e e-mail (horus@horusgrp.com.br), com botão flutuante de WhatsApp em todas as páginas. | Número e e-mails ficam no topo de `tools/content.py`. |
| ℹ️ Decidido | **Multimídia.** Vídeos e áudios estão em português; as versões EN/ES avisam isso. | — |

### Arquivos de logotipo

| Arquivo | Onde aparece | Tamanho atual |
| --- | --- | --- |
| `assets/img/logo-horus-group.png` | Cabeçalho e rodapé de todas as páginas, imagens de compartilhamento | 600 × 231 px |
| `assets/img/logo-horus-prevention.jpg` | Início, Quem somos e Horus Prevention | 1000 × 404 px |
| `assets/img/logo-horus-risk.jpg` | Início, Quem somos e Horus Risk | 1000 × 404 px |
| `assets/img/logo-horus-prevention-en.jpg`, `-es.jpg` | Mesmo uso, nas versões em inglês e espanhol (subtítulo traduzido) | 1000 × 404 px |
| `assets/img/logo-horus-risk-en.jpg`, `-es.jpg` | Mesmo uso, nas versões em inglês e espanhol (subtítulo traduzido) | 1000 × 404 px |

> Os subtítulos em inglês e espanhol foram escritos sobre o logo em português com a fonte Ubuntu Italic
> (Light na Prevention, Regular na Risk), a mais próxima da original. Se a marca enviar logos novos,
> é preciso também as versões com subtítulo em inglês e espanhol, com os mesmos nomes.
>
> Se os novos logos vierem em outro formato (por exemplo `.svg`), troque a extensão nas referências de `tools/build.py` e rode `python3 tools/build.py`.
