from pathlib import Path
from html import escape
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)

def text(x, y, value, size=16, color='#c9d1d9', weight=400):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(value)}</text>'

def svg(name, width, height, body):
    content = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
<title id="title">{escape(name.replace('-', ' '))}</title>
<defs><radialGradient id="glow"><stop stop-color="#245ce4" stop-opacity=".38"/><stop offset="1" stop-color="#0d1117" stop-opacity="0"/></radialGradient><linearGradient id="blue"><stop stop-color="#78baff"/><stop offset="1" stop-color="#3764ed"/></linearGradient></defs>
<g font-family="Segoe UI, Arial, sans-serif">{body}</g></svg>'''
    ET.fromstring(content)
    (ASSETS / f'{name}.svg').write_text(content, encoding='utf-8')

svg('banner', 1000, 270,
    '<rect x="1" y="1" width="998" height="268" rx="14" fill="#0d1117" stroke="#30363d"/>'
    '<ellipse cx="820" cy="110" rx="310" ry="235" fill="url(#glow)"/>'
    '<path d="M60 77H146V99H84V121H135V143H84V167H146V189H60Z" fill="#f0f6fc"/>'
    '<path d="M151 111H175V140H206V111H230V189H206V163H175V189H151Z" fill="url(#blue)"/>'
    + text(275, 102, 'Emanuel Henrique', 43, '#f0f6fc', 700)
    + text(277, 141, 'Desenvolvedor frontend', 23, '#79b8ff', 600)
    + '<path d="M277 155H555" stroke="#315ed2"/>'
    + text(277, 187, 'Interfaces web, experiências interativas e integração com APIs.', 17)
    + text(277, 220, 'Ciência da Computação · UTFPR · Brasil', 15, '#8b949e'))

def heading(name, number, title):
    svg(name, 1000, 68, text(4, 42, number + ' /', 15, '#79b8ff', 600)
        + text(76, 43, title, 25, '#f0f6fc', 600)
        + '<path d="M4 63H996" stroke="#21262d"/>'
        + '<path d="M355 35H420" stroke="#3775e8" stroke-width="2"/>')

heading('sobre-titulo', '01', 'Sobre')
heading('atuacao-titulo', '02', 'O que eu faço')
heading('projetos-titulo', '03', 'Projetos em destaque')
heading('tecnologias-titulo', '04', 'Tecnologias')

svg('sobre', 1000, 215,
    '<rect x="1" y="1" width="998" height="213" rx="10" fill="#0d1117" stroke="#21262d"/>'
    + text(27, 38, 'Olá, eu sou o Emanuel.', 18, '#f0f6fc', 600)
    + ''.join(text(27, 76+i*27, line, 16) for i, line in enumerate([
        'Formado em Ciência da Computação pela UTFPR,',
        'desenvolvo interfaces web e conecto experiências',
        'visuais a APIs e bancos de dados. Aqui compartilho',
        'aplicações, estudos e projetos com código documentado.']))
    + '<path d="M615 28V185" stroke="#21262d"/>'
    + ''.join(text(650, 64+i*48, line, 16, '#a9c9f5') for i, line in enumerate([
        '◈  Interfaces e interação', '◈  Integração com APIs', '◈  Testes e documentação'])))

items = [
    ('▣', 'Sites e interfaces web', 'Layouts responsivos, navegação clara', 'e atenção aos detalhes da experiência.'),
    ('◇', 'Aplicações e e-commerce', 'Catálogo, carrinho e integração', 'com serviços e bancos relacionais.'),
    ('≋', 'Experiências interativas', 'Animações, rolagem e profundidade', 'com React, TypeScript e motion.'),
    ('⌘', 'Sistemas e dados', 'Aplicações em Java e estudos de', 'dados e modelos com Python.'),
]
body = '<rect x="1" y="1" width="998" height="235" rx="10" fill="#0d1117" stroke="#21262d"/>'
for i, (icon, title, line1, line2) in enumerate(items):
    x, y = 28+(i%2)*500, 28+(i//2)*112
    body += f'<rect x="{x}" y="{y+8}" width="44" height="44" rx="9" fill="#11203b"/>'
    body += text(x+10, y+38, icon, 24, '#79b8ff') + text(x+62, y+24, title, 18, '#f0f6fc', 600)
    body += text(x+62, y+50, line1, 15, '#8b949e') + text(x+62, y+73, line2, 15, '#8b949e')
svg('atuacao', 1000, 237, body)

projects = [
    ('doceria', 'Aplicação full stack', 'Doceria Divina', ['Loja com catálogo, carrinho e API de pedidos.', 'Backend em ASP.NET Core e banco relacional.', 'Demo do catálogo e sacola disponível online.'], ['JavaScript', 'ASP.NET Core', 'PostgreSQL'], 'LojaDocesFullStack', 'https://doceria-divina-emanuel.vercel.app'),
    ('anatomia', 'Interface interativa', 'Anatomia do Sabor', ['Hambúrguer em nove camadas com animações', 'controladas pela rolagem e pelo mouse.', 'Layout responsivo e testes de navegador.'], ['React', 'TypeScript', 'Framer Motion'], 'anatomia-do-sabor', 'https://anatomia-do-sabor.vercel.app'),
    ('reserva', 'Sistema cliente/servidor', 'Reserva de Salas', ['Comunicação TCP/JSON e interfaces Swing.', 'Permissões e prevenção de conflitos de reserva.', 'Testes automatizados com integração contínua.'], ['Java', 'SQLite', 'JUnit'], 'reserva-salas', None),
    ('aprendizagem', 'Dados e modelos', 'Aprendizagem de máquina', ['Dois estudos de regressão com avaliação', 'de modelos e interpretação dos resultados.', 'Notebooks com execução pelo Google Colab.'], ['Python', 'pandas', 'scikit-learn'], 'aprendizagem-de-maquina', None),
]
for name, category, title, lines, tags, repo, demo in projects:
    body = '<rect x="1" y="1" width="478" height="238" rx="10" fill="#0d1117" stroke="#303b50"/><path d="M15 2H465" stroke="#3973e9"/>'
    body += text(24, 34, category, 13, '#79b8ff', 600) + text(24, 72, title, 25, '#f0f6fc', 700)
    body += ''.join(text(24, 107+i*24, line, 15) for i, line in enumerate(lines))
    x = 24
    for tag in tags:
        width = len(tag)*7+22
        body += f'<rect x="{x}" y="185" width="{width}" height="26" rx="6" fill="#161f2e"/>' + text(x+11, 203, tag, 12, '#b5cdf2')
        x += width+8
    svg(name, 480, 240, body)

svg('tecnologias', 1000, 150,
    '<rect x="1" y="1" width="998" height="148" rx="10" fill="#0d1117" stroke="#21262d"/>'
    + text(26, 40, 'Interface', 16, '#79b8ff', 600) + text(180, 40, 'HTML · CSS · JavaScript · React · TypeScript · Tailwind CSS', 16)
    + text(26, 80, 'Backend e dados', 16, '#79b8ff', 600) + text(180, 80, 'ASP.NET Core · Node.js · Java · PostgreSQL · MySQL · Python', 16)
    + text(26, 120, 'Ferramentas', 16, '#79b8ff', 600) + text(180, 120, 'Git · Docker · GitHub Actions · Playwright · JUnit · Jupyter', 16))

linkedin = 'https://www.linkedin.com/in/emanuel-henrique-de-macedo-3b5881425/'
def button(name, label, width):
    svg(name, width, 34, f'<rect x="1" y="1" width="{width-2}" height="32" rx="5" fill="#18366c" stroke="#315bad"/>' + text(14, 22, label, 13, '#f0f6fc', 600))
button('portfolio-botao', '◈  Ver projeto', 130)
button('linkedin-botao', 'in  LinkedIn', 112)
button('projetos-botao', '⌘  Projetos', 111)

svg('banner-mobile', 480, 240,
    '<rect x="1" y="1" width="478" height="238" rx="12" fill="#0d1117" stroke="#30363d"/>'
    '<ellipse cx="400" cy="60" rx="260" ry="210" fill="url(#glow)"/>'
    + text(24, 53, 'EH', 32, '#79b8ff', 700)
    + text(24, 105, 'Emanuel Henrique', 36, '#f0f6fc', 700)
    + text(24, 148, 'Desenvolvedor frontend', 24, '#79b8ff', 600)
    + text(24, 198, 'Ciência da Computação · UTFPR · Brasil', 18))

readme = f'''<!-- Conteúdo em texto para leitura adaptável; identidade visual em SVG local. -->
<picture>
  <source media="(max-width: 600px)" srcset="assets/banner-mobile.svg" />
  <img src="assets/banner.svg" width="100%" alt="Emanuel Henrique — Desenvolvedor frontend. Ciência da Computação pela UTFPR." />
</picture>

<p align="center">
  <a href="https://doceria-divina-emanuel.vercel.app"><img src="assets/portfolio-botao.svg" alt="Ver projeto: demonstração da Doceria Divina" height="34" /></a>
  <a href="{linkedin}"><img src="assets/linkedin-botao.svg" alt="Contato pelo LinkedIn" height="34" /></a>
  <a href="https://github.com/emanuelHenrique-br?tab=repositories"><img src="assets/projetos-botao.svg" alt="Explorar repositórios" height="34" /></a>
</p>

## Sobre

**Desenvolvo interfaces web que conectam experiência visual, APIs e dados.**

Olá, eu sou o **Emanuel**. Formado em **Ciência da Computação pela UTFPR**, desenvolvo interfaces web e integro APIs e bancos de dados. Compartilho aplicações, estudos e projetos com testes e documentação.

## O que eu faço

- **Sites e interfaces web:** layouts responsivos, navegação clara e atenção aos detalhes.
- **Aplicações e e-commerce:** catálogo, carrinho e integração com serviços e bancos relacionais.
- **Experiências interativas:** animações, rolagem e profundidade com React e TypeScript.
- **Sistemas e dados:** aplicações em Java e estudos de dados e modelos com Python.

## Projetos em destaque

### Doceria Divina

<a href="https://doceria-divina-emanuel.vercel.app"><img src="https://raw.githubusercontent.com/emanuelHenrique-br/LojaDocesFullStack/main/docs/preview-desktop.png" width="100%" alt="Catálogo da Doceria Divina, com produtos e filtros" /></a>

Loja com catálogo, carrinho e API de pedidos. Backend em ASP.NET Core e PostgreSQL.

**Decisão técnica:** os preços dos pedidos são calculados no servidor a partir dos produtos cadastrados.

**JavaScript · ASP.NET Core · PostgreSQL · Docker**

[Ver projeto](https://doceria-divina-emanuel.vercel.app) · [Código e documentação](https://github.com/emanuelHenrique-br/LojaDocesFullStack)

### Anatomia do Sabor

<a href="https://anatomia-do-sabor.vercel.app"><picture>
  <source media="(max-width: 600px)" srcset="assets/anatomia-demo-mobile.webp" />
  <img src="assets/anatomia-demo-hq.webp" width="100%" alt="Demonstração animada: hambúrguer se desmontando e remontando pela rolagem" />
</picture></a>

Experiência de um hambúrguer em nove camadas, com animações controladas pela rolagem e pelo mouse. Layout responsivo e testes de navegador.

**Decisão técnica:** o progresso da rolagem controla as camadas, com resposta própria para cada ingrediente.

[Ver imagem estática](https://github.com/emanuelHenrique-br/anatomia-do-sabor/blob/main/docs/exploded.png) · [Assistir ao vídeo com controles](https://github.com/emanuelHenrique-br/anatomia-do-sabor/blob/main/docs/demo.webm)

**React · TypeScript · Framer Motion · Playwright**

[Ver projeto](https://anatomia-do-sabor.vercel.app) · [Código e documentação](https://github.com/emanuelHenrique-br/anatomia-do-sabor)

### AgroDash BR

<a href="https://agrodash-br.vercel.app"><img src="https://raw.githubusercontent.com/emanuelHenrique-br/agrodash-br/main/docs/desktop.png" width="100%" alt="AgroDash BR com indicadores de câmbio, juros e gráficos" /></a>

Painel de câmbio e indicadores com fontes identificadas, gráficos, alertas e calculadora de cenários.

**Decisão técnica:** uma falha de consulta preserva a última cotação válida, sua referência e um aviso de falha.

[Ver projeto](https://agrodash-br.vercel.app) · [Código e documentação](https://github.com/emanuelHenrique-br/agrodash-br)

### Reserva de Salas

<a href="https://github.com/emanuelHenrique-br/reserva-salas"><img src="https://raw.githubusercontent.com/emanuelHenrique-br/reserva-salas/main/docs/imagens/cliente.png" width="100%" alt="Interface do cliente Reserva de Salas, com consulta de salas e agenda" /></a>

Cliente e servidor com comunicação TCP/JSON, interfaces Swing, permissões e prevenção de conflitos de reserva. Testes automatizados com integração contínua.

**Decisão técnica:** permissões e prevenção de conflitos são aplicadas no servidor.

**Java · Swing · SQLite · Maven · JUnit**

[Código e documentação](https://github.com/emanuelHenrique-br/reserva-salas)

## Tecnologias

- **Interface:** HTML, CSS, JavaScript, React, TypeScript e Tailwind CSS.
- **Backend e dados:** ASP.NET Core, Node.js, Java, PostgreSQL, MySQL e Python.
- **Ferramentas:** Git, Docker, GitHub Actions, Playwright, JUnit e Jupyter.

## Outros estudos

[Aprendizagem de máquina](https://github.com/emanuelHenrique-br/aprendizagem-de-maquina) · [Consulta de produtos](https://github.com/emanuelHenrique-br/desafioProdutos) · [Two Sum com TDD](https://github.com/emanuelHenrique-br/Two-Sum) · [Fundamentos de computação](https://github.com/emanuelHenrique-br/projetos)

Os repositórios incluem instruções de execução e os limites de cada implementação. A demo da Doceria Divina permite explorar catálogo e sacola, sem envio de pedidos.

<p align="center"><a href="{linkedin}">Vamos conversar pelo LinkedIn</a></p>
'''
(ROOT / 'README.md').write_text(readme, encoding='utf-8')
for source in re.findall(r'src="([^"]+)"', readme):
    assert source.startswith('https://') or (ROOT / source).is_file(), source

# Prévia local; o GitHub aplica sua própria tipografia e espaçamento ao HTML.
import markdown
body = markdown.markdown(readme, extensions=['extra'])
body = re.sub(r'\*\*\[([^]]+)\]\(([^)]+)\)\*\*', r'<a href="\2">\1</a>', body)
body = re.sub(r'\[([^]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', body)
(ROOT / 'preview.html').write_text('''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prévia · Emanuel Henrique</title><style>body{margin:0;background:#0d1117;color:#c9d1d9;font:16px/1.6 "Segoe UI",sans-serif}main{max-width:1000px;margin:36px auto;padding:28px;border:1px solid #30363d;border-radius:6px}img{max-width:100%;height:auto}a{color:#79b8ff}table{width:100%;border-collapse:separate;border-spacing:8px}td{border:1px solid #21262d;border-radius:10px;padding:6px 6px 12px}td>a:not(:first-child){margin-left:10px}p{margin:20px 0}@media(max-width:600px){main{margin:0;padding:12px}table{border-spacing:3px}td{padding:3px;font-size:11px}}</style><main>''' + body + '</main></html>', encoding='utf-8')
print(f'Gerados {len(list(ASSETS.glob("*.svg")))} SVGs, README.md e preview.html.')
