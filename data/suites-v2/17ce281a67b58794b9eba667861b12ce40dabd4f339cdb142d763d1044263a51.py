
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_samepair as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0oDTWl3Ybnp8iDquir`0zy{5*4FS9+hqjY@t9yz1s(tpttRHyC_(;<<Z4NqaQ{?(8OTEhyI8pBnC85KO_MR#&0#K@gj-*U~bgJND$JP)H}0xXLnw^Gxu&UV4KX{ojG&n%$)a`J-<s)l*NhjiR#Z_w%Sx;poxP9^i`6eNr5H}nha>NF0hqA4S=)a=oP?O5MK@ljt2o-d3RLv)8qq%GXXhP8lRbypos(yrYYwx8BSC1GEvi%_S2+bO-1pKrGn0I&^yf(8bu@wro+!a?q4et4xdGE0xb3LB@qY`mC7xkxfQ(L<|iVY=#Vp!kvg0Ypee_S<=9X;He7q#SB_1VV>W!V=7FXKG<Q;TgT_u3$HrbP+3BI;&g#FN9v&@O)?~e7xHf^tP~hLSw%S8dtv$?A8y%+?(={FbYP#n9YC67U#f2n}o7G1j7CA|An~3EhCnFD8rch8Pp=&si1O+Laf`+wJVy!fq8JAfw9<U&UTA;Y1e;4Y*)q$xZn0@iA08W<t0B+Mkx6a~Gf;u;dA<tN;fl*vu8fFj63KQ%}Q#=A>AyxL2TOXf3{Nb~ms`2BYmQ8!!?K=}-0LY#y%z}qcfAiYPK9#4Nu5Kiq^VZM<4#v_z){c;;6*(qpqzv1I3=`qx!wp!5L0|$S(8tW^;GlhCSkbwNat@~mr$`)B23t-JIGj}sd(Kd$N*+ha(zZt>Kp>qQ=lS06zuvv=&*?UC=Nb3L{XUbH30}Bk&2jk@5<cbJCsBO3jRn(<$6x>chwr+UtH!{>llLWd-J=>0ygB&OvZD|BEW)b?<694|UZfhEKl^KbN$pmRmls?*cVTwH2lLpa-i56v3ukyz6~$t&T>0YIiG%*dpo~L~beqSgr>Au^U4wi#zWsFfg<})<tL7)w(F&l;IQr3{frri(RBOJUQJV42l10D#b8fx2ULCu*diD5$?Q3O^46+OOK=ZdMm5!+auXeI$qEvDtzRbvKZMV76fXuFJ1r4Ch{G&R@JPjIf0%oP!K+)bml`9O46?cv8D72fOS9_;&JNB*93jG}e8=xRerHZAFuDx*DR4tyYJP8JBK_xu2sqDmtQr}4L+HMUJrA?)KZL`NRwX#xKT<ut@%Y<Tte`A3lp%(zby?dDICWBQM^$6*3O!4{A(4{eG9Fgabh!c_?z)wTU$V6w1a3e#okU_67NU-O?R!s%LH!?~G{A6wdeF^x}_3+prg-OjDsXHF|vhP|ODUh?gIIE5sVaXgF`38riQVCX&d@3$VH<^W*gPogvdc&I0&dJfeRtI>G_f6QT7fRd54NkBk?f|SO6e$M)WE$FJxEb?n;6whcHk$c9=v?h?$vg$@Hr(MHxCOmyv}@d&=&|jL*)h7w?0sIVYy+gynjc^^c-F;@wS~uV9%m5mxN$;K8cx72L>>>&o)l^aI!A<6nf=y@Q$JrkZS4ObyLd3Z?hNAf%+NvSvO=0F3>c=;bg3@9o)NXXpkqyI6;4TTUe|;fkYaX*3Q7a+1H(dcD>MRi(WC?%Ly!>L2|@9vAi{tmaSkLfxTZ6Y)5ohBFBd$UNZ{~97*;=`)^`Lm)93+zgj@((5V5*Z7lN@8G`uP`0JIZDZ-nllkp+d$c*sLZE7_B*V+O9`@Jz2Pn%jRs{hJ?SxduB*K)P5d#9OGwG)vjtLGpuuX=ITD(wA*8)N|8ZJGH)hPxlD4Hz<noM)Ui+3SA?UFX>jNoz~m;tT8sua4;AFh0O?o;6?*NAXK8bF0l}>%E)3kQ9XLiZz}B^9v|o*(+d7109HaWdpq0L^{gHCrM{ly<mF<`s%v_o1)ed&std2U*~mSRK=eRI+#Z3*E7n_X3`d1?J&VJ0Lq>rsV~+?Kq(N~M(iQu;W3!HIx!q^B@e+^dG+N7N%qVHiKu=`A)@HCID+6wz#vNhafrWd)wI#2Zh8kzHb=|gt9<N4?ygjm`Xb9P2_vnp@Ev;`KX)UPCiW1A@(e~tqDNS3;Km$T@ereiTp}6L8CE89a=mUV(Q{WY5a&4dwO0Ehv>r|kvcG!aI5R|~BPSR$c1#o$HhToqs3a)rY1D|{;%zSsFTwn%DSguMBIZ*+DfingJX`i$6)}VFihGzpJK)?A2mJ*;iCMV1cIf+18SS+S)<mCz%tC~Iyo_|xnA&9$6n_n?~%glt4V#ZeV!?Cmy8qi1=;DYkE6)hJp_kVo3%_|+aL(v1)ciH59`iKt0(PyGqEQ6H3akAq>LxdrRPoSS~{=;Sl-Tw*4l=VfCT$;0CG@~~OP&#q&=5^G4p!7^Sf^lqp)Tx3rW;%U|Dzv(3A}Xkvz#-bRp+R-5tK$p>TqI#38TWubqbmhm*Ih7ANQAS<yeu$-2*yW9Fr#W@6u*$>raK9jUh;aIs4RpdV6d48Cb$<gGX@M*ow&%+$Y1=cWoU+%oqQ%%zITbru*XhMW3^T9yF-uq1W#t>G-(EY=>@*5pSk-A&+7fp)`2G(`kkVqpsC0}@b47Cn4KxsQc6~q!A(qpr{R{X2{&5T>qEPg`&#q8wHvG(#|P8rLR6#E5`DP+W5nS;(E2iy`r>sSB^tBf%R-#Nu_tA)(uqA;o}+Fc`S<Bwl+Q-Qi0O$4hgIHZ6fLbl1dI&PEieWo<l=xqUk&^R-IwQe')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_samepair(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
