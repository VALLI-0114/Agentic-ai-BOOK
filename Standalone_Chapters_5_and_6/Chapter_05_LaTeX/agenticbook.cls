\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{agenticbook}[2026/10/10 v1.0 Agentic AI Academic Book Class]

% -----------------------------------------------------------------------------
% Base Class & Options
% -----------------------------------------------------------------------------
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{book}}
\ProcessOptions\relax
\LoadClass[11pt,a4paper,oneside]{book}

% -----------------------------------------------------------------------------
% Required Core Packages
% -----------------------------------------------------------------------------
\RequirePackage[utf8]{inputenc}
\RequirePackage[T1]{fontenc}
\RequirePackage{lmodern}
\RequirePackage{microtype}
\RequirePackage{amsmath,amssymb,amsfonts}
\RequirePackage{graphicx}
\RequirePackage{booktabs}
\RequirePackage{tabularx}
\RequirePackage{enumitem}
\RequirePackage{xcolor}
\RequirePackage{tcolorbox}
\RequirePackage{titlesec}
\RequirePackage{fancyhdr}
\RequirePackage{geometry}

% -----------------------------------------------------------------------------
% Page Geometry & Margins
% -----------------------------------------------------------------------------
\geometry{
    a4paper,
    top=2.5cm,
    bottom=2.5cm,
    left=2.5cm,
    right=2.5cm,
    headheight=14.5pt,
    footskip=1.2cm
}

% -----------------------------------------------------------------------------
% Color Palette
% -----------------------------------------------------------------------------
\definecolor{agenticblue}{RGB}{24, 76, 120}
\definecolor{agenticdark}{RGB}{20, 24, 33}
\definecolor{agenticgray}{RGB}{90, 100, 110}
\definecolor{boxbg}{RGB}{245, 248, 252}
\definecolor{boxborder}{RGB}{180, 200, 220}

% -----------------------------------------------------------------------------
% Header & Footer Styling
% -----------------------------------------------------------------------------
\pagestyle{fancy}
\fancyhf{}
\fancyhead[R]{\nouppercase{\small\color{agenticgray}\leftmark}}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.5pt}
\renewcommand{\headrule}{\hbox to\headwidth{\color{agenticgray}\leaders\hrule height \headrulewidth\hfill}}

% Plain style for chapter starts
\fancypagestyle{plain}{
    \fancyhf{}
    \fancyfoot[C]{\thepage}
    \renewcommand{\headrulewidth}{0pt}
}

% -----------------------------------------------------------------------------
% Section & Chapter Headings
% -----------------------------------------------------------------------------
\titleformat{\chapter}[display]
  {\normalfont\bfseries\color{agenticdark}}
  {\Large\scshape\color{agenticblue}\chaptertitlename\ \thechapter}
  {6pt}
  {\Huge\raggedright}[\vspace{4pt}{\color{agenticblue}\titlerule[1.5pt]}]
\titlespacing*{\chapter}{0pt}{10pt}{25pt}

\titleformat{\section}
  {\normalfont\Large\bfseries\color{agenticblue}}
  {\thesection}{1em}{}
\titlespacing*{\section}{0pt}{18pt}{8pt}

\titleformat{\subsection}
  {\normalfont\large\bfseries\color{agenticdark}}
  {\thesubsection}{0.8em}{}
\titlespacing*{\subsection}{0pt}{14pt}{6pt}

\titleformat{\subsubsection}
  {\normalfont\normalsize\bfseries\color{agenticdark}}
  {\thesubsubsection}{0.8em}{}
\titlespacing*{\subsubsection}{0pt}{10pt}{4pt}

% -----------------------------------------------------------------------------
% Hyperref Configuration
% -----------------------------------------------------------------------------
\RequirePackage{hyperref}
\hypersetup{
    colorlinks=true,
    linkcolor=agenticblue,
    citecolor=agenticblue,
    urlcolor=agenticblue,
    pdfborder={0 0 0}
}

% -----------------------------------------------------------------------------
% Custom Environments & Boxes
% -----------------------------------------------------------------------------
\newtcolorbox{agenticbox}[1][]{
    colback=boxbg,
    colframe=boxborder,
    coltitle=agenticdark,
    fonttitle=\bfseries,
    sharp corners,
    rounded corners=southeast,
    arc=4mm,
    boxrule=1pt,
    left=12pt,
    right=12pt,
    top=8pt,
    bottom=8pt,
    #1
}

\newcommand{\cyclebox}[1]{
    \begin{center}
        \begin{tcolorbox}[
            colback=boxbg,
            colframe=agenticblue,
            boxrule=1pt,
            width=0.95\textwidth,
            halign=center,
            arc=3mm,
            auto outer arc
        ]
            \bfseries\color{agenticdark} #1
        \end{tcolorbox}
    \end{center}
}

% Review Questions environment
\newenvironment{reviewquestions}{
    \section*{Questions for Review}
    \addcontentsline{toc}{section}{Questions for Review}
    \begin{enumerate}[leftmargin=*,itemsep=6pt,label=\textbf{\arabic*.}]
}{
    \end{enumerate}
}

\endinput
