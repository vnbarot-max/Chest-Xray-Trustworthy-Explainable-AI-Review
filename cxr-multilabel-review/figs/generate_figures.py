import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon
plt.rcParams.update({"font.family":"DejaVu Sans","savefig.dpi":300,"figure.dpi":300})
NAVY="#1f3b5c"; BLUE="#2e6f9e"; TEAL="#3f8f8a"; GREY="#5c6670"
LBLUE="#dce8f2"; LTEAL="#dcefe9"; LGREY="#eceff2"; SAND="#f3ead9"
def box(ax,x,y,w,h,t,fc,ec,fs):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=0.45",fc=fc,ec=ec,lw=0.9,zorder=2))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs,zorder=3,linespacing=1.3)
def arrow(ax,x1,y1,x2,y2,color=GREY,lw=1.0):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=9,lw=lw,color=color,zorder=1,shrinkA=0,shrinkB=0))

# ---------------- FIG 1 ----------------
fig,ax=plt.subplots(figsize=(7.2,4.5)); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off")
rows=[(78,"Inputs"),(56,"Labels"),(33,"Modelling"),(10,"Evaluation")]
for y,label in rows:
    ax.add_patch(Rectangle((8.5,y-3.5),90.5,16.5,fc=LGREY,ec="none",zorder=0))
    ax.add_patch(Rectangle((1,y-3.5),6.2,16.5,fc=NAVY,ec="none",zorder=0))
    ax.text(4.1,y+4.75,label,rotation=90,ha="center",va="center",color="white",fontsize=8.4)
box(ax,10,78,27,9.5,"Chest radiograph\nimages",LBLUE,BLUE,9.0)
box(ax,40.5,78,27,9.5,"Free-text\nradiology reports",LTEAL,TEAL,9.0)
box(ax,71,78,27,9.5,"Structured labels\n(entities, boxes)",SAND,"#a8802f",9.0)
box(ax,10,56,20.5,9.5,"Manual\nannotation",LBLUE,BLUE,8.0)
box(ax,32.5,56,20.5,9.5,"Rule-based NLP\n(NegBio, CheXpert)",LTEAL,TEAL,8.0)
box(ax,55,56,20.5,9.5,"Learned labelers\n(CheXbert, RadGraph)",LTEAL,TEAL,8.0)
box(ax,77.5,56,20.5,9.5,"LLM-assisted\nextraction",SAND,"#a8802f",8.0)
box(ax,10,33,27,9.5,"Image-based\nCNN / ViT / SSL",LBLUE,BLUE,9.0)
box(ax,40.5,33,27,9.5,"Text-based\nreport supervision",LTEAL,TEAL,9.0)
box(ax,71,33,27,9.5,"Multimodal\nvision-language",SAND,"#a8802f",9.0)
box(ax,10,10,20.5,9.5,"Discrimination\nAUROC, AUPRC, F1",LGREY,BLUE,7.8)
box(ax,32.5,10,20.5,9.5,"Calibration and\nuncertainty",LGREY,BLUE,7.8)
box(ax,55,10,20.5,9.5,"Robustness,\nfairness, shortcutting",LGREY,BLUE,7.8)
box(ax,77.5,10,20.5,9.5,"Clinical validation\nand deployment",LGREY,BLUE,7.8)
for x in (23.5,54,84.5): arrow(ax,x,78,x,65.9)
arrow(ax,54,56,54,54.2)
ax.plot([23.5,84.5],[53.8,53.8],color=GREY,lw=1.0,zorder=1)
for x in (23.5,54,84.5): arrow(ax,x,53.8,x,42.9)
for x in (23.5,54,84.5): arrow(ax,x,33,x,19.9)
plt.tight_layout(pad=0.15); plt.savefig("figs/fig1_framework.png",bbox_inches="tight",facecolor="white"); plt.close()

# ---------------- FIG 2 ----------------
fig,ax=plt.subplots(figsize=(7.2,5.2)); ax.set_xlim(0,100); ax.set_ylim(12,98); ax.axis("off")
def pbox(ax,x,y,w,h,t,fc="white",ec=NAVY,fs=8.4):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.003,rounding_size=0.6",fc=fc,ec=ec,lw=0.9,zorder=2))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs,linespacing=1.28,zorder=3)
def stage(ax,y,label):
    ax.add_patch(Rectangle((1,y-0.5),7,10,fc=NAVY,ec="none"))
    ax.text(4.5,y+4.5,label,rotation=90,ha="center",va="center",color="white",fontsize=6.4,linespacing=1.1)
pbox(ax,12,87,48,8.5,"Records identified from databases\nPubMed (n = 2,008); Crossref, arXiv and\ncitation snowballing (n = 53)",LBLUE)
pbox(ax,67,87,31,8.5,"Records removed before\nscreening: duplicates (n = 4)",LGREY)
stage(ax,87,"Identifi-\ncation"); arrow(ax,60,91.2,67,91.2)
pbox(ax,12,69,48,8.5,"Records screened at title and\nabstract level (n = 2,057)")
stage(ax,69,"Screening"); arrow(ax,36,87,36,77.5)
pbox(ax,67,66.2,31,12,"Records excluded (n = 1,849)\nnot CXR-specific: 494\nout of scope: 1,241\nreview/editorial: 79\nsingle-disease: 35",LGREY,NAVY,fs=7.7)
arrow(ax,60,73.2,67,73.2)
pbox(ax,12,51,48,8.5,"Records assessed for eligibility\n(n = 208)")
stage(ax,51,"Eligibility"); arrow(ax,36,69,36,59.5)
pbox(ax,67,50,31,9,"Eligible but retained only for\nbibliometric mapping (n = 168)",LGREY)
arrow(ax,60,55.2,67,55.2)
pbox(ax,12,33,48,8.5,"Studies included in qualitative\nsynthesis (n = 40)",LTEAL,TEAL)
stage(ax,33,"Included"); arrow(ax,36,51,36,41.5)
pbox(ax,12,15,86,10,"Sub-synthesis:  image-based (15)  |  text-based (4)  |  multimodal (11)\ndatasets, benchmarks and other (10)",LTEAL,TEAL,fs=8.2)
arrow(ax,36,33,36,25)
plt.tight_layout(pad=0.15); plt.savefig("figs/fig2_prisma.png",bbox_inches="tight",facecolor="white"); plt.close()

# ---------------- FIG 3 ----------------
fig,ax=plt.subplots(figsize=(7.2,4.5)); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off")
ax.add_patch(FancyBboxPatch((31,87),38,9,boxstyle="round,pad=0,rounding_size=0.4",fc=NAVY,ec=NAVY,zorder=2))
ax.text(50,91.5,"Multi-label CXR classification",ha="center",va="center",color="white",fontsize=10.2,fontweight="bold",zorder=3)
branches=[(2,"Image-based",LBLUE,BLUE,["CNN backbones\n(ResNet, DenseNet)","Attention and\nlocalisation","Label-dependency\nand GCN models","Imbalance-aware\nlosses","Self-supervised\nand semi-supervised"]),
          (34.5,"Text-based",LTEAL,TEAL,["Rule-based\nreport parsing","Neural report\nlabelers","Graph-based\ninformation extraction","Report generation\nas supervision","LLM-based\nannotation"]),
          (67,"Multimodal",SAND,"#a8802f",["Contrastive\nimage-text pretraining","Knowledge-enhanced\npretraining","Temporal and\nstructured grounding","Generative\nfoundation models","LLM / agentic\ninterpretation"])]
for x,label,fc,ec,leaves in branches:
    box(ax,x+1.5,73,29,8,label,fc,ec,9.6)
    ax.texts[-1].set_fontweight("bold")
    arrow(ax,50,87,x+16,81.4)
    for j,lf in enumerate(leaves):
        box(ax,x+1.5,58.5-j*11.6,29,8.6,lf,"white",ec,8.0)
        arrow(ax,x+16,73-j*11.6+0,x+16,67.1-j*11.6)
plt.tight_layout(pad=0.15); plt.savefig("figs/fig3_taxonomy.png",bbox_inches="tight",facecolor="white"); plt.close()

# ---------------- FIG 4 ----------------
yrs=[2015,2017,2018,2019,2020,2021,2022,2023,2024,2025,2026]
cnt=[1,6,11,31,133,325,398,293,223,260,320]
fig,(a1,a2)=plt.subplots(1,2,figsize=(7.6,3.2),gridspec_kw={"width_ratios":[1,1.12]})
a1.bar([str(y) for y in yrs],cnt,color=BLUE,width=0.68,edgecolor="none")
a1.set_ylabel("Records per year",fontsize=9.2); a1.set_xlabel("Publication year",fontsize=9.2)
a1.tick_params(labelsize=8.2,rotation=45); a1.set_title("(a) Growth of the CXR-AI literature",fontsize=9.6,loc="left")
a1.set_ylim(0,470)
for s in ["top","right"]: a1.spines[s].set_visible(False)
fam=["CNN baseline","Attention /\nlabel dependency","Self-supervised","Vision-language","Foundation\nmodels"]
lo=[0.74,0.80,0.85,0.85,0.88]; hi=[0.85,0.87,0.92,0.94,0.95]; cols=[BLUE,TEAL,"#6a9fbf","#a8802f",NAVY]
for i,(l,h,c) in enumerate(zip(lo,hi,cols)):
    a2.plot([l,h],[i,i],lw=7,color=c,solid_capstyle="round",alpha=0.88)
    a2.text(h+0.006,i,f"{l:.2f}–{h:.2f}",va="center",fontsize=7.8,color=GREY)
a2.set_yticks(range(len(fam))); a2.set_yticklabels(fam,fontsize=8.2); a2.set_xlim(0.70,1.005)
a2.set_xlabel("Reported mean AUROC (indicative)",fontsize=9.2); a2.tick_params(axis="x",labelsize=8.2)
a2.set_title("(b) Discrimination by approach family",fontsize=9.6,loc="left")
for s in ["top","right"]: a2.spines[s].set_visible(False)
a2.grid(axis="x",lw=0.4,color="#d9dde1"); a2.set_axisbelow(True)
plt.tight_layout(pad=0.6); plt.savefig("figs/fig4_comparative.png",bbox_inches="tight",facecolor="white"); plt.close()

# ---------------- FIG 5 ----------------
fig,ax=plt.subplots(figsize=(7.4,3.9)); ax.set_xlim(0,100); ax.set_ylim(0,88); ax.axis("off")
steps=["Unified label\nontology and\nbenchmarks","Report-grounded\nmultimodal\npretraining","Uncertainty-aware\nmulti-label\nprediction",
       "Causal and\nshortcut-resistant\nmodels","External\nvalidation and\nfairness audit","Human-AI\ncollaboration and\ncontinual learning"]
xs=[10,25.6,41.2,56.8,72.4,88]
ax.plot([xs[0],xs[-1]],[70,70],color="#cbd2d9",lw=1.8,zorder=0)
for x,(n,t) in enumerate(zip("123456",steps)):
    ax.add_patch(Circle((xs[x],70),4.6,fc=NAVY,ec="none",zorder=2))
    ax.text(xs[x],70,n,ha="center",va="center",color="white",fontsize=9.2,zorder=3,fontweight="bold")
    ax.text(xs[x],54.5,t,ha="center",va="center",fontsize=7.9,linespacing=1.4,zorder=3)
ax.add_patch(FancyArrowPatch((88,43.5),(10,43.5),arrowstyle="-|>",mutation_scale=9,lw=0.9,color=GREY,
             connectionstyle="arc3,rad=-0.10",linestyle=(0,(3,2)),zorder=1))
ax.text(49,32.5,"continual refinement from deployment evidence (new labels, errors, distribution shift)",ha="center",fontsize=7.4,color=GREY,style="italic")
ax.text(2,23,"Cross-cutting enablers",fontsize=9.0,color=NAVY,fontweight="bold")
en=["Open, de-identified\nmultimodal corpora","Standardised\nreport-label schema","Compute-efficient\nand federated training","Regulatory-grade\nevaluation and reporting"]
for i,t in enumerate(en):
    ax.add_patch(FancyBboxPatch((2+i*24.5,3),22,14,boxstyle="round,pad=0,rounding_size=0.6",fc=LGREY,ec=GREY,lw=0.8,zorder=2))
    ax.text(13+i*24.5,10,t,ha="center",va="center",fontsize=7.6,linespacing=1.4,zorder=3)
plt.tight_layout(pad=0.15); plt.savefig("figs/fig5_future.png",bbox_inches="tight",facecolor="white"); plt.close()
print("ok")
