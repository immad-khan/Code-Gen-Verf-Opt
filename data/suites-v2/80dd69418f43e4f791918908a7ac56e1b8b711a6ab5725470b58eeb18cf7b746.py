
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import surfacearea_sphere as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${69dpy+X9>)jSYRI^)+YvdFBZ}6gtTdiM7mmx|(6Tw&8mDJSI}vgjvpKm8QQFm#CD&D(tybf-A;zG_A<11aoXW_!#Bs0CKF({`^LrhCjMwXV|Gt;s=lNcK{UIb0$ylym2K|$g(GRqB?Dk75`i_3+k5kIpY0)@EBGxFyr|S4w{`x5-{qOHT0BV^Y@cv-1d7T7}${~EE>*n7k7NPzBJwFG2_hgAZRoC=BAL8`W;5%t?^O=jX`-wK&jupr{z#oqu9q-=gdEgJ?{d-hn?4`Nn?BD^T2>=g{mP2Yd6_ZfgPFdNpmjL>ySf!ndr(klU;>+q?+5ZJlBRiC99%zP1`piEPLv{?)Al2@h9@`l;oYQh@@Yq$*31G8*Rz>gb8L&>4UU4TbXw(Dvy6aRvlkyCc#s=>~S>8JU^{<o|_<aO8PQg;8cu@EW9Ul1@kwyve!(@?mK7(mJ4d5{!t7(&V{H8%~*7Us?sO)}ooS^S=ri`@ku^2$}o6qw2_43%$@I^s+LO+Urna|Q71<^67%lWoev3nLk3p4pgSKRTP1WDIo=-)jbXSsoeW5oH|YV4eu2QXDf&d9mM8haYiRHFo@Jfp$3>$Il6zA@W%@=H-{d6~Eyz*8O4Eml#BSQWNx)sf?;7ElHKOmcPj`E%?|nx3f6Old(%wna1?$$f=wHv2kj=?mWixU{p$uV=3jwo&kw=ZF$eeSP`3e5Cl66(;7a78buAz2%@8KWfy3P<aK$sr{<r4*)iFe?~J<a>S&nPmP;dItHLBTW_}fYXeMPtKH=(PR{^nn7hG7m}8EKDaWohRks(wQqRt}dq01Vv+hgS-RWgIigZp=)Cw-w#Ws5ULcSr(mky7+NBHn*E0}bAHXvlhwF8(yj?N-&dW*e%Q*kX(AxsLO=$f0)i6(t))9p3Y=GM9d;8eG{xuS&~CQrn%I`$F?fGfO`NG?wklg3@M=Z4}@otfl*WfxIrg30%*9R)`u%K%O|kIf(C9w6K{^WKwRX{h(BTLU_LB)IpXwxQX8;#KsfqQU$0J3np3<kGN%+b?%WbU5g&Yt8X;!34Ni<{LDjn~Oed&)RLd2b0U*y@KtouK~OoDxZ>bSQV4Xed-zPP*gk5_uVqht|Zh>NME0^Q7y{t<=0Ad+e8ISI3EtTY93t#FwtUFW%%(vOgzgIC)tu700Tt-(rv7MhqWfR8_X9NPSD^<ai{T6D0O`fNU3Xh=F%nUi1JfBE8W*lR}AJw{<mhZ|Cr(C(&mm~0Ka2A8JctY6q8I*dva!^3LReX@aA2aK8?w3mPvbV@(O?#;|KDVP97vwpv6PCgd%l1+-kF{{QgKdj?P%au^Hs}GQ(N?JTHJT-c*cgOyQc?#;KK1V_`y$YFP_XG4kmq^`&?lf>sZg!KT=cNGlha`Zg~of{l(a?OZ#Wv(`_7H*Pzz9g{(Z<_pccDB}e$=1IQ-LdI#Ole?e}y8C?`Ctr&QXH2?WNj^W?p`JO{IeWT2k<c?Y{#tR~E*#~y!J@IaNkF*ag1;y8gf}MvwBu8_dRc~;IPiK?>h^a5Sg#j9kg79>y$MKX73q;LX;5X(P|Tj%vVM<2V{4Oc?_5?(oHAk3u_6wibZ(QO!?S-9del)FI7U{UaZiyq+8LYg@(QkVOfh+uymBH{6IGEoYPC;wo-pYSS?5*Vk9h&$c%VO>yGI7wY_5;2=?Z^^)HMEdXXXQCOdOl{JiSwdG<(qCF}!ytp<j;w5cT#a`yl{jmzEl$-*3c3i{9B7H;vw(cU2nQn>dd%V4TiVQ(r)xlq1km(zvXKZ6cRpOkfS#jt`lXY*&dALFa6rEHBqT(_xEteiE0Rfr*X_Xt9owrNjNNF9rD4dtefD@7<#$37SB;q0Cp*(}W4+c}nz!go|=ZubIecxlXtn&I59vTNtXFD#3+sw>c5&Mj|P*6nG(Zf|au8$gu=<R?}UJ^=r|5&Q2=yO-m=t=dfVA{)$z!2bJ}h&I{_FV6v?toouLp_P|&EBgF?>36on}a6?C?4s8`<r+*gxWe;JioC%*D^7ltyAeFq?+M{V6>t7(y+F?g8Tjf1~WM|#*UvCq(s#l!v1&4k#1NjU4<yE}(2zxEx<0*9+&GdWumdgRcDXf8LD`oT=8%+o$cj^zy=hd-I1|x3DpNyt`CXfAsEh2bJ-qDs0&Y(^-8CWoie@^(~F^S1?{m4LZZrwI}&>J#|<IFQXx7Xy10C+=NU^c0)jcw*0728?WP66m&JrSi)y#tdPo?cnXq6ok?Mf(LeivjGdA~B(+k~Ronow<CVK^Q^njpIpS-?yW!FW<de&Lx1*3sVfa+%Fta^{V8))Y!5@sNOe%3eD7LcRH**_U~%PmJv)!3P1SRoag~>sv=CS^s|@1q2B;8RP{F')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_surfacearea_sphere(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
