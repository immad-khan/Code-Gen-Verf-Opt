
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import maxAverageOfPath as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E9J8u**5I%f)ToO^794Qp35Dhh=q6jGxDL;S;rM4(ia7x2ZNQ-Ddg8z_)G)NIN5mG1uLP>OhNFYQjh;%_pkp|d@y|cE*UhnO4d#hXP<m5cx%-Y`Z`19ks4;qce&1UzC|L1;FWM1&qBS8jb6G1i}WMgsJq@Q(yuiliOv3I*cn!UTMS?n|gvNIW%wSp|L*qMkewgkkR28-7)i?K1#?#xJLqp~Rh@n*o{JZ6zd6^+W`2P7=E;zxz8z7?i9#G=;-Ky8sl+U?Xb*5C=LW4g9d=Kb{(d-gO)Z?`jBBuE*}RYz*F=u}6OwwpyFvPAXdueNqkq+M7UT8l$tyNFFYYu^*3KIvuLhrca2zD?&=C;EO&WYM#UWT!v@dwgTX{~SYG#zls~BM&c0%I<~fWC8I|a0~gXu9N3oImH`_Xk%qgW0}g0b1W01$n~w#5~XZ@=b``k<obq)Y#S*P{fSwmh&EQ1F)A4?_Vdo6lW2xAw^rLDr;O9<I3Y6iZ7RdKS`fCrw=}o9eq{7O*AWd-RqMG)k(sLkRUR=M+oX5=58D6fqumk#67dh_)3#oVYyxW2;PdI5O#H=Krn8Nf$Q=4Ms%;JK7tFqV4wKQ7i1c590=Bi*eYw{CVH_3NnXooP7+C?>E=j8MHf#igvEl?Q=ym^NoDE$2-NMF<^Qhvf)q?2rsIrQ|VrU@(9(CXUmw0a#=<yzFbL?RS3UohJMl<I0B}rK)B>AXk$Uda@c3y$rOAbs7oPNY`?8U*x^Mj4VY&Rt`R2$y6^1NDOs5IDlFGycAaY&h0*WkXv?0T4fJM=ziJ3OxjyMQ^9yy(;SX${T;X6-PY8(E4Hyhw>sou%YCN%{jPNrxCaRLCSPRv;L$k(Vk<nc@Wcy4ASak+mxZVaxtnXK(4$zUEkz`>POv;I!Mwm_l43!OsUT<-7a44m+V3tsgO*z7uL((?JL*Ny_Kdk9p1;<T5>4+E*W-t<Zy7W2iLP@llY@v(KxG2AqBdtIRRrug17u1qfRWx75Bn?3<8c1^T@J>_!5{2J#B{?Do?>uTt4gAp)H<5s^XfC|~s`I4!bFV<fU&tBsNxdvx{W_LKdd>uwvkY^I1@YYbR}@3!?Y7KenL=qV*hb$+hQq>2v2!D>PHYHi=XDvg&|V5edbeg?N^-0h-rhH-)#+%MR6?@qb01(QcfQqG}!MxF)jYZoifxh1wI03I&)`>5gAY_KJ;`N83An-nXs-GqQDXDQ?3<I)&~7v)aC)=E`?@Y!a^xO!?!S%Ct5Y$<E)_`j?-RqZRm_+=L;U@Ku`E**N26f4m8u#G#cMxHe&DQ9r6u-#zgYATg24qnRZ`pdq*iM4+4(yXUJ*ho^ic7rDqH&Y@eHfhx0e!=`E=b3R#%T!Jsc>|TE-j~WVwNsmhxX*^IAE1udyr(ec8r%n%pO(MI_!06J6JfVn5V1<dPN%V8Y8M#&8;ik~Th-|iJn`#XjUQn<D5g2v+)u*`;hc8M{%asC)Kv?jpX=M(3Bk5n5WSrk$Ay^HE>S9WDY18gT)2leR}8|Uuy|qgJqV)&v0WL6ey)k_0KxWVQ!+McIDRYp%#{_`qx$ed#IA|)UK2sgmLyI6)w1h8OZ*?_5uWR*5iL<FPQ8u4as)Eyc=zWtW>NnDiBLw=')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_maxAverageOfPath(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
