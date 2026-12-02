
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import polar_rect as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$`c~I1L6b?5mu!3v>XK*+~Es9kNDhNnacA*|nO6moQI|z|eIf@sGomNE@sYRt$IjV>#R>U4UsCBW5)FK{$+=CQRk$ND9fE@j8LK3pw{U!Vnc6RdRy}b8*-+RAp*nl92okoK?_}8u>zi7(8P`6XZ5#mpT;=Wg<TKM@_9$U$85SdP($Z<+uk(*=`7)t<kDBy!)smBvbD-_Sp39wJAe5)GRK2Clyrhs*iby_<L=Aiid!QaRES$9By@^51W>{Jni{-7E-0{#?%Z#{7H8J^e&Ydusoa99ZtLAimk2GoTB-g8X~&C2QZz#myVCMDLX%TxmeETBTF{Wnwtg)CrxcgFF}t!gNKp(i6QI#Nq@#P%WiI|?aa*D9&!^jZTHcRYMEOBSUGN!5S~%Z}K)tRf{vf<S;m7LY8CHp-(oCe(#wPGoa=LZ1;IpaBc$A5cGU<x)Kqe^_Pc-t09Dsj7gLssaIE?T`b*szGTP;4U#Apa~23-r<G5G!+2T#_x^!%wvE9sK`}aK3tW*Uf5$Q;?+Y~l9@J$7+1Tvs^uwHsto1ms=BRe4$@20R^1LF7*ka`VnhupN|x!W21+ocs(@I=pga=Yc=9gbZtHe$i!dA1fH1~dNi~i5D!=^$Rn6X+<AXv%K*W0E;Ph`652~&v(Q~GnCrfViC4LQx(pTzL7WfWQ6f#w7ge50azN)~K8kFky3#($K*<VxkdAyngM0*hWM@$zaO%kY3Q3;QV5<o@~P5BcN8*loc_$#a1d$l_`y;Pz3x_mS!FJ{;P6_K<=3lxtjJQd_DR^u=zOsN_;7(=`yyP~;m!%4y<NSc^J@5uLRSFHxzt1;Z%-pWCSJN=Ve@$)!$8Swx^Y+~NUCKSc{zu#h$UI}q-q9#o9T^fUbxq+FZcz7_<SaM&73rKU6t|;e_!Bf@hEOIpF%kUAI>1<K$Xv+T6T8D4h0d=&6<b?V(Lr8#0*p@MRpXz0SY(8y=U*)-N^fw2QvfLXsJkNs|Fs5YQkG2FtHCtq?hthU&rTAB;%c+ox684EHo%IkY$=kpXn;f84e5^u%jP)4uE+ZaN!kB0@Tdp6w7M#4J7h;72tocAnX#$VILXI+8N}lsF3m<3!DfQ(Knd&t{(qxpuqM7*N>V>{e3sBtVjHy@0RfsY$CF><8)d*8#oGqZQxULHK;n5C)o(xA5hxa_Ye`y&XU=@o1qWa>MmQJ8R(OTi95eBd!BVbjQyi3A^0C<Vt^j4chAYe+#!~<lR7RO%(16lds{<tHe9hP#9JmnfHa+aol*WIC|eBQN^Wmb9tsD9+vAZ78X7opp_A@9nNf%-r^z^wXB+f-*~zU^TKPmp?N@Fhd=u8o^lU+7GORoRv;vytp$<tG5~<3H7qSzLpyE4Ij3)3V>!W86C#MD!irF7(s+0P!FB0gfqBVUUrFf$=9OZaX(9;e?=wYfq&k((iaE!z@QAf$gb;MoTH+(C!UCglPiq&W^OWH?0uHBzhE3lwvc<Z>PIS>R&JulNV|1I1usKJ}OyK3p8<!(YgaPx^6+XtH=t{64GmFppm!PuETRcnoix1>>Y4OOUOl#W)FP=SW|pbjHScaBSgmTJM>A8b8TrSE^3J4Nsjytpb4^2P<sS>p(vC5c>VMNPaaCalpM;)-MovdKy1Hd&Q_3KGG4@T`Ev~=XU<~a0h;2JboVzfVat1pDcyY_`<;MAc=E1ge5^BLVqV74NOy&Fg)fbgw|9f;cBCztKX4b4E~6Nh_pWV;F12+L^JowLJT~}R)jnq#zG!O+_SACp0Y^FlFD!{#gyLREi?~CV>%<;bOTGJ(P7PP75Tt%EB>T{DjMF9V(8s8TBcVIK1+M?J;<_}q2)4T~NB)0s<28&cS#xI1v-u*AO+e_UXRePt?+g(-F1qC$zP$icxjL^m#Ik6#NVDR*E>;zRD!;~c-DS0~B3V<UCV+43_qqR>0e~wKf~4)4Tt|L}S(-cdpZ-@5Fw1c7rs6X_FlOn$jga2(Tp*)AkXAau^GHjCH}5@yUI$#>y)Lh_@a4m(-4})W%YU1z;24!DbtVO}g(yBZ-gRrN09LFomGl=ux%<mZ^%;2$fl{j}WaMo%)|p|!PAGn|tUL<a4?BwFHVU2B&T>(Z;}yHV@rpe_43iwAW6s)hxd+4P)ToW#zWIRDv(`_#eegb{&rD?hEhB9XZk}Z1JClnA+0|Ys9#XP$;|wi`!IO(7J&V3r{`y?KA>ekhNu1AN=n<MwlP#inJXzsA`J=f09uALY2tps)FWdZ-@U8?_q*~VWqaCB^yQ8xUl3~9uR4SPYynbIG+Cr-+<$#r6)>OGa_twvIDuc<-mZIWWo;$^VhF0-Z')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_polar_rect(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
