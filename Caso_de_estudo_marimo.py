# /// script
# dependencies = [
#     "marimo",
#     "numpy",
#     "matplotlib",
#     "scikit-fem",
# ]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(
    app_title="MEFAMM - Aula FEM",
    layout_file="layouts/Caso_de_estudo_marimo.slides.json",
    css_file="./layouts/custom.css",
    auto_download=["html"],
)


@app.cell(hide_code=True)
def _():
    import marimo as mo

    import uuid as _uuid
    import markdown as _markdown


    def _inline(texto):
        html = _markdown.markdown(texto).strip()
        return html.removeprefix("<p>").removesuffix("</p>")


    class _Notas:
        """Coletor de notas de rodapé de UM slide."""
        def __init__(self, nome=None):
            self.itens = []
            self.uid = nome or _uuid.uuid4().hex[:6]

        def __call__(self, texto):
            self.itens.append(texto)
            i = len(self.itens)
            return (
                f'<sup class="fn"><a id="fnref-{self.uid}-{i}" '
                f'href="#fn-{self.uid}-{i}">{i}</a></sup>'
            )

        def rodape(self):
            if not self.itens:
                return mo.Html("")
            linhas = "<br>".join(
                f'<span id="fn-{self.uid}-{i}">{i}. {_inline(t)} '
                f'<a class="fn-back" href="#fnref-{self.uid}-{i}" '
                f'title="Voltar ao texto">↩</a></span>'
                for i, t in enumerate(self.itens, 1)
            )
            return mo.Html(f'<div class="rodape">{linhas}</div>')


    def notas(nome=None):
        return _Notas(nome)

    nt = notas()
    return mo, nt


@app.cell
def _(mo):
    import uuid as _uuid


    # --- Cabeçalhos por parte da aula: (faixa, régua/barra vertical) ---
    INTRO   = ("#2fcbff", "#2374ff")   # 1.x  Introdução: "O caminho das pedras", 1.1 ACC, 1.2 Objetivos, 1.3 Contextualização
    DEV     = ("#e9ffd7", "#34aa66")   # 2.x  Desenvolvimento: 2.1 a 2.4 (revisão, propriedades, ensaios, mecanismos de falha)
    PERS    = ("#ffeb93", "#9acd31")   # 3.1  Personalidade da aula (Robert Hooke)
    SINTESE = ("#ee79e8", "#7f27e0")   # 3.2  Síntese da aula
    REFS    = ("#d9d9d9", "#737373")   # 3.4  Referências bibliográficas & Tema dos slides
    # 3.3  Sinopse da próxima aula: não vi a cor desse slide, falta definir

    # --- Caixas de conteúdo: (fundo, borda) ---
    CAIXA_LARANJA = ("#fff0c5", "#ffc000")
    CAIXA_VERDE   = ("#deeed4", "#65a33e")
    CAIXA_VERMELHA = ("#fdb6a9", "#ff0000")
    CAIXA_AZUL    = ("#d5dff1", "#7f27e0")
    CAIXA_LIMA    = ("#f4ffb7", "#f7f200")
    # A caixa cinza/preta do 4º objetivo (1.2) não foi amostrada

    def secao(numero, titulo, icone="", cor="#ecffdc", regua="#34aa66", embaixo=False):
        """Cabeçalho de slide.
        icone : qualquer glifo (cole o caractere ou use "\\uf1da")
        cor   : cor da faixa (qualquer cor CSS)
        regua : cor da régua inferior e da barra vertical do slide
        """
        uid = _uuid.uuid4().hex[:6]
        cls = f"sh sh-{uid}" + (" rodape" if embaixo else "")
        barra = "" if embaixo else (
            f'[data-testid="slide-scroll-container"] > div:has(.sh-{uid}) '
            f'{{ border-left: 12px solid {regua}; }}'
        )
        return mo.Html(
            f"<style>.sh-{uid} {{ --bg: {cor}; --rule: {regua}; }} {barra}</style>"
            f'<div class="{cls}" role="heading" aria-level="2">'
            f'<span class="sh-ico">{icone}</span><span>{numero} {titulo}</span></div>'
        )


    def slide(cab, *partes, embaixo=False):
        return mo.vstack([*partes, cab] if embaixo else [cab, *partes])

    return INTRO, secao, slide


@app.cell
def _(mo):
    from pathlib import Path

    def _logo(nome):
        p = mo.notebook_dir() / "layouts" / "logos" / nome

        return mo.image(src=p).text if p.exists() else ""

    def capa(
        aula,
        titulo,
        data,
        disciplina="CEM-184 Métodos dos Elementos Finitos Aplicados à Mecanica dos Materiais",
        autor="Prof. Dr. Murilo Henrique Moreira",
    ):
        return mo.Html(f"""
        <div class="capa">
          <div class="logo-esq">{_logo("Logo_UFSCar.png")}</div>
          <div class="cab">Universidade Federal de São Carlos (UFSCar)<br>
            Programa de Pós-Graduação em Ciência e Engenharia de Materiais (PPGCEM)<br>{disciplina}</div>
          <div class="logo-dir">{_logo("Logo_PPGCEM.png")}</div>
          <div class="regua r1"></div>
          <div class="titulo"><span>Aula {aula}: <em>{titulo}</em></span></div>
          <div class="regua r2"></div>
          <div class="autor">{autor}</div>
          <div class="data">{data}</div>
        </div>""")

    capa("Final", "Fundamentos dos Elementos Finitos", "02/2026")


@app.cell(hide_code=True)
def _(mo):
    mo.md(rf"""
    # **👋 Bem-vind@!**

    Esses slides **não são normais...** 🪄
    """)


@app.cell
def _(mo):
    mo.md(rf"""
    Eles são feitos a partir de um **[ marimo notebook](https://docs.marimo.io)**.
    Nele, podemos ** rodar Python**, ** visualizar gráficos**, ** escrever textos** e **󰿈 equações matemáticas**, tudo em um único ** documento interativo**.
    """)


@app.cell
def _(mo):
    mo.md(rf"""
    A ideia desse documento é apresentar os **fundamentos** do **método dos elementos finitos** a partir da perspectiva da **mecânica dos sólidos**. Nessa aula **<u>não vamos nos aprofundar no Python</u>**, mas logicamente, podemos acessar e rodar alguns códigos durante a aula.
    """)


@app.cell
def _(mo):
    mo.md(rf"""
    Existem várias formas de abordar o método dos elementos finitos (como o _cálculo variacional_ ou o _princípio dos trabalhos virtuais_), mas nesta _aula_, vamos focar em uma abordagem **prática**, utilizando exemplos simples para ilustrar os conceitos **fundamentais**.
    """)


@app.cell
def _(mo):
    mo.md(rf"""
    A ideia é olhar um pouco para o que acontece por _trás da cortina_ do **ABAQUS**, para entender como ele resolve os problemas matemáticos e melhorar a nossa compreensão do método dos elementos finitos.
    """)


@app.cell
def _(mo, nt):
    mo.md(rf"""
    Esse documento serve tanto como _guia de aula_ como _material de estudo_ e _referência_, para qualquer **dúvida** ou **sugestão** **[clique aqui!](https://github.com/MuriloHMoreira/MEFAMM-Aula-FEM/issues){nt("Esse link aponta para uma página que cria um novo _issue_ no repositório onde esse material está salvo. Pense que é um fórum, onde cada _issue_ é um novo tema.")}**

    **Boa aula/leitura e bons estudos!**
    """)


@app.cell
def _(nt):
    nt.rodape()


@app.cell
def _():
    from skfem import Basis, BilinearForm, ElementLineP1, LinearForm, MeshLine, asm, condense, solve  # Elementos finitos
    from matplotlib import pyplot as plt  # Gráficos
    import numpy as np  # Cálculos numéricos

    return (
        Basis,
        BilinearForm,
        ElementLineP1,
        LinearForm,
        MeshLine,
        asm,
        condense,
        np,
        plt,
        solve,
    )


@app.cell
def _(INTRO, secao):
    h1 = secao("1.1", "A aproximação de funções pelo método dos elementos finitos", "󰾞", *INTRO)
    return (h1,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 1. Introdução ao método dos elementos finitos
    """)


@app.cell
def _(h1, mo, slide):
    mo.vstack([slide(h1),
               mo.md(r"""
    O método dos elementos finitos divide o domínio em um conjunto de **elementos**, que juntos formam a malha.
    """)])


@app.cell
def _(mo, np, plt):


    # Plot de um elemento triangular e um elemento de linha para comparação mostrando nós e elementos

    _fig, _axs = plt.subplots(1, 2, figsize=(10, 4))

    # Elemento triangular
    triangular = np.array([[0, 0], [1, 0], [0, 1]])
    _axs[0].fill(triangular[:, 0], triangular[:, 1], facecolor='dodgerblue', edgecolor='k', zorder=2)
    _closed = np.vstack([triangular, triangular[0]])          # repete o primeiro ponto
    _axs[0].plot(_closed[:, 0], _closed[:, 1], '-', color='k', lw=1)
    _axs[0].plot(triangular[:, 0], triangular[:, 1], 'o', color='orangered', markersize=8)
    for _i, (_x, _y) in enumerate(triangular):
        _axs[0].text(_x, _y + 0.05, f'Nó {_i}', ha='center', color='orangered')
    _axs[0].set_title('Elemento Triangular (2D)')
    _axs[0].set_xlim(-0.2, 1.2)
    _axs[0].set_ylim(-0.2, 1.2)
    _axs[0].set_xlabel('x')
    _axs[0].set_ylabel('y')

    # Elemento de linha
    line = np.array([[0, 0], [1, 0]])
    _axs[1].plot(line[:, 0], line[:, 1], '-', color='k', lw=2, markersize=8)
    _axs[1].plot(line[:, 0], line[:, 1], 'o', color='orangered', lw=2, markersize=8)
    for _i, (_x, _y) in enumerate(line):
        _axs[1].text(_x, _y + 0.05, f'Nó {_i}', ha='center', color='orangered')
    _axs[1].set_title('Elemento de Linha (1D)')
    _axs[1].set_xlim(-0.2, 1.2)
    _axs[1].set_ylim(-0.2, 0.2)
    _axs[1].set_xlabel('x')
    for _ax in _axs:
        _ax.set_aspect('equal')
        _ax.grid(ls=':', zorder=0)


    mo.vstack([
        mo.md(r"""
              Cada **elemento** é delimitado por **nós** em seus **vértices**:
              """),
        mo.center(_fig),
    ])

    return


@app.cell
def _(mo):
    mo.md(r"""
    O nó é o ponto de conexão entre os elementos vizinhos. Veremos também que os **nós são cruciais** para o funcionamento do método dos elementos finitos.
    """)


@app.cell
def _(h1, mo, slide):
    mo.vstack(
        [
            slide(h1),
            mo.md(r"""
                O método dos elementos finitos é uma metodologia de <b><u>aproximação</u></b>.
                """),
        ]
    )


@app.cell
def _(mo):
    mo.md(r"""
    O FEM aproxima uma função desconhecida (por exemplo a função de deslocamentos, $u$) por uma combinação de **funções mais  simples**, chamadas _funções de forma_ ou _funções base_.
    """)


@app.cell
def _(mo):
    mo.md(r"""
    Para uma malha com $N$ nós, a aproximação é contínua e linear por partes:

    $$
    u(x) \approx u_h(x) = \sum_{i=0}^{N-1} u_i \phi_i(x) \tag{1}
    $$
    """)


@app.cell
def _(mo):
    mo.md(r"""
    Os coeficientes $u_i$ são os valores nodais, isto é, os valores da função na posição do nó $i$, ou seja em $x = x_i$
    """)


@app.cell
def _(mo):
    mo.md(r"""
    Já $\phi_i$ representa as **funções de forma**, elas são as funções mais simples que simplificam a representação da função real $u(x)$.
    """)


@app.cell
def _(mo):
    mo.md(r"""
    <br>
    <br>
    <br>
    <br>
    **Nota:** Nós usaremos índices iniciados em zero, _como no Python_; no **Abaqus e em seus manuais**, os nós e os elementos são numerados a partir de 1.
    """)


@app.cell(hide_code=True)
def _(h1, mo, slide):
    mo.vstack([slide(h1), 
              mo.md(r"""
    Antes de continuar com a aproximação, vamos ver uma malha de elementos finitos simples, composta por **5 elementos lineares** e **6 nós**:
              """)])


@app.cell
def _(mo):
    n_malha_interativa = mo.ui.slider(
        start=1,
        stop=10,
        step=1,
        value=5,
        show_value=True,
        label="Número de elementos: ",
    )
    return (n_malha_interativa,)


@app.cell
def _(h1, mo, n_malha_interativa, np, plt, slide):
    _n = n_malha_interativa.value
    _nos = np.linspace(0, 5, _n + 1)
    _fig, _ax = plt.subplots(figsize=(9, 2.5), dpi=100)
    for _i in range(_n):
        _ax.plot(_nos[_i:_i + 2], [0, 0], color=f'C{_i}', lw=3)
        _ax.text((_nos[_i] + _nos[_i + 1]) / 2, 0.04, "E"+str(_i),
                 ha='center', color=f'C{_i}')
    _ax.plot(_nos, np.zeros_like(_nos), 'o', color='orangered', ms=8, zorder=10)
    for _i, _no in enumerate(_nos):
        _ax.text(_no, -0.06, "Nó " + str(_i), ha='center', color='orangered')
    _ax.set(xlabel='$x$', yticks=[], ylim=(-0.15, 0.15))
    _ax.grid(ls=':')
    _fig.tight_layout()
    mo.vstack([slide(h1),
        mo.md("Antes de continuar com a aproximação, vamos ver a malha representada abaixo, ela possui **5 elementos de linha** e **6 nós**."),
        mo.md("Os números em vermelho identificam os nós; os demais, os elementos."),
        mo.center(mo.mpl.interactive(_fig)),
        mo.md("Observe que para esse caso, temos sempre 1 nó a mais que o número de elementos, ou seja, para **n** elementos, temos **n+1** nós."),
        mo.md("Veja como isso muda conforme alteramos o número de elementos:"),
        mo.center(n_malha_interativa),
    ])


@app.cell(hide_code=True)
def _(h1, mo, slide):
    mo.vstack(
        [
            slide(h1),
            mo.md(r"""
                     Vamos agora considerar o elemento de **linha** (por ser unidimensional) **linear**:
                     """),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    no_chapeu = mo.ui.slider(
        start=0, stop=5, step=1, value=3, show_value=True, label="Nó selecionado: "
    )
    return (no_chapeu,)


@app.cell
def _(mo):
    mo.md(r"""
    $$
    \phi_i(x) =
    \begin{cases}
    \dfrac{x-x_{i-1}}{x_i-x_{i-1}}, & x \in [x_{i-1},x_i],\\
    \dfrac{x_{i+1}-x}{x_{i+1}-x_i}, & x \in [x_i,x_{i+1}],\\
    0, & \text{caso contrário}.
    \end{cases} \tag{2}
    $$
    """)


@app.cell
def _(mo, no_chapeu, np, plt):
    def phi_i(i, x, nos):
            '''
            Função de forma do elemento de linha linear (função chapéu).

            Parâmetros
            ----------
            i : int
                Índice do nó (0, 1, ..., N-1) relativo à função de forma avaliada.
            x : array_like
                Ponto(s) onde a função de forma será avaliada.
            nos : array_like
                Coordenadas dos nós da malha: nos[0] é o primeiro nó.

            Retorna
            -------
            phi_val : ndarray
                Valor(es) da função de forma no(s) ponto(s) x.
            '''
            N = len(nos)
            if not 0 <= i < N:
                raise ValueError(f'Índice de nó inválido: i = {i}. Use 0 <= i <= {N - 1}.')

            x = np.asarray(x, dtype=float)
            phi_val = np.zeros_like(x)                 # caso contrário: 0
            x_i = nos[i]                               # x_i

            if i > 0:                                  # o primeiro nó não tem lado esquerdo
                x_i_menos_1 = nos[i - 1]               # x_{i-1}
                lado_esq = (x >= x_i_menos_1) & (x <= x_i)       # se x ∈ [x_{i-1}, x_i]
                phi_val[lado_esq] = (x[lado_esq] - x_i_menos_1) / (x_i - x_i_menos_1)

            if i < N - 1:                              # o último nó não tem lado direito
                x_i_mais_1 = nos[i + 1]                # x_{i+1}
                lado_dir = (x >= x_i) & (x <= x_i_mais_1)        # se x ∈ [x_i, x_{i+1}]
                phi_val[lado_dir] = (x_i_mais_1 - x[lado_dir]) / (x_i_mais_1 - x_i)

            return phi_val

    nos = [0, 1, 2, 3, 4, 5]  # Define os nós do elemento
    malha = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]  # Define a malha de elementos finitos
    x = np.linspace(0, 5, 101)  # Cria um array de 101 pontos entre 0 e 5

    _i = no_chapeu.value
    _fig, _ax = plt.subplots(figsize=(7.75, 2.75))
    for _j in range(len(nos)):
        _ax.plot(x, phi_i(_j, x, nos), color='lightgray', lw=1)
    _ax.plot(x, phi_i(_i, x, nos), color='C0', lw=3, label=fr'$\phi_{_i}$')
    _ax.plot(nos, phi_i(_i, np.array(nos), nos), 'o', color='orangered', zorder=5)
    _ax.set(xlabel='$x$', ylabel=fr'$\phi_{_i}(x)$', ylim=(-0.1, 1.15))
    _ax.set_xticks(nos)

    # Adicionar label no elemento anterior e posterio ao nó selectionado

    if _i > 0:
        _ax.add_patch(plt.Rectangle((nos[_i] - 1, -0.1), 1, 1.25, color='dodgerblue', alpha=0.3))
        _ax.annotate(f'Elemento {_i-1}', xy=(0.5*(nos[_i-1]+nos[_i]), 1.03), ha='center', color='k')

    if _i < len(nos) - 1:
        _ax.add_patch(plt.Rectangle((nos[_i], -0.1), 1, 1.25, color='dodgerblue', alpha=0.3))
        _ax.annotate(f'Elemento {_i}', xy=(0.5*(nos[_i]+nos[_i+1]), 1.03), ha='center', color='k')
    

    _ax.grid(ls=':')
    _ax.legend()
    _fig.tight_layout()
    _valores = ", ".join(
        rf"$\phi_{_i}(x_{{{_j}}})={_valor:.0f}$"
        for _j, _valor in enumerate(phi_i(_i, np.array(nos), nos))
    )
    mo.vstack([
        mo.md("Cada nó tem uma função de forma associada a ele, e seu valor só é diferente de zero nos seus elementos vizinhos:"),
        mo.center(no_chapeu),
        mo.hstack([mo.mpl.interactive(_fig), mo.md(_valores)]),
    ])
    return nos, phi_i, x


@app.cell
def _(mo):
    mo.md(r"""
    Cada função de forma linear tem suporte local: ela é diferente de zero apenas nos elementos adjacentes ao nó. Para um nó interior:

    Nos extremos existe apenas o ramo correspondente ao elemento adjacente. Essas funções são chamadas de **funções chapéu** e satisfazem a propriedade nodal:

    $$
    \phi_i(x_j) = \begin{cases}1, & i=j,\\ 0, & i\ne j.\end{cases} \tag{3}
    $$

    O elemento é de **linha**, por ser unidimensional, e **linear**, porque suas funções de forma são polinômios de primeiro grau em cada elemento.
    """)


@app.cell(hide_code=True)
def _(h1, mo, slide):
    mo.vstack([slide(h1), mo.md(r"""
    Agora vamos usar as funções de forma para aproximar a função $f(x) = 3 \ x$.
    """)])


@app.cell
def _(plt, x):
    def f(x):
        '''
        Função a ser aproximada.

        Parâmetros
        ----------
        x : array_like
            Ponto(s) onde a função será avaliada.

        Retorna
        -------
        f_val : ndarray
            Valor(es) da função no(s) ponto(s) x.
        '''
        return 3 * x



    plt.figure()
    plt.plot(x, f(x), c='black', lw=2, label='f(x) = 3x')  # Plota a função f(x)
    plt.ylabel(r'$f(x)$')  # Define o rótulo do eixo y
    plt.xlabel(r'$x$')  # Define o rótulo do eixo x
    plt.grid(ls=':')
    plt.gcf()  # Exibe o gráfico
    return (f,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Vamos começar olhando apenas para o primeiro elemento, definido entre os nós 0 e 1.

    A função de forma do nó 0 é $\phi_0$ e a função de forma do nó 1 é $\phi_1$.
    """)


@app.cell
def _(f, nos, phi_i, plt, x):
    plt.figure()
    plt.plot(x, f(x), c='black', lw=2, label='f(x) = 3x')  # Plota a função f(x)
    plt.plot(x, phi_i(0, x, nos), c='C0', lw=2, label='$\\phi_0(x)$')
    plt.plot(x, phi_i(1, x, nos), c='C1', lw=2, label='$\\phi_1(x)$')

    plt.ylabel(r'$f(x)$')  # Define o rótulo do eixo y
    plt.xlabel(r'$x$')  # Define o rótulo do eixo x
    plt.grid(ls=':')
    plt.legend()
    plt.gcf()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Será que conseguimos alguma combinação linear dessas funções de forma que se aproxime da função $f(x) = 3 \ x$?

    $$
    f(x) \approx f_h(x) = a_0 \phi_0(x) + a_1 \phi_1(x) \tag{4}
    $$
    """)


@app.cell
def _(phi_i):
    def f_h_local(x, a_0, a_1, nos):
        '''
        Aproximação da função f(x) usando funções de forma.

        Parâmetros
        ----------
        x : array_like
            Ponto(s) onde a aproximação será avaliada.
        a_0 : float
            Coeficiente associado à função de forma φ₀(x).
        a_1 : float
            Coeficiente associado à função de forma φ₁(x).

        nos : array_like
            Coordenadas dos nós da malha.

        Retorna
        -------
        f_h_val : ndarray
            Valor(es) da aproximação no(s) ponto(s) x.
        '''
        return a_0 * phi_i(0, x, nos) + a_1 * phi_i(1, x, nos)

    return (f_h_local,)


@app.cell(hide_code=True)
def _(mo):
    a_0_interativo = mo.ui.slider(
        start=-1, stop=5, step=0.1, value=1, show_value=True, label="Coeficiente a₀"
    )
    a_1_interativo = mo.ui.slider(
        start=-1, stop=5, step=0.1, value=1, show_value=True, label="Coeficiente a₁"
    )
    return a_0_interativo, a_1_interativo


@app.cell(hide_code=True)
def _(a_0_interativo, a_1_interativo, f, f_h_local, mo, nos, np, plt):
    _a_0 = a_0_interativo.value
    _a_1 = a_1_interativo.value
    _x = np.linspace(nos[0], nos[-1], 101)
    _aproximacao = f_h_local(_x, _a_0, _a_1, nos)
    # A diferença é linear no elemento; seu valor absoluto é máximo em uma extremidade.
    _extremos = np.array([nos[0], nos[-1]])
    _erro_maximo = np.max(np.abs(f(_extremos) - f_h_local(_extremos, _a_0, _a_1, nos)))
    _acertou_0 = np.isclose(_a_0, f(nos[0]), rtol=0, atol=1e-9)
    _acertou_1 = np.isclose(_a_1, f(nos[1]), rtol=0, atol=1e-9)
    _valor_0 = f"$a_0 = {_a_0:.1f}$"
    _valor_1 = f"$a_1 = {_a_1:.1f}$"
    if _acertou_0:
        _valor_0 = f"**{_valor_0}**"
    if _acertou_1:
        _valor_1 = f"**{_valor_1}**"

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_x, f(_x), color='black', lw=2, label='$f(x) = 3x$')
    _ax.plot(_x, _aproximacao, color='darkorange', lw=2, ls='--', label='$f_h(x)$')
    _ax.set(xlabel='$x$', ylabel='$f(x)$', title='Primeiro elemento: nós 0 e 1')
    _ax.grid(ls=':')
    _ax.legend()
    _fig.tight_layout()
    _mensagem = "**BINGO! Bateu em cima!**" if _acertou_0 and _acertou_1 else ""
    mo.vstack([
        mo.md("**Experimente:** ajuste os coeficientes para aproximar $f(x)=3x$ "
              "no primeiro elemento. O valor correto de cada coeficiente fica em negrito."),
        a_0_interativo,
        a_1_interativo,
        mo.md(f"{_valor_0} &nbsp; | &nbsp; {_valor_1}  \n"
              f"Erro absoluto máximo no elemento: **{_erro_maximo:.3f}**  \n{_mensagem}"),
        mo.mpl.interactive(_fig),
    ])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Vamos tentar uma soma simples das funções de forma, ou seja com os coeficientes $a_0 = 1$ e $a_1 = 1$.

    $$
    f_h(x) = 1 \ \phi_0(x) + 1 \ \phi_1(x) \tag{5}
    $$
    """)


@app.cell
def _(f, f_h_local, nos, phi_i, plt, x):
    plt.figure()
    plt.plot(x, f(x), c='black', lw=2, label='f(x) = 3x')  # Plota a função f(x)
    plt.plot(x, phi_i(0, x, nos), c='C0', lw=2, label='$\\phi_0(x)$')
    plt.plot(x, phi_i(1, x, nos), c='C1', lw=2, label='$\\phi_1(x)$')

    _a_0 = 1  # Coeficiente associado à função de forma φ₀(x)
    _a_1 = 1  # Coeficiente associado à função de forma φ₁(x)
    plt.plot(x, f_h_local(x, _a_0, _a_1, nos), c='goldenrod', lw=2, ls='--', label='$f_h(x)$')

    plt.ylabel(r'$f(x)$')  # Define o rótulo do eixo y
    plt.xlabel(r'$x$')  # Define o rótulo do eixo x
    plt.grid(ls=':')
    plt.legend()
    plt.gcf()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Nessa aproximação, apenas um ponto da função de aproximação coincide com a função original, que é o ponto $x = 0,33$.

    Vamos tentar usar agora como coeficiente os valores da função original nos nós 0 e 1, ou seja $a_0 = f(0) = 0$ e $a_1 = f(1) = 3$.

    $$
    f_h(x) = 0 \ \phi_0(x) + 3 \ \phi_1(x) \tag{6}
    $$
    """)


@app.cell
def _(f, f_h_local, nos, phi_i, plt, x):
    plt.figure()
    plt.plot(x, f(x), c='black', lw=2, label='f(x) = 3x')  # Plota a função f(x)
    plt.plot(x, phi_i(0, x, nos), c='C0', lw=2, label='$\\phi_0(x)$')
    plt.plot(x, phi_i(1, x, nos), c='C1', lw=2, label='$\\phi_1(x)$')

    _a_0 = f(nos[0])  # Coeficiente associado à função de forma φ₀(x)
    _a_1 = f(nos[1])  # Coeficiente associado à função de forma φ₁(x)
    plt.plot(x, f_h_local(x, _a_0, _a_1, nos), c='goldenrod', lw=2, ls='--', label='$f_h(x)$')


    plt.ylabel(r'$f(x)$')  # Define o rótulo do eixo y
    plt.xlabel(r'$x$')  # Define o rótulo do eixo x
    plt.grid(ls=':')
    plt.legend()
    plt.gcf()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **BINGO!**

    **Bateu em cima!**

    Vamos tentar agora com todos os 5 elementos da malha!
    """)


@app.cell
def _(f, nos, phi_i, plt, x):
    def f_h(x, a_s, nos):
        '''
        Aproximação da função f(x) usando funções de forma.

        Parâmetros
        ----------
        x : array_like
            Ponto(s) onde a aproximação será avaliada.
        a_s : array_like
            Coeficientes associados às funções de forma de todos os nós.
        nos : array_like
            Coordenadas dos nós da malha.

        Retorna
        -------
        f_h_val : ndarray
            Valor(es) da aproximação no(s) ponto(s) x.
        '''

        for i, a_i in enumerate(a_s):
            if i == 0:
                f_h_val = a_i * phi_i(i, x, nos)
            else:
                f_h_val += a_i * phi_i(i, x, nos)

        return f_h_val

    plt.figure()
    plt.plot(x, f(x), c='black', lw=2, label='f(x) = 3x')  # Plota a função f(x)
    plt.plot(x, phi_i(0, x, nos), c='C0', lw=2, label='$\\phi_0(x)$')
    plt.plot(x, phi_i(1, x, nos), c='C1', lw=2, label='$\\phi_1(x)$')

    _a_0 = f(nos[0])  # Coeficiente associado à função de forma φ₀(x)
    _a_1 = f(nos[1])  # Coeficiente associado à função de forma φ₁(x)
    a_2 = f(nos[2])  # Coeficiente associado à função de forma φ₂(x)
    a_3 = f(nos[3])  # Coeficiente associado à função de forma φ₃(x)
    a_4 = f(nos[4])  # Coeficiente associado à função de forma φ₄(x)
    a_5 = f(nos[5])  # Coeficiente associado à função de forma φ₅(x)
    plt.plot(x, f_h(x, [_a_0, _a_1, a_2, a_3, a_4, a_5], nos), c='goldenrod', lw=2, ls='--', label='$f_h(x)$')


    plt.ylabel(r'$f(x)$')  # Define o rótulo do eixo y
    plt.xlabel(r'$x$')  # Define o rótulo do eixo x
    plt.grid(ls=':')
    plt.legend()
    plt.gcf()  # Exibe o gráfico
    return (f_h,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Assim, vemos que para aproximar a função $f(x) = 3 \ x$ com o método dos elementos finitos, utilizando funções de forma de linha lineares, podemos usar os valores da função original nos nós da malha como coeficientes das funções de forma!

    Assim, para obter a resposta em qualquer ponto do domínio representado pela malha, basta:
    1. Definir a malha de elementos finitos, com os nós e elementos.
    2. Avaliar a função original nos nós da malha, obtendo os coeficientes
    3. Avaliar a função de aproximação $f_h(x)$ em qualquer ponto do domínio

    Essa é a interpolação nodal de uma função conhecida com elementos de linha lineares. Em um problema de elementos finitos, os coeficientes desconhecidos são obtidos resolvendo as equações de equilíbrio.

    **Mas e se não conhecermos a função original?**
    (_Voltaremos a esse ponto..._)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Interpolação de uma função não linear

    Para $f(x)=x^2$, a interpolação é exata nos nós, mas não entre eles. Ao refinar a malha uniforme em $[0,1]$, esperamos reduzir o erro máximo.
    """)


@app.cell
def _(f_h, np, plt):
    x_avaliacao = np.linspace(0, 1, 1001)  # Pontos comuns para comparar os erros
    f_exata = x_avaliacao**2
    plt.figure()
    plt.plot(x_avaliacao, f_exata, 'k', label='$f(x)=x^2$', lw=2)

    colors = ['navy', 'dodgerblue', 'orangered', 'goldenrod', 'mediumseagreen']

    for _i, _n_elementos in enumerate((2, 4, 8, 100)):
        nos_interp = np.linspace(0, 1, _n_elementos + 1)
        f_interp = f_h(x_avaliacao, nos_interp**2, nos_interp)
        erro = np.max(np.abs(f_exata - f_interp))
        print(f'{_n_elementos} elementos: erro máximo = {erro:.6f}')
        plt.plot(x_avaliacao, f_interp, '--', label=f'{_n_elementos} elementos', lw=2, c=colors[_i])
        if _i > 2:
            plt.plot(x_avaliacao, f_interp, 'o', markevery=15, label=f'{_n_elementos} elementos', lw=2, alpha=0.4, c=colors[_i])
    plt.xlabel('$x$')
    plt.ylabel('$f(x)$')
    plt.legend()
    plt.grid(ls=':')
    plt.gcf()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2.2. A representação da função de forma nos espaços global (físico) e local (de referência/paramétrico)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    No sistema global, cada função chapéu é definida em relação às coordenadas de toda a malha. Para trabalhar elemento por elemento, consideramos um elemento entre $x_a$ e $x_b$, de comprimento $L_e=x_b-x_a$, e definimos a coordenada local $X$:

    $$
    X=x-x_a, \qquad 0\leq X\leq L_e \tag{7}
    $$

    Nesse elemento, as funções locais dos nós inicial e final são:

    $$
    \widetilde{\phi}_0(X)=1-\frac{X}{L_e}, \qquad
    \widetilde{\phi}_1(X)=\frac{X}{L_e} \tag{8}
    $$

    Assim, independentemente da posição global do elemento, a primeira função decresce de 1 a 0 e a segunda cresce de 0 a 1. Com a coordenada adimensional $\xi=X/L_e$, o elemento de referência ocupa o intervalo $[0,1]$.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    É aí também que mora a lógica que utilizaremos para deduzir o método dos elementos finitos a partir da perspectiva da mecânica dos sólidos. Nós vamos olhar para o que acontece com o deslocamento nos nós de um único elemento, e depois vamos ver como podemos montar a solução global a partir das soluções locais de cada elemento.
    """)


@app.cell
def _(nos, np, phi_i, plt, x):
    # Compara as funções globais dos nós 1 e 2 com suas restrições locais.
    x_a, x_b = nos[1], nos[2]
    x_elemento = np.linspace(x_a, x_b, 101)
    xi = (x_elemento - x_a) / (x_b - x_a)
    _fig, (ax_global, ax_local) = plt.subplots(1, 2, figsize=(10, 3))
    for _i in (1, 2):
        ax_global.plot(x, phi_i(_i, x, nos), label=fr'$\phi_{_i}$')
    ax_global.axvspan(x_a, x_b, color='gray', alpha=0.15)
    ax_global.set(xlabel='$x$', ylabel='Função de forma', title='Espaço global')
    ax_local.plot(xi, 1 - xi, label=r'$\widetilde{\phi}_0$')
    ax_local.plot(xi, xi, label=r'$\widetilde{\phi}_1$')
    ax_local.set(xlabel=r'$\xi$', title='Elemento de referência')
    for ax in (ax_global, ax_local):
        ax.legend()
        ax.grid(ls=':')
    plt.tight_layout()
    _fig


@app.cell(hide_code=True)
def _(mo):
    elemento_coordenadas = mo.ui.slider(
        start=0, stop=4, step=1, value=1, show_value=True, label="Elemento"
    )
    xi_coordenadas = mo.ui.slider(
        start=0, stop=1, step=0.01, value=0.5, show_value=True,
        label="Posição no elemento ξ",
    )
    return elemento_coordenadas, xi_coordenadas


@app.cell(hide_code=True)
def _(elemento_coordenadas, mo, nos, np, phi_i, plt, x, xi_coordenadas):
    _e = elemento_coordenadas.value
    _xi = xi_coordenadas.value
    _xa, _xb = nos[_e], nos[_e + 1]
    _comprimento = _xb - _xa
    _X = _xi * _comprimento
    _ponto = _xa + _X
    _xi_grafico = np.linspace(0, 1, 101)
    _fig, (_ax_global, _ax_local) = plt.subplots(1, 2, figsize=(10, 3))
    for _local, _global in enumerate((_e, _e + 1)):
        _ax_global.plot(x, phi_i(_global, x, nos), color=f'C{_local}',
                        label=fr'$\phi_{_global}$')
        _ax_global.plot(_ponto, phi_i(_global, np.array([_ponto]), nos)[0],
                        'o', color=f'C{_local}')
    _ax_global.axvspan(_xa, _xb, color='gray', alpha=0.15)
    _ax_global.set(xlabel='$x$', ylabel='Função de forma', title='Global')
    _ax_local.plot(_xi_grafico, 1 - _xi_grafico, color='C0',
                   label=r'$\widetilde{\phi}_0$')
    _ax_local.plot(_xi_grafico, _xi_grafico, color='C1',
                   label=r'$\widetilde{\phi}_1$')
    _ax_local.plot([_xi, _xi], [1 - _xi, _xi], 'o', color='orangered')
    _ax_local.set(xlabel=r'$\xi$', title='Local')
    for _ax in (_ax_global, _ax_local):
        _ax.axvline(_ponto if _ax is _ax_global else _xi, color='gray', ls=':')
        _ax.grid(ls=':')
        _ax.legend()
    _fig.tight_layout()
    mo.vstack([
        mo.md("### Explore as coordenadas\n\n"
              "Selecione um elemento e mova o ponto: as restrições das funções "
              "globais nesse elemento são mostradas também na coordenada local."),
        elemento_coordenadas,
        xi_coordenadas,
        mo.md(
            rf"$x_a={_xa:.2f}$, $x_b={_xb:.2f}$, $L_e={_comprimento:.2f}$; "
            rf"$x={_ponto:.2f}$, $X=x-x_a={_X:.2f}$, $\xi=X/L_e={_xi:.2f}$.  "
            "\n"
            rf"$\widetilde{{\phi}}_0={1 - _xi:.2f}$ e "
            rf"$\widetilde{{\phi}}_1={_xi:.2f}$."
        ),
        mo.mpl.interactive(_fig),
    ])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2.3. Derivando o método dos elementos finitos a partir da perspectiva da mecânica dos sólidos
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Na seção anterior vimos que uma função pode ser aproximada por uma combinação linear de funções de forma. Agora vamos usar essa ideia em um problema da mecânica dos sólidos: **uma barra submetida a uma força axial**.

    O plano é:
    1. Relembrar o que já sabemos sobre a barra sob carga axial (tensão, deformação e lei de Hooke)
    2. Ver que **um elemento finito se comporta de maneira análoga**: como uma mola
    3. Obter a **matriz de rigidez do elemento**
    4. **Agregar** os elementos de uma malha na matriz de rigidez global (_assembly_)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2.3.1. Ponto de partida: a barra sob carga axial

    Uma barra de seção transversal $A$ e comprimento $L$, engastada em uma extremidade e puxada na outra por uma força axial $P_x$, como na figura abaixo, obedece às seguintes relações:

    $$
    \sigma = \frac{P_x}{A} \qquad \text{(tensão normal média)} \tag{9}
    $$

    $$
    \varepsilon = \frac{\Delta l}{l_0}  = \frac{\delta}{l_0} \qquad \text{(deformação linear)} \tag{10}
    $$

    $$
    E = \frac{\sigma}{\varepsilon} \qquad \text{(módulo de elasticidade)} \tag{11}
    $$
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="data:image/png;base64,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" alt="image-2.png">
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Após a deformação temos:

    <img src="data:image/png;base64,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" alt="image.png">
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Considerando a lei de Hooke:

    $$
    \sigma = E \ \varepsilon \tag{12}
    $$

    Substituindo as relações de tensão e deformação na lei de Hooke, para $l_0=L$, obtemos:

    $$
    \frac{P_x}{A} = E \ \frac{\delta}{L} \tag{13}
    $$
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Logo, a força e o alongamento estão relacionados como em uma mola axial de rigidez $k=EA/L$:

    $$
    P_x=\frac{EA}{L}\delta \tag{14}
    $$

    ### 2.3.2. Rigidez de um elemento

    Para um elemento de comprimento $L_e$, área e módulo constantes, interpolamos o deslocamento pelos valores nos dois nós locais:

    $$
    u_h^{(e)}(X)=u_0^{(e)}\left(1-\frac{X}{L_e}\right)+u_1^{(e)}\frac{X}{L_e} \tag{15}
    $$

    A deformação e a força normal de tração são constantes dentro desse elemento:

    $$
    \varepsilon^{(e)}=\frac{du_h^{(e)}}{dX}
    =\frac{u_1^{(e)}-u_0^{(e)}}{L_e}, \qquad
    N^{(e)}=EA\varepsilon^{(e)} \tag{16}
    $$

    As forças nodais internas equilibradas são $(-N^{(e)},N^{(e)})$. Portanto:

    $$
    \mathbf{k}^{(e)}\mathbf{u}^{(e)}=\mathbf{f}_{\mathrm{int}}^{(e)}, \qquad
    \mathbf{k}^{(e)}=\frac{EA}{L_e}
    \begin{bmatrix}1&-1\\-1&1\end{bmatrix} \tag{17}
    $$

    Um deslocamento rígido igual nos dois nós não produz deformação nem força interna. Por isso, a matriz de um elemento isolado é singular.

    ### 2.3.3. Montagem e condições de contorno

    Na montagem, somamos cada contribuição local nas posições dos seus nós globais. Por exemplo, para dois elementos consecutivos, com $k_e=EA/L_e$:

    $$
    \mathbf{K}=
    \begin{bmatrix}
    k_0&-k_0&0\\
    -k_0&k_0+k_1&-k_1\\
    0&-k_1&k_1
    \end{bmatrix} \tag{18}
    $$

    A carga distribuída axial $q(x)$ também é convertida em forças nodais equivalentes, integrando as funções de forma. Para $q$ constante:

    $$
    \mathbf{f}_q^{(e)}=\int_0^{L_e}
    \begin{bmatrix}\widetilde{\phi}_0\\\widetilde{\phi}_1\end{bmatrix}q\,dX
    =\frac{qL_e}{2}\begin{bmatrix}1\\1\end{bmatrix} \tag{19}
    $$

    A montagem resulta em $\mathbf{K}\mathbf{u}=\mathbf{F}$ nos graus de liberdade livres. Uma condição de deslocamento, como $u_0=0$ no engaste, elimina o movimento rígido. A reação no apoio é obtida por $\mathbf{R}=\mathbf{K}\mathbf{u}-\mathbf{F}$; ela não deve ser confundida com a força externa prescrita.
    """)


@app.cell(hide_code=True)
def _(mo):
    deslocamento_local_0 = mo.ui.slider(
        start=-5, stop=5, step=0.1, value=0, show_value=True, label="u₀ (mm)"
    )
    deslocamento_local_1 = mo.ui.slider(
        start=-5, stop=5, step=0.1, value=1, show_value=True, label="u₁ (mm)"
    )
    return deslocamento_local_0, deslocamento_local_1


@app.cell(hide_code=True)
def _(deslocamento_local_0, deslocamento_local_1, mo, np, plt):
    _u0 = deslocamento_local_0.value
    _u1 = deslocamento_local_1.value
    _comprimento = 1.0
    _modulo = 200e9
    _epsilon = (_u1 - _u0) / 1000 / _comprimento
    _sigma = _modulo * _epsilon / 1e6
    _pontos = np.array([0, _comprimento])
    _u = np.array([_u0, _u1])
    _fig, (_ax_barra, _ax_u) = plt.subplots(2, 1, figsize=(8, 4.5))
    _ax_barra.plot(_pontos, [0, 0], 'o-', color='gray', lw=4, label='Original')
    _ax_barra.plot(_pontos + 20 * _u / 1000, [0.2, 0.2], 'o-',
                   color='orangered', lw=4, label='Deformada (20×)')
    _ax_barra.set(xlabel='$x$ (m)', yticks=[], title='Elemento axial')
    _ax_barra.legend()
    _ax_barra.grid(ls=':')
    _ax_u.plot(_pontos, _u, 'o-', color='C0')
    _ax_u.set(xlabel='$x$ (m)', ylabel='$u$ (mm)', title='Deslocamento interpolado')
    _ax_u.grid(ls=':')
    _fig.tight_layout()
    _movimento = ("**Movimento rígido:** não há deformação nem tensão."
                  if np.isclose(_u0, _u1, rtol=0, atol=1e-9) else "")
    mo.vstack([
        mo.md("### Do deslocamento à tensão\n\n"
              "Ajuste os deslocamentos dos dois nós de um elemento de 1 m. "
              "Adotamos $E=200$ GPa e elasticidade linear; a barra deformada "
              "é ampliada 20 vezes para facilitar a visualização."),
        deslocamento_local_0,
        deslocamento_local_1,
        mo.md(
            rf"$\varepsilon=(u_1-u_0)/L_e={_epsilon:.5f}$; "
            rf"$\sigma=E\varepsilon={_sigma:.1f}$ MPa.  " + "\n" + _movimento
        ),
        mo.mpl.interactive(_fig),
    ])


@app.cell(hide_code=True)
def _(mo):
    n_assembly = mo.ui.slider(
        start=1,
        stop=5,
        step=1,
        value=1,
        show_value=True,
        label="Número de elementos",
    )
    return (n_assembly,)


@app.cell(hide_code=True)
def _(A, E, L, mo, n_assembly, np, plt):
    _n = n_assembly.value
    _nos = np.linspace(0, L, _n + 1)
    _rigidez_elemento = E * A / (L / _n)
    _local = _rigidez_elemento * np.array([[1, -1], [-1, 1]])
    _global = np.zeros((_n + 1, _n + 1))
    _termos = [[[] for _ in range(_n + 1)] for _ in range(_n + 1)]

    for _e in range(_n):
        for _i in range(2):
            for _j in range(2):
                _global[_e + _i, _e + _j] += _local[_i, _j]
                _termos[_e + _i][_e + _j].append(
                    rf"k_{{{_i}{_j}}}^{{({_e})}}"
                )

    _simbolica = r" \\ ".join(
        " & ".join(" + ".join(_entrada) if _entrada else "0" for _entrada in _linha)
        for _linha in _termos
    )
    _numerica = r" \\ ".join(
        " & ".join(f"{_valor / 1e8:.4f}" for _valor in _linha)
        for _linha in _global
    )
    _deslocamentos = r" \\ ".join(rf"u_{{{_i}}}" for _i in range(_n + 1))
    _forcas = r" \\ ".join(rf"F_{{{_i}}}" for _i in range(_n + 1))

    _fig, _ax = plt.subplots(figsize=(8, 2.2))
    for _e in range(_n):
        _ax.plot(_nos[_e:_e + 2], [0, 0], color=f'C{_e}', lw=3)
        _ax.text((_nos[_e] + _nos[_e + 1]) / 2, 0.04, str(_e),
                 ha='center', color=f'C{_e}')
    _ax.plot(_nos, np.zeros_like(_nos), 'o', color='orangered', ms=8, zorder=10)
    for _i, _no in enumerate(_nos):
        _ax.text(_no, -0.06, str(_i), ha='center', color='orangered')
    _ax.set(xlabel='$x$ (m)', yticks=[], ylim=(-0.15, 0.15))
    _ax.grid(ls=':')
    _fig.tight_layout()

    mo.vstack([
        mo.md(r"""
        ### Explore a montagem da matriz de rigidez

        Escolha o número de elementos de uma barra uniforme. Os números em vermelho
        identificam os nós globais; os demais identificam os elementos. Cada elemento
        $e$ conecta os nós globais $e$ e $e+1$, correspondentes aos seus nós locais
        $0$ e $1$.
        """),
        n_assembly,
        mo.mpl.interactive(_fig),
        mo.md(
            r"Cada componente $k_{ij}^{(e)}$ vem da linha local $i$ e coluna local "
            r"$j$ da matriz do elemento $e$. Na montagem, contribuições que chegam "
            r"à mesma posição global são somadas explicitamente:"
            + "\n\n"
            + r"$$\mathbf{k}^{(e)} = \begin{bmatrix}"
            + r"k_{00}^{(e)} & k_{01}^{(e)} \\ k_{10}^{(e)} & k_{11}^{(e)}"
            + r"\end{bmatrix} = \frac{EA}{L_e}"
            + r"\begin{bmatrix}1 & -1 \\ -1 & 1\end{bmatrix}, \quad L_e = L/n$$"
            + "\n\n"
            + r"$$\mathbf{K}\mathbf{u} = \mathbf{F}: \quad \begin{bmatrix}"
            + _simbolica + r"\end{bmatrix}\begin{bmatrix}"
            + _deslocamentos + r"\end{bmatrix} = \begin{bmatrix}"
            + _forcas + r"\end{bmatrix}$$"
        ),
        mo.md(
            f"Usando os dados do cabo do próximo exemplo: $E = {E / 1e9:.0f}$ GPa, "
            f"$A = {A:.6f}$ m² e $L = {L:.1f}$ m. "
            f"Para {_n} elemento(s), $L_e = {L / _n:.3f}$ m e "
            f"$EA/L_e = {_rigidez_elemento:.3e}$ N/m. "
            "Os valores abaixo estão arredondados:\n\n"
            + r"$$\mathbf{K} = 10^8\begin{bmatrix}"
            + _numerica + r"\end{bmatrix}\ \mathrm{N/m}$$"
            + "\n\nA matriz exibida é a matriz global **antes** de aplicar "
            "condições de contorno; portanto, ainda é singular. Na equação completa, "
            "$\\mathbf{F}$ inclui também as reações nos graus de liberdade restringidos."
        ),
    ])


@app.cell(hide_code=True)
def _(mo):
    condicao_barra = mo.ui.dropdown(
        options=["Livre", "Engastada", "Deslocamento imposto"],
        value="Livre",
        label="Condição de contorno",
    )
    return (condicao_barra,)


@app.cell(hide_code=True)
def _(condicao_barra, mo, np, plt):
    _K = 10.0 * np.array([[1, -1, 0], [-1, 2, -1], [0, -1, 1]])
    _F = np.array([0.0, 0.0, 10.0])

    def _latex_matriz(_valores):
        _matriz = np.atleast_2d(_valores)
        return (r"\begin{bmatrix}" + r" \\ ".join(
            " & ".join(f"{_v:.2f}" for _v in _linha) for _linha in _matriz
        ) + r"\end{bmatrix}")

    _introducao = mo.md(
        "### Explore as condições de contorno\n\n"
        "Barra ilustrativa com dois elementos, $k_e=10$ N/m e força aplicada "
        "$F_2=10$ N. O vetor abaixo contém apenas as forças externas aplicadas; "
        "as reações são calculadas depois."
        + "\n\n"
        + r"$$\mathbf K=" + _latex_matriz(_K)
        + r"\ \mathrm{N/m},\qquad \mathbf F_{\mathrm{aplicada}}="
        + _latex_matriz(_F[:, None]) + r"\ \mathrm{N}$$"
    )
    if condicao_barra.value == "Livre":
        _resultado = mo.md(
            "**Barra livre:** nenhum deslocamento foi prescrito. A matriz tem "
            f"posto {np.linalg.matrix_rank(_K)} de 3: a translação rígida "
            "não é restringida. Além disso, a força resultante é 10 N; portanto "
            "não existe equilíbrio estático para este carregamento."
        )
        _conteudo = mo.vstack([_introducao, condicao_barra, _resultado])
    else:
        _restritos = np.array([0, 2] if condicao_barra.value == "Deslocamento imposto"
                              else [0])
        _livres = np.array([i for i in range(3) if i not in _restritos])
        _u = np.zeros(3)
        if condicao_barra.value == "Deslocamento imposto":
            _u[2] = 1.0
        _K_ll = _K[np.ix_(_livres, _livres)]
        _lado_direito = _F[_livres] - _K[np.ix_(_livres, _restritos)] @ _u[_restritos]
        _u[_livres] = np.linalg.solve(_K_ll, _lado_direito)
        _reacoes = _K @ _u - _F
        _prescritos = ", ".join(rf"$u_{_i}={_u[_i]:.2f}$ m" for _i in _restritos)
        _indices = ", ".join(str(_i) for _i in _livres)
        _fig, _ax = plt.subplots(figsize=(7, 2.8))
        _ax.plot([0, 1, 2], _u, 'o-', color='C0', label='Deslocamento')
        _ax.plot(_restritos, _u[_restritos], 's', color='orangered', ms=8,
                 label='Deslocamento prescrito')
        _ax.set(xlabel='Nó', ylabel='$u$ (m)', xticks=[0, 1, 2])
        _ax.grid(ls=':')
        _ax.legend()
        _fig.tight_layout()
        _resultado = mo.md(
            f"Deslocamentos prescritos: {_prescritos}. Graus de liberdade livres: {_indices}. "
            "O sistema reduzido inclui o efeito dos deslocamentos prescritos:\n\n"
            + r"$$\mathbf K_{ll}\mathbf u_l="
            + r"\mathbf F_l-\mathbf K_{lr}\mathbf u_r:\qquad "
            + _latex_matriz(_K_ll) + _latex_matriz(_u[_livres, None])
            + "=" + _latex_matriz(_lado_direito[:, None]) + r"$$"
            + "\n\n"
            + r"$$\mathbf u=" + _latex_matriz(_u[:, None]) + r"\ \mathrm{m},\qquad "
            + r"\mathbf R=\mathbf K\mathbf u-\mathbf F_{\mathrm{aplicada}}="
            + _latex_matriz(_reacoes[:, None]) + r"\ \mathrm{N}$$"
            + "\n\nAs reações são não nulas apenas nos nós restringidos "
            "(salvo arredondamento)."
        )
        _conteudo = mo.vstack([_introducao, condicao_barra, _resultado, mo.mpl.interactive(_fig)])
    _conteudo


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 3. Exemplo 1: cabo de aço sob força concentrada na extremidade
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Consideramos um cabo reto de seção constante, elástico linear, engastado em $x=0$, com $x$ positivo para baixo. Desprezamos o peso próprio neste primeiro caso. A força $P$ atua na extremidade livre. A solução analítica é:

    $$
    u(x)=\frac{Px}{EA}, \qquad N(x)=P, \qquad \sigma(x)=\frac{P}{A} \tag{20}
    $$
    """)


@app.cell
def _(np):
    # Dados em unidades SI
    r = 20 / 1000  # Raio do cabo (m)
    L = 2.0  # Comprimento (m)
    A = np.pi * r**2  # Área da seção (m²)
    E = 200e9  # Módulo de Young (Pa)
    P = 10e3  # Força concentrada na extremidade (N)
    rho, g = 7850, 9.81  # Densidade (kg/m³) e gravidade (m/s²)
    n_el = 4  # Número de elementos lineares
    return A, E, L, P, g, n_el, r, rho


@app.cell
def _(L, np, plt, r):
    # Discretização dos ângulos e da altura (eixo Z)
    theta = np.linspace(0, 2 * np.pi, 100)
    z = np.linspace(0, L, 100)
    Theta, Z = np.meshgrid(theta, z)

    # Equações paramétricas para a superfície lateral do cilindro
    X = r * np.cos(Theta)
    Y = r * np.sin(Theta)

    # Criação da figura e do eixo 3D
    _fig = plt.figure(figsize=(10, 6))
    _ax = _fig.add_subplot(111, projection='3d')

    # 1. Plotagem da superfície lateral do cilindro
    _ax.plot_surface(X, Y, Z, color='dodgerblue', alpha=0.85)

    # Criação das malhas para as tampas (inferior e superior)
    r_grid = np.linspace(0, r, 20)
    R_grid, Theta_grid = np.meshgrid(r_grid, theta)
    X_cap = R_grid * np.cos(Theta_grid)
    Y_cap = R_grid * np.sin(Theta_grid)

    # 2. Tampa no engaste (z = 0)
    Z_bottom = np.zeros_like(X_cap)
    _ax.plot_surface(X_cap, Y_cap, Z_bottom, color='gray', alpha=1)

    # 3. Tampa superior (em z = L)
    Z_top = np.full_like(X_cap, L)
    _ax.plot_surface(X_cap, Y_cap, Z_top, color='dodgerblue', edgecolor='none', lw=0, alpha=1, antialiased=False)

    # Rótulos e título
    _ax.set_xlabel('Eixo X (m)')
    _ax.set_ylabel('Eixo Y (m)')
    _ax.set_zlabel('Eixo Z (m)')
    _ax.set_title(f'Representação 3D do Cabo\nRaio: {r} m | Comprimento: {L} m')

    # Ajuste da proporção dos eixos para melhor visualização de objetos longos
    _ax.set_box_aspect([1, 1, L/(2*r) / 10])
    _ax.invert_zaxis()  # A coordenada cresce para baixo, como no esquema 2D
    # Exibir o gráfico
    _fig


@app.cell
def _(Basis, ElementLineP1, L, MeshLine, n_el, np):
    # Definição da malha e do elemento

    # MeshLine: malha unidimensional. Recebe as coordenadas dos nós (aqui, n_el+1 pontos de 0 a L).
    # Sem argumento, ela criaria uma malha em [0, 1].
    m = MeshLine(np.linspace(0, L, n_el + 1))
    e = ElementLineP1()
    basis = Basis(m, e)
    return basis, m


@app.cell
def _(np):
    # Funções para visualização da malha e elementos
    def plot_mesh(m, ax, c_nodes="dodgerblue", c_elements="goldenrod"):
        x = m.p[0]
        ax.plot(np.zeros_like(x), x, "o-", c=c_elements, lw=3, ms=8,
                markerfacecolor=c_nodes, markeredgecolor='k')
        for i, xi in enumerate(x):  # numeração dos nós
            if i == 0:
                ax.annotate(f"{i}", (0, xi), xytext=(7, 7),
                            textcoords="offset points", va="center", color=c_nodes)
            else:
                ax.annotate(f"{i}", (0, xi), xytext=(7, 0),
                            textcoords="offset points", va="center", color=c_nodes)
        for e in range(len(x) - 1):  # numeração dos elementos
            ax.annotate(f"E{e}", (0, 0.5*(x[e] + x[e+1])), xytext=(-10, 0),
                        textcoords="offset points", ha="right", va="center",
                        color=c_elements)

    return (plot_mesh,)


@app.cell
def _(L, m, plot_mesh, plt):
    _fig, _ax = plt.subplots(figsize=(3, 6))
    plot_mesh(m, _ax)

    _ax.axhline(0, color="k", lw=4, zorder=-1)                        # teto (engaste)
    _ax.annotate("", xy=(0, L + 0.25), xytext=(0, L),      # força P na ponta
                arrowprops=dict(arrowstyle="-|>", color="orangered", lw=2), zorder=-1)
    _ax.text(0.04, L + 0.2, "P", color="orangered")

    _ax.set_ylim(L + 0.4, -0.2)                            # y invertido: x cresce para baixo
    _ax.set_xlim(-0.3, 0.3)
    _ax.set_ylabel("x [m]"); _ax.set_xticks([])

    for s in ("top", "right", "bottom"):
        _ax.spines[s].set_visible(False)

    plt.title("Caso 1: Cabo engastado com força na\nponta sem efeito da gravidade")
    _fig


@app.cell
def _(A, BilinearForm, E, P, asm, basis, condense, m, np, plt, solve):
    # Forma fraca axial: integral de EA * du/dx * dv/dx.
    @BilinearForm
    def rigidez(u, v, w):
        return E * A * u.grad[0] * v.grad[0]

    K = asm(rigidez, basis)  # Monta a matriz de rigidez global
    F_ponta = np.zeros(basis.N)
    F_ponta[-1] = P  # Aplica a força concentrada no nó livre
    apoio = np.array([0])  # Deslocamento prescrito u(0) = 0
    u_ponta = solve(*condense(K, F_ponta, D=apoio))
    reacao_ponta = (K @ u_ponta - F_ponta)[0]
    x_nos = m.p[0]
    u_exato_ponta = P * x_nos / (E * A)

    print('Matriz global K (N/m):\n', K.toarray())
    print('Vetor de forças F (N):', F_ponta)
    print('Deslocamentos nodais (mm):', u_ponta * 1000)
    print(f'Reação no engaste: {reacao_ponta:.2f} N')
    print(f'Deslocamento da ponta: MEF = {u_ponta[-1]*1000:.6f} mm; '
          f'analítico = {u_exato_ponta[-1]*1000:.6f} mm')

    plt.figure()
    plt.plot(x_nos, u_ponta * 1000, 'o-', label='MEF')
    plt.plot(x_nos, u_exato_ponta * 1000, '--', label='Analítico')
    plt.xlabel('$x$ (m)')
    plt.ylabel('Deslocamento (mm)')
    plt.grid(ls=':')
    plt.legend()
    plt.gcf()
    return K, apoio, rigidez, x_nos


@app.cell(hide_code=True)
def _(mo):
    comprimentos_trechos = mo.ui.array([
        mo.ui.slider(start=0.1, stop=1.0, step=0.1, value=_valor,
                     show_value=True, label=f"Comprimento {_i} (m)")
        for _i, _valor in enumerate((0.3, 0.3, 0.4))
    ])
    areas_trechos = mo.ui.array([
        mo.ui.slider(start=1, stop=10, step=0.2, value=_valor,
                     show_value=True, label=f"Área {_i} (cm²)")
        for _i, _valor in enumerate((5.8, 5.8, 2.0))
    ])
    cargas_trechos = mo.ui.array([
        mo.ui.slider(start=-400, stop=400, step=10, value=_valor,
                     show_value=True, label=f"Força no nó {_i} (kN)")
        for _i, _valor in enumerate((350, -200, 150), start=1)
    ])
    return areas_trechos, cargas_trechos, comprimentos_trechos


@app.cell(hide_code=True)
def _(E, areas_trechos, cargas_trechos, comprimentos_trechos, mo, np, plt):
    _comprimentos = np.array(comprimentos_trechos.value)
    _areas = np.array(areas_trechos.value) * 1e-4
    _forcas = np.array([0, *cargas_trechos.value]) * 1000
    _nos = np.concatenate(([0], np.cumsum(_comprimentos)))
    _K = np.zeros((4, 4))
    for _e in range(3):
        _K[_e:_e + 2, _e:_e + 2] += (
            E * _areas[_e] / _comprimentos[_e] * np.array([[1, -1], [-1, 1]])
        )
    _u = np.zeros(4)
    _u[1:] = np.linalg.solve(_K[1:, 1:], _forcas[1:])
    _reacao = (_K @ _u - _forcas)[0]
    _deformacoes = np.diff(_u) / _comprimentos
    _tensoes = E * _deformacoes / 1e6
    _esforcos = E * _areas * _deformacoes / 1000
    _fig, (_ax_u, _ax_N, _ax_sigma) = plt.subplots(3, 1, figsize=(8, 7),
                                                   sharex=True)
    _ax_u.plot(_nos, _u * 1000, 'o-', color='C0')
    _ax_u.set(ylabel='$u$ (mm)', title='Deslocamentos nodais')
    _ax_N.stairs(_esforcos, _nos, color='C1', baseline=None)
    _ax_N.set(ylabel='$N$ (kN)', title='Esforço normal por elemento')
    _ax_sigma.stairs(_tensoes, _nos, color='C2', baseline=None)
    _ax_sigma.set(xlabel='$x$ (m)', ylabel=r'$\sigma$ (MPa)',
                  title='Tensão por elemento')
    for _ax in (_ax_u, _ax_N, _ax_sigma):
        for _no in _nos:
            _ax.axvline(_no, color='gray', ls=':', alpha=0.5)
        _ax.grid(ls=':')
    _fig.tight_layout()
    _valores_u = ", ".join(rf"$u_{_i}={_valor:.3f}$ mm"
                           for _i, _valor in enumerate(_u * 1000))
    _valores_elementos = "  \n".join(
        rf"Elemento {_e}: $N={_esforcos[_e]:.2f}$ kN, "
        rf"$\varepsilon={_deformacoes[_e]:.5f}$, "
        rf"$\sigma={_tensoes[_e]:.2f}$ MPa"
        for _e in range(3)
    )
    mo.vstack([
        mo.md("### Barra com três trechos\n\n"
              "Modifique os comprimentos, as áreas e as forças nodais. "
              f"A barra é engastada no nó 0, com $E={E / 1e9:g}$ GPa e comportamento "
              "linear elástico. Forças positivas apontam para a direita; "
              "esforço e tensão positivos indicam tração. Os valores iniciais "
              "correspondem ao exemplo dos slides."),
        comprimentos_trechos,
        areas_trechos,
        cargas_trechos,
        mo.md(_valores_u + f"  \nReação no nó 0: **{_reacao / 1000:.2f} kN**"
              + "  \n" + _valores_elementos),
        mo.mpl.interactive(_fig),
    ])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 4. Exemplo 2: cabo de aço sob ação do próprio peso
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Mantemos os mesmos dados e o engaste, mas retiramos a força concentrada. A carga distribuída uniforme é $q=\rho Ag$, positiva para baixo. O equilíbrio exige que a força normal de tração seja máxima no engaste e nula na ponta livre; ela **diminui** com a profundidade $x$. A solução analítica é:

    $$
    N(x)=q(L-x), \qquad
    u(x)=\frac{q}{EA}\left(Lx-\frac{x^2}{2}\right) \tag{21}
    $$
    """)


@app.cell
def _(A, LinearForm, asm, basis, g, np, rho):
    # Integra a carga distribuída contra cada função de forma global.
    q = rho * A * g  # Peso por unidade de comprimento (N/m)

    @LinearForm
    def peso(v, w):
        return q * v

    F_peso = asm(peso, basis)  # Forças nodais equivalentes, inclusive no engaste
    print('Forças nodais equivalentes (N):', np.round(F_peso, 2))
    print(f'Peso total: {F_peso.sum():.2f} N')
    return F_peso, peso, q


@app.cell
def _(F_peso, L, m, np, plot_mesh, plt, q, x_nos):
    _fig, (ax_carga, ax_normal) = plt.subplots(1, 2, figsize=(8, 6), sharey=True)
    plot_mesh(m, ax_carga)
    ax_carga.axhline(0, color='k', lw=4, zorder=-1)  # Teto
    for x_no, forca in zip(x_nos, F_peso):
        ax_carga.annotate('', xy=(0, x_no + 0.18), xytext=(0, x_no),
                          arrowprops=dict(arrowstyle='-|>', color='royalblue', lw=1.8))
        ax_carga.text(0.04, x_no + 0.09, f'{forca:.2f} N', color='royalblue', fontsize=8)
    ax_carga.set(xlim=(-0.3, 0.8), ylim=(L + 0.4, -0.2),
                 ylabel='$x$ (m)', title='Forças nodais equivalentes')
    ax_carga.set_xticks([])

    x_diagrama = np.linspace(0, L, 101)
    normal_exata = q * (L - x_diagrama)
    ax_normal.plot(normal_exata, x_diagrama, color='darkorange')
    ax_normal.fill_betweenx(x_diagrama, 0, normal_exata, color='darkorange', alpha=0.2)
    ax_normal.set(xlabel='$N$ (N)', title='Esforço normal analítico')
    ax_normal.grid(ls=':')
    plt.tight_layout()
    _fig


@app.cell
def _(A, E, F_peso, K, L, apoio, condense, np, plt, q, solve, x_nos):
    # Impõe u(0)=0 e resolve o sistema com o carregamento de peso próprio.
    u_peso = solve(*condense(K, F_peso, D=apoio))
    reacao_peso = (K @ u_peso - F_peso)[0]
    x_fino = np.linspace(0, L, 201)
    u_exato = q / (E * A) * (L * x_fino - x_fino**2 / 2)
    u_exato_nos = q / (E * A) * (L * x_nos - x_nos**2 / 2)
    # A deformação e a tensão do elemento linear são constantes por elemento.
    deformacao = np.diff(u_peso) / np.diff(x_nos)
    normal_mef = E * A * deformacao
    print('Deslocamentos nodais (mm):', u_peso * 1000)
    print('Esforço normal por elemento (N):', normal_mef)
    print(f'Reação no engaste: {reacao_peso:.2f} N; peso total: {F_peso.sum():.2f} N')
    print(f'Deslocamento da ponta: MEF = {u_peso[-1]*1000:.6f} mm; '
          f'analítico = {u_exato_nos[-1]*1000:.6f} mm')
    print(f'Erro máximo nos nós: {np.max(np.abs(u_peso - u_exato_nos)):.3e} m')

    plt.figure()
    plt.plot(x_fino, u_exato * 1000, label='Analítico')
    plt.plot(x_nos, u_peso * 1000, 'o--', label='MEF linear')
    plt.xlabel('$x$ (m)')
    plt.ylabel('Deslocamento (mm)')
    plt.legend()
    plt.grid(ls=':')
    plt.gcf()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Neste caso, os deslocamentos nodais coincidem com os analíticos para a malha uniforme e a carga constante, mas a solução linear por partes não reproduz a curvatura entre os nós. O esforço normal do MEF é constante em cada elemento e coincide com o valor analítico no seu ponto médio; o diagrama analítico varia continuamente.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 4.1. Comparação interativa entre malhas

    Compare a solução analítica com a solução de elementos finitos, escolhendo entre 1 e 30 elementos no controle junto ao gráfico.
    """)


@app.cell
def _(mo):
    n_comparacao = mo.ui.slider(
        start=1,
        stop=30,
        step=1,
        value=3,
        debounce=True,
        show_value=True,
        include_input=True,
        label="Número de elementos da malha variável",
    )
    return (n_comparacao,)


@app.cell
def _(
    Basis,
    ElementLineP1,
    L,
    MeshLine,
    asm,
    condense,
    np,
    peso,
    rigidez,
    solve,
):
    def resolver_malha_comparacao(n_elementos):
        # Monta e resolve o problema de peso próprio para uma malha uniforme.
        malha = MeshLine(np.linspace(0, L, n_elementos + 1))
        base = Basis(malha, ElementLineP1())
        K_malha = asm(rigidez, base)
        F_malha = asm(peso, base)
        deslocamentos = solve(*condense(K_malha, F_malha, D=np.array([0])))
        return malha.p[0], deslocamentos

    return (resolver_malha_comparacao,)


@app.cell
def _(A, E, L, np, q):
    # A solução analítica independe do controle deslizante.
    x_exato_cmp = np.linspace(0, L, 1001)
    u_exato_cmp = q / (E * A) * (L * x_exato_cmp - x_exato_cmp**2 / 2)
    return u_exato_cmp, x_exato_cmp


@app.cell
def _(n_comparacao, resolver_malha_comparacao):
    # A mudança do slider recalcula apenas a solução da malha variável.
    nos_variavel, u_variavel = resolver_malha_comparacao(n_comparacao.value)
    return nos_variavel, u_variavel


@app.cell
def _(
    mo,
    n_comparacao,
    nos_variavel,
    plt,
    u_exato_cmp,
    u_variavel,
    x_exato_cmp,
):
    fig_int, ax_int = plt.subplots(figsize=(10, 5))
    ax_int.plot(x_exato_cmp, u_exato_cmp * 1000, 'k--', lw=2, label='Analítico')
    ax_int.plot(nos_variavel, u_variavel * 1000, color='darkorange', lw=1.5,
             marker='o', markersize=4, label=f'MEF: {n_comparacao.value} elementos')
    ax_int.set(xlabel='$x$ (m)', ylabel='Deslocamento (mm)', title='Deslocamento do cabo')
    ax_int.grid(ls=':')
    ax_int.legend()
    fig_int.tight_layout()
    mo.vstack([n_comparacao, mo.mpl.interactive(fig_int)])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    O deslocamento do MEF é linear por trechos; ao aumentar o número de elementos, a solução se aproxima da curva analítica. Neste problema, os deslocamentos nos nós coincidem com os valores analíticos, salvo arredondamento numérico.
    """)


if __name__ == "__main__":
    app.run()
