
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import consecutive_duplicates as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%03gX>c6H6@YiNT1hL}l6)uvn*gzp9dia^J4fX*$GX5EJ4B961OctR*s^3>jKMA|oJCcNt4JULDkdR;s&E7XNjL)mLLelmoIi4|E0z23pWLZRHmANfJ3Ytt%+ActN-E0V_FUbsU%!6+`VfaEGnvfF>>*?NXQX!;ho}E#%obAIJ1nUzXyrj0sT?3>cGx)F4kVSg-xG{<+4-5|VoEMK^-8<SMLz2UUG~$0E!aHrm1pxw^?*fSA@@Y=1z-u6a&LkCK)x8s+bOdf^r)u`0=`g1BS+a7H5bcov21KD8{5o&9!XWWZ}x%LfPVM49qI+mTNc#QkzCMwi``kGn@VnUa&n?HW&Kpzile)y|Esj^F-LcAFIBv^r+mMa*733ZV^c!=lM!hJQQlH;6nHH-8XN<TbxW}@M#aiT$y_GCmzo3I9FU9cWn)L#7%Lk)%@xW_f~qeWSYICp2ElT$!Yx*BGnAt~sb0EXu{a`zxe^=?P5>u@lfcQ~6z~RcDmcw8wWG&CW%{bG(Se|BjGL>tSS1$|Wn-7Qh9c$%<sPb6E3egHjay*(yhTCRt$lslfu@&R$f;afRi>(pk)F`fLY;^!XO*d{%JODZWoA{gqyg15L8BQP>dqqdqEk|<rc58&HFD&=5-G7P{~o6z0j{jlQY;2~GFNYL5Y!jtsSI4!w{HV+yqY{vV)iwl#GJ<B!qwRos!m^i0g7FaT(MDg`p(95+M8U$K;fKWY;CA;VREI@VSLS;T8H788dh5-c3IUEWv`M)XKY-%-rQR@4#?191wm(mvy?K_+hzf*1FPMI;O}R0B)7)!v%xuFJvbMf2Zq1~uo1i)oF8mTDH(c~Ccn5g-eccR(Y)nyQ)2V(tV&}yN5_`&ZN&|n_Z2D~`!`LVzP+^N{7QDy`pvHFR?8<7yKLjKnrk!I0xkgW10!BJBzU<HT$G6xMJF~ZD~P@rTmnWx5o`t9Kq(XGAYHmVu2I98Uq90rCM54S*Bx0i#ZGS-aVLqr%G9&PVksSapQkRzz|O=*PmDA?RQ*XswK<JybxQ71^#~u(b-C1f|G<D*C*s@;n2!vSe#T>ES|z{@iL;9~(p4XOXY?Y<9>4;Rc^NRlUT`_M0_+3(BMMc$l<pN{yybmMpaWnEd;nYtt^!wsYrwVOx=hqSGM(W3dXRjOrDcZ;L-ucw<k?~=$>btDH27eB(F3HWMIr=p5}i#ypHPFZH02H8Mpdp8(cJ_jqPrQ~;%~~CU!ZY^c(;NNfe(Y*!0q58;G^IUa3{Dcqm9a&G6Hfh!3dbo1kPp4Y4#N-q&NufZmh$k6H<iEVI}7T3eEcMHLB|wOs39zf;2f8nw3YLzUA0hk>tAi!gklsd0GAZJQB;Zgkgm9nQw5Ou?XUbAi<q7bn>MeJoL>#y`3s|r&0?~1tb<ORDZmS%QLmmC0|4djsq*0bJr-L?6bX67hz8+&Tw3PX3dB12M>S;!9(CP;9>Ac#y`LYIom$Z!w4R?(z0`h-;wpG?;i!a+{0b(W1jrH{x|K=AhoE#wJWCDwO!h(*z|Dg3*d3^1b7lW1)c`afG>h)!E<h@saw?O)H1c_!3(NQorv^Bur9KxH5w~f`<c!N|B~0%BF0MIoy|^78#dfGUk0y$uYy;>*TC1oH)_iFw}zc-lsSV~!#BaVlqSCIZKm(o&18NTd@s1c!Z(~P<u)=MjJ*RL6x}xB4&-H@Pv}so2&+22Tr?SY=lo1h(?41uC4L|L0Q?aA2>clQ1eC#{j4q&6CYEAj4|*H>r?DG*&@bw2O=*>q#p(YH{2crO{1W^M{2KfQ{1*HU{2m<6XoHt@thOc0@+|x9j$^-}`GpR}b7z9?Tk>z%jVYtH1dHXoJmZUmfQcPIaL4}x_#^le_%rwm_$&Au_`6#Uv^rcE9#V-EmySBe$E?9<TF68ZjkM=Kz&}9+{0saW{0ICO{10TNr8W)FVl-!URbH&_J&Dn^Qd$nQfp*XV@}LuRfq901?Xq?nmUcht@?6%LwgmMfxePcr)r=s{I+*7yfAkvBx|SxA^Pb{s+?d;^O+l<7xg{^8HjBVw&?l7x{on|2Bv=BLf}@POAtAG_sNvwz<avx?tMgbR;|>R3$EAdW%Sa6vb7s)3#?Yd~L1bGFR)E)omEd@A0yq(z1WpF0xGOS0<BIF~sr3hHsut5HR25^X`cz6j4ZIPo0;|Cq@FwtP@D}h^BRKMIM);k|*-!m^@t`s%b;iV+`@EfszC+ob<~{E|NzAhf*$LNS1#w;PqO7&xbZ~~@shONpIFoy4)i~#&nr&mb93CM(9C--u+9TJ=#__We?HsTkoD0qaLtq2g=oVZy=BJ01p<y}KTp$(q1d-)6?A|6~yoZ8@RjWD9Vv}+f?=}4KR=P(5<eoLVmwQ_%`GU}aK{qBWcUxE^o9f<m+F4r?kFcrkNZR~Ob@w)UM{#s?H`lrms=a7E3m&Rurg$L@d=YrRvc8MG<JBcxjw(AWlG^Gv#%|jxtc_q<q>MC%#TfxCUn;g&GHkQEl+<>x1B`*4U>r<<T}EJJWjV)WC(@nc=)S|`{&VTRG7_CjPiv9Pijl+uC(+Gizyy22<=_giuV$dsMa)@EPfi#%>lS>n-uzOCot@S20hLO&;O@+K4|qLfgd%(mKV@WeYi+TkP|wILD!P)KuTtImYHzo`M)l}xNnKYnyu=ENW-=m5xW}6Jel~{(6i3pg4k-QJEYn#SYxPQ^TOI4EUzIqSs`?Dnw~KI-n43H9d5wJO8p4YDiqqA*O{HeNS6PO&w7xQZGB=}td5uy(eG8rrNO3pdk#AI<+d6)x{PoR7<83#G&aKKT+Q0USp#Kz`tu5n^X=Q>HI=8Ant+Iw<xx7^~nF^XmC7VKJ=VJTTY1(XP_RTt9)X1<GcyJ}Bgvi^eC|jBNunf|RdYb2&TN<^2w4)xMK(#g?>raK6%>ix~h70y@)H53z4}J%I{Z7q-j(G69+#X!Qp(NAimQu_q^gO#H^J8iXeUQ}M;N##E;2!Wv@F{RFxX*|eX*D?lkL`-)P~7dA+Nnhx_n(1<EgV`0gQUz)(=hjg2f%|Gb9=~+8nmmvbruuqpR{?H>>mN21&@Nqz~{i{-8R#u>qAi|v{Rmm?c-$rgsSb6-ihr~Do}cw)H8;E4bAR8&R^<9|Kk+>AEijUKTB!PfiHpQ!3*F;@MZ84_zHL#yrN&yZ7||+eb#R)-g^3Ki~z*@Km3Rlh3FP?z0vV3L?MSFj6mU%rsD+u55X#R;s')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_consecutive_duplicates(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
