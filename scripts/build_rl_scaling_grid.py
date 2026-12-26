from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
PANELS = [
    ("Coding Experience",
     [0.12, 0.25, 0.37, 0.40, 0.50, 0.47, 0.49, 0.65, 0.60, 0.59, 0.54, 0.64, 0.62, 0.64, 0.72, 0.85, 0.60, 0.90, 0.81, 0.78, 0.89, 0.88],
     [0.15, 0.12, 0.10, 0.14, 0.13, 0.14, 0.27, 0.34, 0.48, 0.60, 0.70, 0.80, 0.88, 0.80, 0.77, 0.73, 0.68, 0.60, 0.55, 0.50, 0.52, 0.53]),
    ("General Tool Use",
     [0.05, 0.12, 0.15, 0.23, 0.31, 0.38, 0.40, 0.58, 0.60, 0.66, 0.73, 0.74, 0.81, 0.80, 0.89, 0.90, 0.92],
     [0.15, 0.18, 0.19, 0.22, 0.27, 0.34, 0.28, 0.24, 0.42, 0.39, 0.41, 0.56, 0.65, 0.79, 0.58, 0.82, 0.77]),
    ("Web Development",
     [0.16, 0.28, 0.31, 0.34, 0.28, 0.15, 0.31, 0.28, 0.60, 0.51, 0.66, 0.78, 0.82, 0.69, 0.64, 0.88],
     [0.57, 0.55, 0.26, 0.55, 0.61, 0.11, 0.60, 0.16, 0.38, 0.85, 0.86, 0.88, 0.81, 0.88, 0.90, 0.86]),
    ("Agentic Search",
     [0.18, 0.16, 0.38, 0.35, 0.76, 0.53, 0.61, 0.67, 0.73, 0.58, 0.51, 0.84],
     [0.31, 0.35, 0.36, 0.73, 0.52, 0.62, 0.55, 0.60, 0.67, 0.74, 0.83, 0.66]),
    ("Professional Workflows",
     [0.34, 0.48, 0.11, 0.18, 0.25, 0.28, 0.80, 0.76],
     [0.25, 0.20, 0.22, 0.28, 0.35, 0.48, 0.70, 0.87]),
    ("Office Deliverables",
     [0.18, 0.45, 0.51, 0.20, 0.26, 0.35, 0.50, 0.77, 0.84],
     [0.14, 0.09, 0.11, 0.22, 0.26, 0.36, 0.49, 0.62, 0.91]),
    ("Agentic Chart Understanding",
     [0.10, 0.24, 0.43, 0.26, 0.42, 0.42, 0.54, 0.72, 0.68, 0.79, 0.90, 0.87, 0.88, 0.83, 0.91],
     [0.22, 0.28, 0.32, 0.37, 0.48, 0.58, 0.66, 0.71, 0.74, 0.79, 0.82, 0.81, 0.80, 0.80, 0.81]),
    ("Agentic Visual Puzzles",
     [0.17, 0.34, 0.09, 0.35, 0.43, 0.48, 0.46, 0.58, 0.72, 0.82, 0.80, 0.89, 0.92, 0.86, 0.94],
     [0.09, 0.18, 0.17, 0.29, 0.46, 0.65, 0.76, 0.71, 0.78, 0.85, 0.81, 0.80, 0.81, 0.78, 0.80]),
]

# Run python draw.py with NumPy and matplotlib. Lato is optional.
# Source: Xplore-LAB blog, scripts/build_rl_scaling_grid.py (2b3ab6d).
# Illustrative coordinates only. No calibration to actual steps or FLOPs.
plt.rcParams.update({'font.family':['Lato','DejaVu Sans'], 'pdf.fonttype':42,
                     'svg.fonttype':'path','text.color':'#182D42'})
blue, orange = '#115B9F', '#C55319'
styles = [dict(color=blue, lw=2.1), dict(color=orange, lw=1.85, ls=(0,(3,1.6)))]
output = Path.cwd()
if "__file__" in globals() and Path(__file__).name == "build_rl_scaling_grid.py":
    output = Path(__file__).resolve().parents[1] / "img" / "figures"
output.mkdir(parents=True, exist_ok=True)

def draw(split):
    fig=plt.figure(figsize=(13.2,5.9), facecolor='white')
    fig.text(.042,.935,'RL scaling across tasks',size=18,weight='bold',va='center')
    handles=[Line2D([],[],**s) for s in styles]
    labels=['Score','Average steps'] if split else ['Score  (left)','Average steps  (right)']
    fig.legend(handles,labels,loc='center right',bbox_to_anchor=(.97,.934),
               ncol=2, frameon=False, fontsize=12, handlelength=2.6)
    fig.add_artist(Line2D([.042,.958],[.895,.895],transform=fig.transFigure,color='#BCCAD4',lw=.8))
    for i,(name,score,steps) in enumerate(PANELS):
        assert len(score)==len(steps) and np.isfinite([score,steps]).all()
        row,col=divmod(i,4)
        left=.043+.235*col
        y=.526-.392*row
        w=.211
        fig.text(left,y+.309,chr(97+i),size=14,weight='bold',color='#587184')
        fig.text(left+.018,y+.309,name,size=11.25,weight='bold')
        x=np.linspace(.03,.97,len(score))
        for k,vals in enumerate([score,steps]):
            if split:
                ax=fig.add_axes([left,y+.156*(1-k),w,.133])
            elif k==0:
                ax=fig.add_axes([left,y,w,.284])
                first=ax
            else:
                ax=first.twinx()
            ax.set(xlim=(0,1),ylim=(0,1.02),xticks=[])
            ticks=[0,1] if split else [0,.25,.5,.75,1]
            ax.set_yticks(ticks)
            ax.set_yticklabels([f'{v:g}' if v in [0,.5,1] else '' for v in ticks])
            ax.tick_params(length=0,pad=5,labelsize=10,colors=styles[k]['color'],
                           labelleft=col==0 and (split or k==0),labelright=col==3 and k==1 and not split)
            for spine in ax.spines.values():
                spine.set_visible(False)
            if split or not k:
                ax.grid(axis='y',lw=.75,color='#DAE2E9')
                ax.set_axisbelow(True)
                if split:
                    ax.axhline(.5,color='#E6EDF1',lw=.7,ls=':')
            ax.plot(x,vals,**styles[k])
            ax.plot(x[-1],vals[-1],marker='s' if k else 'o',ms=5.2,
                    mec='white',mew=.75,color=styles[k]['color'])
    fig.text(.5,.044,'Increasing RL FLOPs  →     ·     Illustrative data, both metrics on a 0–1 scale',
             size=11.5,ha='center',color='#455D70')
    for fmt in ('png','svg','pdf'):
        fig.savefig(output / (("rl-scaling-split" if split else "rl-scaling-grid")+"."+fmt),dpi=300)
    plt.close(fig)
if __name__=='__main__':
    for split in (False,True):
        draw(split)
