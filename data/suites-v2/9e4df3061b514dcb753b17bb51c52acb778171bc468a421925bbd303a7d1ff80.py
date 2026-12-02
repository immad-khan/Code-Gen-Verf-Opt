
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import add_string as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DUO^+N$b@pTS%WJQbW&N?XlO+&u9M+@${zyW!fHFcroRAn|XW5up@3=AA-7)R4Y`2Mo5CI9H$bTR=BxE>qfdf8ri4??b%_R~N>>(0J9MEzw_0d&budDiFW_rLzXr!91_v*d+diCC`_qrc!)oQgfV-H5r-`Y4T_C|1lt9xU(z_4ht+upu*M|+pFi0Zhe(?5g$ne@+UimY}=TDv0~yCau(M>eDBYqz`K>FjVOleFGq4;$>^GJDtr%=YTIn83v(E~YS(>FeF_>Q0a_rFEM<IPAe?4<2V)BMh!|!tGWUGr)DwV~C%kvF^=INSKdb>D&mTsjFzBmw1m8q^ieY)Ha5g(KPwTG@L70+G$KS)81-tw|7X#7#dB*03VERw<ZrOs<*CP+iHhne4KP3ov^hNwAXOEuudQwtsV3WX9>|Z!gkPn!y8w-$?y-*I^h^i(uxs1OCQ$Em8E6Mc6nuK%|bQGa(R7a$zEr~gfkx^9@fBP8zY-p#c)RZ8Oa>sM4OWF5J~u)2rU}S6Jle<3UL9W;}YaBo;#_V>_O)cz-Fz^I0!QmWJ@t$0ZZmw0gKFKBUAZedfCWgB`olQrB)Im(P~z~qi9F^l3DeX4~kHuGQk;_1&8V=L3+mXrH4bHN}1knVMT>Ht46KNv7;Ds{V$&7!-SJ`m{$O}XgE)T)^JpHxGQ6sTT{>78e`adBrgOZK9ZUm+p$9cZdABn6N&}P7U+p`t5zi9kCdjYf>Zj;zeMYOD#yX74^V0<X9KZ<x{fH*(d|yJvK}sQ77KEr=wlv{r8IfZok~iO>%8M!nWg&}NF5HeMElsUr9`LYqQF;C`e`P6&^bggRLNlWI&RjA(4CQs+@a6YfhAJMCou;wrkMihy3_(*Bt(b4CJqC8_u)M0yuHQGEOh?o7{*WC0rG82auuPg6<<8qm4yBqX?RKIGgnfUYw8M9u<S|aPlgH$?6$yJxe24CHlZSmIEO?j>3$gg%K|^JVn4$;50j)7I}nCkfc+NMESlJE1yy)_b>)i9GC)w7|JR3`E=+gO>t%X|xr*ixIRp4sEnMnm1)vFPI>eRsE#V$yDq=%M!E0o%yPtde8SuJOcmtwJWQZ19AC|@L|DJg$9tT+HSpjH7&kMDp(H$1r7T+<`5sH#`OtYBj9BD~)M8f)@2sL3<&&8V1<`fuyh0V#c^T{mWIov0KL5hA^F0%A*pL$oR(9|k;5T%=~?y9q0(IRanyG5}%i;jQ>20<G^J2C(~H4M@!1w%A%0GfieAUq1%Af8VFo@7#lk~{@%zGgUL9qj$<gS#8;uig)SaO+nK_kQvB-vzbZU!J>o=E(iP`}4=)t=7w{!Fwm}JolIRFWnDb-@A8d?6!43(EfI${-aMmy$U=`%r80~1J2r3!}Sf#)hx#_9nJR>l-|%a(=rVg!5z)@9f7K0Tbk+mu4Q0q&*CUkYnYzqT9$4bhOS$VnNXQtL$__q*FDcMEX%W_MTRo8hUFTr=DLPwI=-em(XklkHGIePeAlxb*U``jbAth-IxC17U1b;&I4D9*Sk+<G$Zc$=8pELtCg{}h&#;!c;y>{?h(8=(e0eE87X6GL>`H$}37nvb$KwRa=VY(O&q>N1RJufDo=>DOW=8^PGRP<eQt;9{K=BRp3{hm>L7M#kL4xDY=u5Wm<#(u=vqQ|K>pvp`XtliSLF&4cony-n#ph++rUtj<oC+wUsmDVhWt;Sz5e_TjI)gdf5H4_2F~Eox<0sV>?sSYR61>@jN9qz+T^N(-@K-@m&{Mr^Pcd5A<7=R(!nhtpyWhRp0rvG|0#it|h?RvJ&`NSGU=^Y*(#q0(O2Fn=+zRhG8L78)itQw*r@h5$GnUl_Pw5&}ei>CqP&u2d3&glw$WaD<f#@^JP%;KFU7@W|d$H61!$zZ&TbvnLI!U%f;SwfcrX!$<NvDi<6T)>G7eXRYu04lCF?jODL+||T!t1Mdc1LW!-@7AP@R70E{QfI%uI`VzM)27WFKM6r^@Y{_v9qopyz;>}KY#lDSMTqS>OQC0AN4IRLc1eY@cZ9hT>rKE40<+#kN)|SKm6v$Us=`Y;cX@-n4Yxeo&9;ma?&u?{8`;=SeB2Vrm3Ty)eL)Y24OTZg{vPweE4whZ9JKO{K*~pu>IERx$`tJK9XoN9-?fXr_w0|tVVBbM&n<2?R&R*>S3Xlkr#``zj5)qn<B9)f)~wnF5fu!^^NBCn-_pHKzcqF0~{NPv56$kv>eODqWVYHblF~hVM&%{q>D6!aNUOH*{-hXmhSt8gW;}$5Qfw6HQ#f5Lw8IQ(YOeMb__GK{f4e<Hlpw}%|ZQQD&5cO$F~Sk`V1lrK_F(D=V`X>x@gZVACuq_*k(hs4co<i+a5Yp?@~7zdo|k1lC{pOu@k_2nPzM2dOLcFFMvWC5PKcZN0tVRL96}->*=hC8v3X|-)z{v=9sR9rr<hg_~$x1?UkkT;SE%xL9Z=C>A*^!428B?kFGPG%Y4g`Sy;ZciAyXq_@7D*ep)8)4oG5y!B}u;V}XxCc$VYj170I8MU}pCBjngO<wDkBdtV0HEIZ^rMIYRvcZT{Jb&k(d@r!LKc7;k^SkJ3+0X%}i^PGY@QKX9|ls?X2IZx^(UK09MCXq&R9ZQ1k)%lC2Xg%oR3YK;Q_vvfN^m?+LQNXLs*mg_GY-P`kkQ`3UtP`D3In9h&-a^2bJhQdEU3w0&t3+3b%byZ}3ZLvLfR?NUB$vG+$X)W?M6|+x1Jtq)2ga7;cFhdKvrSSR>FoIoSyln4SXO{mEE}MfmrYE+E0#^9RxF!{R=B?>1-$G67mR!$<}ftIPTh|59%8|1m%-WRw4OMFiKR%N+a1->j9%>FikpJu-*}-}DS2xb-;70&ZqO0lA2t-oA_ad;K_kbO`h6MWnZ%eXf?k3SeLJ&Z!30W7@pL9{GDtSzvh6Zn;Vp_s^W0%?Bw4S8JXgkklj(DlU!G(LZ#w1QeTfXfJ8PT}=^D{B0IwjqQG|~gphrH5IL#5)y7FrXFyLSPw=3k75Ba;3%;?2JS8;@?a~92~ab~9@19cTp*%AR^x{eH^$t19Rs*yN9!%Q{yoPCVFbQt}sF8|QiWg^b($AHw>hMB-9O9h-f;eDrOhA;>paAdFSOi9^LY;m=j=`w`MR&ZH*S&?3s<<VV(yk$vpuT6zQ%Qs1N*(7C!S2Y6Hy4rBUw3SEe4<LK61;X`<45GNiBsg_Ad@Cbj&vA;oOF}1KTuyMD;$m@}A>}Je-Z=AkW@T;Q+nVtQ2;C(7MRev=m&d=lEI*(3B($saMZ5#V#BT{V{zV4K*iwqi%5ZFDZYjZKY$>HvZz;uPY$-wJzmWGx*vxbgfDCL=0H$rH_zJxNuFWbN`n-TIj?4jGK~K~beXlislLtS4C>O;p<tbSMOBu1FX%)$I=h3vTWy-cBMS{r4iiL0CDm!%H1zcm9vG5|UvD8>dGEgjB7p?)iZ{Zp{%;7q&vGiE@4&hmtAPX<?#rrlcS~ZXW3pZ+yXabA{U~#A6dp#6`f1W_Uw<P2lpIQzp>KrZNNh@zlG!z{zsT%Nspk~oARSN@Sp3bJFq>idVQ4|HyomMjjQ$y{5*%FR6S?;VA>O*zsGED33+{OpFUQDdxXA&4$8l{Roo-|79^#cjY5Q3#jtzN3HIlv<*M+E{8iJ!n+i1;HAvMfJk#Q<){y`Q)3yJtnWBlUt6S=z_q1uNZkeNT6M&omv+pblb;E)%b=<V`^p6L2e!KXD!2?K_9#us(0=DT;&xM$al#l0@H$^qw_dbX36^t2p=(b>4g2wX~NbW#^?>Z}wMTWm5Kc<pP}N;iQ<ApLb2x{?pm!?9acFgIR_7?%ke0y4Jd9t3Fti|5IGJw*=`Hvg90P7}3`tq+rrTva<xa@iEEL(q{}Y<wlS&ncxPP&?gWoS|-NGWT0m@gBa+{9*ZZNlG6&l>lD<&1JeF!ZaUOG3U;eM+jJOqfcEd-AoaaR')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_add_string(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
