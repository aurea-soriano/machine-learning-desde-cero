"""Regenera las tres animaciones con NumPy, Matplotlib y Pillow."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from sklearn.datasets import make_blobs, make_moons
from sklearn.neighbors import KNeighborsClassifier
from threadpoolctl import threadpool_limits

destino = Path(__file__).resolve().parent/'figuras'
azul, coral, verde = '#263860', '#dc603c', '#007d79'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,
                     'text.color':azul,'axes.titleweight':'bold','axes.titlepad':14})
def animar(nombre, pasos, pintar, intervalo):
    cuadros = []
    fig, ax = plt.subplots(figsize=(7.4,4.3),dpi=110,layout='constrained')
    for paso in pasos:
        ax.clear()
        pintar(ax,paso)
        fig.canvas.draw()
        cuadros.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert('RGB'))
    cuadros[0].save(destino/f'{nombre}.gif',save_all=True,append_images=cuadros[1:],
                    duration=[intervalo]*(len(cuadros)-1)+[2000],loop=0)
    plt.close(fig)

x = np.linspace(-1,1,32)
y = 1+2*x+np.random.default_rng(4).normal(0,.18,len(x))
A = np.c_[np.ones(len(x)),x]
w = np.array([-1.,-1.])
historia = []
for i in range(35):
    historia.append(w.copy())
    w -= .18*A.T@(A@w-y)/len(y)
def recta(ax,i):
    p = A@historia[i]
    ax.vlines(x,y,p,color='#c2d3dc')
    ax.scatter(x,y,color=verde,s=23)
    ax.plot(x,p,color=coral,lw=3)
    ax.set(ylim=(-2.4,3.7),xlabel='Entrada x',ylabel='Respuesta y',
           title=f'Descenso de gradiente    /    Paso {i:02}    ·    ECM {np.mean((p-y)**2):.3f}')
animar('gradiente',range(len(historia)),recta,120)

X,_ = make_blobs(250,centers=[[-3,-2],[3,-1],[0,3]],cluster_std=.85,random_state=8)
centros=np.array([[-4.,-2.],[-3.,-1.],[-2.,-3.]])
def grupos(ax,i):
    global centros
    d = ((X[:,None]-centros)**2).sum(2)
    g = d.argmin(1)
    ax.scatter(*X.T,c=np.array([coral,verde,azul])[g],s=17,alpha=.75)
    ax.scatter(*centros.T,c=[coral,verde,azul],marker='X',s=210,edgecolor='white')
    ax.set(title=f'K-means    /    Paso {i}    ·    Inercia {d.min(1).sum():.0f}',xlabel='Variable 1',ylabel='Variable 2')
    centros=np.array([X[g==j].mean(0) if (g==j).any() else centros[j] for j in range(3)])
animar('centroides',range(9),grupos,650)

X,y = make_moons(180,noise=.24,random_state=11)
a,b = np.meshgrid(np.linspace(-2,3,200),np.linspace(-1.5,2,150))
def vecinos(ax,k):
    z = KNeighborsClassifier(k).fit(X,y).predict(np.c_[a.ravel(),b.ravel()]).reshape(a.shape)
    ax.contourf(a,b,z,levels=[-.5,.5,1.5],colors=['#cdeee7','#ffe1cf'])
    ax.contour(a,b,z,levels=[.5],colors=azul)
    ax.scatter(*X.T,c=np.array([verde,coral])[y],s=25,edgecolor='white',lw=.5)
    ax.set(title=f'Frontera de decisión    /    k-NN con k = {k}',xlabel='Variable 1',ylabel='Variable 2')
with threadpool_limits(1):
    animar('frontera',[1,3,5,7,11,17,25,35,51,75,101],vecinos,550)
