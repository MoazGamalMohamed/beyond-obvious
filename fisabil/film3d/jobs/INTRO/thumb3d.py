"""The picture for the introduction's thumbnail: Ziad and Burghi welcome you, Proton and Electron beside them."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import intro as I, atoms as A, kit as K
def s(S,T):
    f=I.s_hello(S,T); t0=T.w(4)-.25
    A.atom('P',(.80,.26,.68),I.PI+.42,.205); A.atom('E',(-1.02,.20,.64),I.PI-.46,.205)
    K.light("AREA",(-1.6,1.9,2.2),16,(1,.93,.84),.6,(-1.1,.3,1.1))
    def an(t,lt,u):
        f(t0+lt,lt,u)
        A.pose('P',1.,hands=((-1.12,-.30,.85),A.REST[1]),look=(-.2,.05),lid=.36,brow=.12,point=((-.25,-.2,1),None))
        A.pose('E',1.,hands=((-1.12,-.30,.95),(1.12,-.30,.95)),look=(.1,.1),grin=.95,wide=.4,lift=.6,brow=.15,hop=.30,point=((-.3,-.15,1),(.3,-.15,1)))
        I.cam((.02,1.80,1.47),(-.06,0,1.34),22.5)
    return an
def shots(T): return [dict(t0=0,f=s)]
