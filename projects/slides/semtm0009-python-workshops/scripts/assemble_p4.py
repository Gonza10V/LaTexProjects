from pathlib import Path
import re
from p4_concepts import SLIDES as concepts
from p4_worked_models import SLIDES as models, SLIDE_SECTIONS
root=Path(__file__).resolve().parents[1]
parts=[r'\section{P4.1 Connecting biology and dynamical analysis}']
for i,(title,body) in enumerate(concepts+models):
    if i-len(concepts) in SLIDE_SECTIONS:
        parts.append("\\section{"+SLIDE_SECTIONS[i-len(concepts)]+"}")
    crops={
        'Recurring expression requires persistent peaks in all three states':('p4-rep-traces',220, [('Below onset: all three proteins settle',True),('Above onset: recurring release and repression',False)]),
        'Match neuronal time traces to their phase portraits':('p4-neuron-panels',238,[('Neuronal time traces: rest, firing and elevated balance',True),('Neuronal portraits: geometry explains the same traces',False)])}
    if title=='Derive the balance before interpreting a Hopf candidate':
        body+=r'\par\medskip\small An exactly equal-protein start stays on the symmetric line, even when the oscillatory modes are unstable. Use an asymmetric start to test the instability.'
    if title in crops:
        stem,half,panels=crops[title]
        for subtitle,upper in panels:
            suffix='row1' if upper else 'row2'
            caption='Left to right: $I=0,0.5,1.6$. Same initial states, solver and state axes; all quantities are dimensionless.' if stem=='p4-neuron-panels' else ('At $\\alpha=1$ and $3.5$, all three protein traces overlap after settling.' if upper else 'At $\\alpha=4.2$ and $10$, recurring protein peaks occur in sequence; axes and simulation protocol are matched.')
            panel=r'\centering\includegraphics[width=.98\textwidth,height=.68\textheight,keepaspectratio]{'+stem+'-'+suffix+r'.pdf}\par\smallskip{\small '+caption+'}'
            parts.append('\\begin{frame}{'+subtitle+'}\n'+panel+'\n\\end{frame}')
    else:
        parts.append('\\begin{frame}{'+title+'}\n'+body+'\n\\end{frame}')
(root/'src/p4-expanded.tex').write_text('\n\n'.join(parts)+'\n')
s=(root/'src/p4-coursework-skills-clinic.tex').read_text()
closing=(root/'src/common/closing.tex').read_text()
core=s.split(r'\DRAGGONBeginExtras')[0]
count=3+closing.count(r'\begin{frame}')+core.count(r'\begin{frame}')+sum(x.count(r'\begin{frame}') for x in parts)
s=re.sub(r'\\renewcommand\{\\MainSlideTotal\}\{\d+\}',lambda m:r'\renewcommand{\MainSlideTotal}{'+str(count)+'}',s)
(root/'src/p4-coursework-skills-clinic.tex').write_text(s)
