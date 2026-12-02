
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import shell_sort as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02z+fEcg5M8cv6*VGi1i5SgMKr8peDuL=q9i8j5{)QcpM99$<qPI7<jn5$P)&7BS67?(a+b@U)78~ARn^^d_NUY7JeW8eJO4PDJBM-sumYF_OaUeU<L6KS%6EVlfNwRexB{34fL2V^UmgMkidn!60E~V;DwySMz%9TIU=#2W@EY){{$8;NfQiKt;40t-;5y*iCEazv8UX(*zXRR_J^<c0T?}0;18xHD0$@{d2e5KccOJ~ofD^zMz*oR&J+<ol<qyD5z%Rh>np@lhtO8(IaUZZwxWxtlPAIkj-HYST5!aTLAGV$44$6J}RC%+1nKooFw2Co=U4PVaEU?lgel079V|`1kbUEineHaRmJ-{PCW$a_XlS`w{ySXkCE6eAAmw>nR>Q~Mkj(Xtc+M|<u3U~%MBs8+ZiK~=vh1E{8`nppCwc{YtgPiv@G&kz3TepZn-A!W9u_9d7I9bi0QMK=Uqlrul*Nwke|HY5Y2G%>R@tsA5`o!~QY`7b^Zu|wRp*O-R5V<<COJi3jQbk-HG1iCBHFBv>IOhia+CZ~JSyaT_?5V}(=60GJ6%TxWF#4eD!{xp9x^CgR@n`6y<ix4@GSlny97LqcG#d5mLH*~LLhjZ7G%i`~!C>?eSncwvVYQD^Ry!CmL3%{AwR35%_MEyFaw?Y`tpYSJ9k#1&h~{Kbq27^`elx?McMJl~672Q*=gDgH8LG8S_KPhkRsm{>>KXN#Agcg*ruyMI?S)*C$fF)m_mkzPddi6c#c?el)_8pzmPLhDo!Dl<tMO_Y^+c>oLw?Pp(%yl2lhdz`T1D*HJxP7ft`VRWu~$1SrmDD<Y2j*~9XSYNpPhCUx;ml0vaIr>+^UEI#c8VmlUoNdNwS;Bp);R!UeRyztpdy*r3ou8qP(h>Ml<YSw<sj;U>TM6Xq5ZTh-i!ypnD~GOX7M#)t5E>d2pHrE**b0v|e)aY2do?mt5pTgipkFA+sLSUBq^<+v&9SGi}*?`AoZ=%T#Ud6eL)0xvHHeKs_P1Y4Vw48kfdtaNj3y{(^CuPtVy|9WabjIHC|)k~2zaGCP;CRGD2Ah|IgP5e9DizS?^x^!w^a0Zoo+f>57hLR`{;^p)FU+Ib|i4QGd&)CXzY!0m8sSSQjnIh9F?7j{BvTy;+8?gtFqv}dphpHsK=R)Nr-FxV^XiRNTcp_Rm|P>F}8`J|YATVi`;6%cn&-jovW0M#naCbzq^cfpN`|3Xx}Cs18+TLoHf?QkwW7!2x9_5J*cXnYox_G%)xHEA@OFRbT<)zBHG{+ljG4$lZ9tOC{(haDrAJ~3S4)!)NeRha(on33c%2-p9qx#I3pt^=}nGV8TRu{T3bO^)J70g`P-XTJQQZ|LN==}6M)Vpic!V1uV;X<YSPg83d!alc}DbH_>MQHi_Xkk2lvlX|m2=m|>fTMYuv5;$^zmZtuJzF!$Ex?BXQ8MJF?R?TvWnoo*ar+;sf>z?yTF_l!FuzZ1)MTOayO)(R0W*978RsrUX<Q|3K1&*3QXRW#y_AZvK0@RXeG1k_pP;;c*%^|?N8DV(iB##QUX`1nHaB`fBvZyfcH3j=exdF8bQ12wZAmw%DRuyVfQ+T;&GB(FqRj5r7Cw|@$TQ#(IT4z<Ed;Zuxs&n&M8m<2q)<{ZO')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_shell_sort(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
