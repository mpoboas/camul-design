# Plataforma CAMUL · Grupo 3

Plataforma web da unidade curricular **CAMUL** (Conceção e Autoria Multimédia), ISEP, 2026/2027.
Aloja o MOOC **Acolher no Terreno** e o portfólio do grupo (teoria da cor, composição visual e MOOC).

## Páginas

| Ficheiro | Conteúdo |
| --- | --- |
| `index.html` | Início: apresentação, acesso às três áreas, equipa |
| `mooc.html` | 5 módulos com objetivos, aulas (Udemy), quiz de 5 perguntas com feedback, progresso e comentários |
| `portfolio.html` | 11 trabalhos com autores, data, objetivo e princípios; filtros por área e tipo, pesquisa; sistema de cor |
| `composicao.html` | Guia interativo dos princípios de composição visual e avatares D-ID da equipa |
| `faq.html` | 17 perguntas frequentes com pesquisa |
| `privacidade.html`, `obrigado.html`, `404.html` | Privacidade, confirmação de envio e erro |

## Como alterar conteúdos

Os módulos, as perguntas dos quizzes, os trabalhos do portfólio e a FAQ estão em `tools/data.py`.
Depois de editar, gerar as páginas outra vez:

```
python3 tools/gen.py
```

`composicao.html` é editado diretamente.

## Deploy

Site estático, sem passo de build. O Netlify publica a raiz do repositório (`netlify.toml`).
Os formulários de comentários usam Netlify Forms (ativar a deteção de formulários no painel do Netlify).

## Equipa

Miguel Póvoas, Guilherme Melo, Vicente Teixeira, Manuel Sá, Francisco Silveira.
Cada membro criou o seu avatar com o D-ID (`videos/`).
