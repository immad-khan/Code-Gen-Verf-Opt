
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import large_product as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E9YiJxr9KRUzFpp|6SQ|soDA*_mwU0yFh?@^xTd#?MthI0l4H~*$30jv(8~k8tnuygZs3j3vVyi^dXrYB5q1e^hQroBvs0h&yN_^Z0E3LL#5aZ75?d<OD%<jzY%pMjAOm^pH{=a$r=l`6YeJqhkw3g478~-wuMv*TA#Z{mHb@{77Q2~ldtBD5cv?@?n4T@_(QDfD?Uo)_88z@qsSY{Nm6Gj6FS~;Qy5VT5*MiGn#U^D=u*)X6-1~#b$MI9*W0oGFfSa9kUUM%fe0GM<FCafZlp4`6y(uxfJWLeR!CpS`GINR58*UnB!{blpA)H@x^CAELu?tz_0)=KKq%gMfT2O4#C`j*>%9DYA7sb{zBf9ZjPizT&g@8~`07gM_WSI_v0Cw6t}>g!s=>CYOvB@9@N2pmLEFnP>;Y6AdyO)MrHB?C^QIyRzD4}LT$xwb8LVSau-zX@=Y$wo@<4N%hre%og}<xUy}Tpr9qK?Z9%^X9^tu5Mj@b?%d{rpo(td)yChZJ%pt+u*1{lU(q<k}MnPlI$s2ZQQ(F7`)XSLD%8eZfMJq{_&fPnu|l(ZHLcLuHBe&T>Ey$Xza6DaRU<08Qd^!G2Ae?Rc5I*x;KozDF%lyRVKb{PfdMrba(^ZL5Lf$z*H0Mr}kf*JSGX|=W58${_HFg8J;A6<cQMMyQ4y=(jEyMo5MQB=Jcu|q7<N34ZLweD8FdB2=$5!hh!U7!2LH)2B`tGIuKnXUHUeU4z~WiURPUw{%tOsT%+4Vf9QBq>wz5)>uT>a<4+GZuhrFWMqb|j><>#M^^tA)Rnv#>*Hvj|AiXhl{up85ZQg`Wf&3hzPYC-h;!cYtFGzpU48f|29gt+vL8(gv&t#?wq3SmU<5-&3pZm@10{t)->zWN<d-p4@gIm!?)2}v*)2R3>%&U+wXAUhD4eHm2wmx3<d~?`o#trD_MIjcIi(W}ATP(Ag%odt17^zq=2F-)wd?5{zK@YJtCwP+d>%r8TuoT=(U7o}UE2ALxiYufe-XD=Mfd38EMK|(L`;UGSLzT4Ayl{{~B!p@#Vb1fttM)uvpCx%lPUq1PFDsHe3MpV#L(7j$D$1%6OdiMg+(kr{Eh2ChhIoh39!lJR1W(4J`1et0$gmwlcvBH)?-hM<17hY}j~_y~@CynV_>9i#RXSurc^xmH)k`pWvIT6rmfXdc?9~`fvzR8F!_c0j5G~`LkQ<C(uzGfjD>2arks|AY+LR7CirK&<5!ua#P~?4sRZL*yIChc6&zq`Db%1EVsNKg<#7IjW6cX}sZaB>y6HcJNy5q~Yn!o$BEtbq({3aR*)WE^yuDiW>3HFX1?W{Y&+YjYUm9HOq!|$(XD>HXU80{p4DrWR>H>Q1VN>sbVQbZZYlNiRS6C7<S93<=2y+oWM^Px{}z}bVZp*xZ^J8vr#5fn_mu&~;tLzmls`jB4T_^{2yg`ug@ON;nqIym9PZ<eC&v74o2WZyh_L>ZA>SFS%<wj5&)kk;NO@w0N%A14PtU!waBAzaF-WXOJYU6CN7GCe}}<9i<lO;_-J7#1AN3>WY`a4Z2CJ0?{6ArN-nssBudVT*52^uZv*Tj3p+#bq}LPAfY2J0PV<Zu!49fZ6~#A!^O3iP!oY-wRa#!#&$`H}6T~24y8(xX1+FIDuh#-%JpEHxulQcpfcED}@l?oFn@_+=JFOoD`26kjwSPMGfm$zx}IWDk6_i%=N}lI3lewFT9Uc79m-NE=MvM|8WEIoikI$iaImK8!(E&7x8n8m~aR#xp_6pb)}Ge2T_2Lp<v>B1YIxeBMCd0QZi)HcN&C*MYQWB_AwJnKH|+1z<Ty-wmi4uMC<B}y2Bp3wRYjbyU%^>UM+EV`3TYID=Y>?^1u^luEIVQKs8*V<}~~-getvjO(R#{{UUSvscd&-(N_8)kYrpH(mS&A8K;0)#YgbRAn0gt&&Y@+Pk)I884?i#Q)0=Jjy!UUP)L8*?mIiOf2JLagND$vX6nY=KMlGqb$TWTzS4T{)e#Td@sn8y_AfnLXw3')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_large_product(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
