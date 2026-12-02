
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import minimum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|G#e@s<X9Dl?fp+zf5_8f0I-qf_EGiTykxw|M|342rO&6(L;LA$XLt1o*|&4iV?N^ve+ThtnJOy>manKZE2DW$n;pac{F4`D7(7cpqzYiRMh=e~E&{l0q+ygv?y^EuyN=ll77&$&Z;T`t$E^r73#KSmlG*bLYZ;LEq-@woA?Ie;54yV%A|KJex8KhjN%ngcAvyFI3Y^2O!=ccNw8W&K7q+VC;^{ieZP2&PGx=t-Es-B>zr<ekDFzx`XIT63SqCXkJ#lQ7YfFoAoqOX<vaHy^}ujD>5(<-yA{Z23QS3VE`JQ*l12fh7n|oR65LEE{pA%!ifjjs*&$4Mfx1jJ!vp4U-xyLvV%LGErMLz9M7mSpEddOT4Bg`7f-%TT?M>t1SsDvC+nJ*Jg{KJmc3BlTJU}uYlWiz7HP2DfqBIm~nBc_Hmk=bix`e%~y2+uf_0N=Z`FJ*>XCh@0y;e^bB7O!8!y_WSB#|CZ3b;Zd_aPOlF$S_rrP|taBSz+XovI#`>iFuo35m<<Aawi84QDpQ0rPu3ypMVeGCWAuP4939Duav}3@mbL19s+4fweZ9aiVv1(?_m}QK545x<|1{I9jtf&x8R1!Ra;n{(~vqf$Fnl7qy3x>H)o36!*+9sk7A*iTrP51~~G0azOxCF<Wt2pqdr8El1a2gHPqO3jz+p)hq=Tx+d9m;6MS?yG@OBdwZ<#fj$Qqu0IQxwo{Y+$M`VyrIslGxmQUU^=^y;5ax(^&=21*<557iGB9FS}^>2a$-Eq;uw}PHld<a}Zlt<)vVE{|aZ9bRJ11-r(iTw`OzR8XCN+>}Ue6Ql6AZWLODjmF1Ua_8jknYFT+F>ZWf<rzN^a$~lWxDcstF?Q$U+i=5iyANZNT-nn~^qyIxKHuQz-&^C8CiYn`E6_H^nb9f(utoz%Ukp0RSM2PPxIr`6yUwwgVH#GPF9}Y7}h2%kHqY95tE(}Lv8XQv5*LMD}#1k=-c_QdrucU99n!fh?;%3L2lM9051U|y@?vz2gG38QAZ1y@O5-VP(`_7b0x7w%JS57MN;)2g`A94y?SMMy=)~M7bxO#M6ZH^|;gmsC&CNh5v>rx~jwTbv{ZKz(eF-oX!zt6jAaDu=Ite*Efn{y|zbjKxn&!S6FjrL6K>tEH}uR)8V7((`~{W*pMmCMPy2k;#haT3}dq!yxJfR*J8J_tL$nX7f(wdUQ!C-4<kDEjE;>~K!qXe0z}l2ZAh%U-nQ)=T|sg?H`L+f}vh1oRT<z_9-Q3ncx*5E0b_1bgbg+%oV=ajReF6Zj6pT&K*|^GZ&PE-o28I?_zwd)$YZ)6O^T1t)22%&@*Ye!vF0FTdV>^OG_3bomJf$+<#BWp^n#CFp+<!{UMwui750oC}GY6?*3@p2P)*zZ0x@5+75)V7o=9>z}=T->~9v2k^Fv`s~829V0~NrwoJh*|(o>!*h3^L|u+x*7;o0`z9p{yYwE6t#4ZNr)gj;C7RVMkDTi|gT4)}VCla?LC?$6J%rwV$I`-`ttL%>$I{!oOJ7@1cCuYJn#Njtb58kzV)$6mL)FVX-=N17`<@N_4+v*8sQ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_minimum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
