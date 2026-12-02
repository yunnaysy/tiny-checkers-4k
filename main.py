t=bytes
f=True
e=enumerate
d=tuple
P=False
W=None
V=len
U=min
A=range
import json as g,os,sys,urllib.request as h
u=os.environ.get('MAKEFUN_ENV_URL')or sys.exit()
def i(p,d):A=h.Request(u+p,data=g.dumps(d).encode());return g.load(h.urlopen(A))
v='abcdefgh'
w='.bBwW'
F=A(4)
Q=F,(0,1),F,(2,3),F
x=(1,-1),(1,1),(-1,-1),(-1,1)
H=[[-1]*4 for A in A(32)]
j=[[-1]*4 for A in A(32)]
for D in A(32):
	E=D//4;G=D%4*2+E%2
	for X in F:
		k,l=x[X];M=E+k;N=G+l
		if 0<=M<8 and 0<=N<8:H[D][X]=M*4+N//2
		M+=k;N+=l
		if 0<=M<8 and 0<=N<8:j[D][X]=M*4+N//2
y=[v[A%4*2+A//4%2]+str(A//4+1)for A in A(32)]
z=[W]+[[d(H[A][B]for B in Q[B]if H[A][B]>=0)for A in A(32)]for B in A(1,5)]
A0=[0,0,2,5,9,15,24,0]
Y=[0]*32
Z=[0]*32
for D in A(32):
	E=D//4;G=D%4*2+E%2;O=100+A0[E]
	if 2<=E<6 and 2<=G<6:O+=3
	if G in(0,7):O-=1
	if E<1:O+=8 if G in(2,6)else 4 if G==4 else 0
	Y[D]=O;A1=U(G,7-G)+U(E,7-E);Z[D]=160+3*A1
I=99999
J={}
n=[0]*1024
R=[[W,W]for A in A(80)]
S=0
F=0
C=P
K=0
c=0
b=0
T=[]
B=0
def m(b,s,out,q,p,st,ta):
	E=out;B=ta;F=P
	for G in Q[p]:
		C=H[q][G];A=j[q][G]
		if A<0 or b[A]:continue
		D=b[C]
		if not D or D//3==s:continue
		F=f;b[C]=0;b[q]=0;b[A]=p;B.append(C+32*D)
		if p==1 and A>27 or p==3 and A<4:E.append((st,A,d(B),1))
		else:m(b,s,E,A,p,st,B)
		B.pop();b[A]=0;b[q]=p;b[C]=D
	if not F and B:E.append((st,q,d(B),0))
def o(b,s):
	D=[]
	for C in A(32):
		B=b[C]
		if B and B//3==s:b[C]=0;m(b,s,D,C,B,C,[]);b[C]=B
	if D:return D
	for C in A(32):
		B=b[C]
		if not B or B//3!=s:continue
		for F in Q[B]:
			E=H[C][F]
			if E>=0 and not b[E]:D.append((C,E,(),1 if B==1 and E>27 or B==3 and E<4 else 0))
	return D
def p(b,m):
	global B;A,D,E,F=m;C=b[A];b[A]=0
	for G in E:b[G&31]=0
	if F:C+=1
	b[D]=C;B^=1
def r(b,m):
	global B;D,A,E,F=m;B^=1;G=b[A];b[A]=0;b[D]=G-F
	for C in E:b[C&31]=C>>5
def A2(b,s):
	A=0;E=0;C=0;F=0
	for(D,B)in e(b):
		if not B:continue
		E+=1;G=B//3
		if B==1:A+=Y[D];C+=100
		elif B==2:A+=Z[D];C+=135
		elif B==3:A-=Y[31-D];C-=100
		else:A-=Z[31-D];C-=135
		for H in z[B][D]:
			if not b[H]:F+=1 if G==0 else-1
	A+=C*(24-E)//64+F*2;return A if s==0 else-A
def L(d,a,be,ply,q):
	N=be;A=ply;global K,C;K+=1
	if K>=c:C=f;return 0
	if q>39 or b+A>399:return-S if B==F else S
	O=T;Y=t(O)+t((B,U(q,40)));Z=J.get(Y);g=W
	if Z:
		j,P,G,g=Z
		if j>=d:
			if G==0:return P
			if G==1 and P>=N:return P
			if G==2 and P<=a:return P
	Q=o(O,B)
	if not Q:return-I+A
	if d<1 and not Q[0][2]:return A2(O,B)
	def k(m):
		if m==g:return 1<<30
		if m[2]:return 500000+V(m[2])*1000
		if m in R[A]:return 300000
		return n[m[0]*32+m[1]]
	Q.sort(key=k,reverse=f);E=a;M=-I-1;h=Q[0]
	for(i,D)in e(Q):
		p(O,D);X=0 if D[2]else q+1
		if i==0:H=-L(d-1,-N,-E,A+1,X)
		else:
			l=1 if d>2 and i>3 and not D[2]else 0;H=-L(d-1-l,-E-1,-E,A+1,X)
			if H>E and not C:H=-L(d-1,-N,-E,A+1,X)
		r(O,D)
		if C:return 0
		if H>M:M=H;h=D
		if H>E:E=H
		if E>=N:
			if not D[2]:R[A][1]=R[A][0];R[A][0]=D;n[D[0]*32+D[1]]+=d*d+1
			break
	G=0
	if M<=a:G=2
	elif M>=N:G=1
	J[Y]=d,M,G,h;return M
def A3(b,s,bud):
	global K,c,C,S,F;K=0;c=bud;C=P;F=s
	if V(J)>150000:J.clear()
	D=o(b,s)
	if V(D)<2:return D[0],0
	Q=R=0
	for M in b:
		if M:
			T=100+35*(M%2==0)
			if M//3==s:Q+=T
			else:R+=T
	S=50 if Q>R+100 else 0;U=D[0]
	for N in A(1,60):
		C=P;B=-I-1;G=[]
		for(W,H)in e(D):
			p(b,H);O=0 if H[2]else q+1
			if W==0:E=-L(N-1,-I-1,-B,1,O)
			else:
				E=-L(N-1,-B-1,-B,1,O)
				if E>B and not C:E=-L(N-1,-I-1,-B,1,O)
			r(b,H)
			if C:break
			G.append((E,H))
			if E>B:B=E
		if C or not G:break
		G.sort(key=lambda z:-z[0]);D=[A for(B,A)in G];U=D[0]
		if abs(G[0][0])>I-1000:break
	return U,K
def A4():
	K='plies';I='status';G='game';global T,B,J,a,b,q,s;a=12000000;L=0
	while 1:
		A=i('/game',{})
		if A[I]=='done':break
		J={};s=0
		while A[I]=='your_move':
			D=A['position'].split();T=[w.index(A)for A in D[0]];B=0 if D[1]=='b'else 1;q=int(D[2]);b=A[K];E=A['legal_moves']
			if V(E)==1:C=E[0]
			else:M=max(1,(A['games']-A[G]+1)*60-A[K]//2);H,F=A3(T,B,U(25000,max(5000,a//M)));a-=F;s+=F;L+=F;C=''.join(y[A]for A in(H[0],H[1]));C=next(A for A in E if A[:2]==C[:2]and A[-2:]==C[-2:])
			A=i('/move',{G:A[G],'move':C})
A4()