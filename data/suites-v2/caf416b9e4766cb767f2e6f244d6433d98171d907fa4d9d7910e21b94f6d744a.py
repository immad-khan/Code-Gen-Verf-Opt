
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_aggregate as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02zUuYCZ7|-tJk4Ei@NSX)Hh;1-2(wY*mArE@~X?v*H)?zge?HNz*^qMQvDB41cg8E<(p(5ByDYUfMzO+zE3&AI)FE#;NUz$ScgMlr5Xau47VBGI^H<_7lW_IRw?(ikI*_)Z~`+nd5Z*IEW)YR1DO*_HIa0@)U50~VQ=SREt7YpV5sDChgxAgV=p?tAxTcunsobulcUoP8Q7%PyjJ*AOirTm`XCfNSIX#2kEOX3C}{_nw`ohk<UMJGHjWZ+rB_72hZr$Pqc!+$x6fp*aeD}@ZK7HnTH*iJGb1FL|6oiqcj;p&#H<<dyO-y8ntWh;k>7e2RbE9ObLR3Ph^l|$6Z47YM^NDR>N$7x~?bHwD_++48ix!`39p2a+o?gdKzSJf>to^FQUs(2azo<^kr(8SaLFe}#yR}#R;|C}balsO_p9nmWxwmpBMbT}p!?ei!^4s-hk>3#l52A?w&y^ZWX{|ZAd8w&6esHW&(d$ph%0zO?`WlQhP!Ahy(-v(-fG&NUXjGSp60r{`drrB)DA}#ST;Gvu5p{;I~PM<=?knkz>NJC9NO0P(vAQG=S4_<XgfT9<WGjQPE#0bVH?;?=BVNrQ1b7cX(iqvN@LeesRfix*}lJ>3TYM7ur<vI%DiyDLu^7QXPh}UQ#QnI455cW)-l?lX3WRe&`WgNPR(4|tqe8`uHM{c9IlW0HH=dVpe`dwr{i!8aO-vdXlO?K01Sa(?fd6Efpkl#a)yNPx~{zdW|=L-g0GMhfMYS?nb{r^C0V<L1aLwy9O9Tg-@GlS<&ZE>_KMB+)m5vLRSJCX?w_h+Q~Gv~YmINwZj?ufBp<M4`3nO)p$C0?kEmd`kRZgFH9BYj8@Qu8K%sT@2u?@dT*Ogu(t0IjtZTU7A`DQdIB$CsA$7S37C7Cn2nQycC=1|U?bK|T0}%$Cz@N~M`$q#3CT32;c$TO2_U3d`$SC`7Wo<M5$5v8GX-S92wL!r==V>m4o0ar>B#mh7fhay@L7v4xdc0X=dWT<a%C%Sh6s5+<#T1JOP~8*OLI@G&SQTZ_NtQbb1b3Gz4N+C(==eTf{bA+ev?MZT3qezljIw6;G0i3^D&^v#AR@G~-%#6f_5{dfz-{Wz0kD>{7&la_u#DrZ~KUqy*?5*+PQI&r4NkM`o<WNuc6tjsvt9|(%XmS#%W(f~SB76+}2&oYOQe}LzlC?+*v0`LH3saR96P|sCrtfuCWu54mVQ)+i*t)aQMajRHWt_TSE|Ivh&G0UFxoKJH`R=bk?PiK;PWRDG?uHAZ}U8i^AI;j_=){s!w_^+DA!56_EW{pTm4$q19@mVDc8f$jy<WVe&yAX<=p<2j3bcFG!UD@Qgd?OH{VXyt<vc_93-;6HC9#i+e8v!v2R`{^Vv~5-04W4wBov?16<?#E^)ylf_7jZk14I~Mhb3pQG+GUnBDq`2#mt6vub5bv_4g2Jh=o*my%wkEz*jKg^${5vg-=NUYtP|*!gMsf*JcuS}t>MCW-H(X2bbw%YI6@yuCXk0Ul8gD)0&!uibXir#(3x`iYZsdrQLJ&HDOt?KpL+SosB4W$N47O1%SqN6V|>v9e%t9JK^y%y<eHT@s&besj_(5_e;ZXN+6^_5+VPC1fOfi3R^~P@^{)wJ7tqT+-eu@XnNdqa?I4}#*fjH_Y9Xj`7s*K0<!MdJ%<k<)(}MM$#NllW;`)*5+ZibYl|`c~iNWCP(iW`=uZBlzM%h;YmrQ+9O4!fGl=jF>xsC&Dru{nr_!1+0tIwuCCg6fj-s1;Ki>1=lt$;!P@UADDG+7_1p=|I0$_CMd6knc-?o-dmwyXQwv$F6~tHium<A^VtKa%78nb~>WC70)kKL(2eD!T')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_aggregate(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
