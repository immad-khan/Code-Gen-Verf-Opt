
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import below_threshold as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?UeT-aH6@NRkyTfiPyV&k_KP+|$O=~DCZjFLgW@5@vHA0jX4YeBM;^rAG?SRoN?S6DokRWV=pfyc^#9;kLqqb`CgPJu2O}i~cO(Tim5@{zPnA$>WsjYL*+jsArbI-Z=zFFpvmw9jQyZ794e&=^S-kTSG+!RIc%D<3{qG)q-?NDt}2X$J7({^<jsU3#P^}{MKV!8STr!DGK9m@8w$|ZPM7e5;v)-5bbhAk0h>p;UQwrtf%U0;R|IbqSf`qrkt71G)8u<FIyr+Psh{-+M-YX_K;%$85Zs<vt=yOC^Bx)ir7xV=knt=ZOizdH1(L$5mYsHNVl3Bwsi3zO(*nP9)>RLEr5N;FK(F&e>VX=(HayVa*D{c@^Ec9PeVIyb>B+lz*^;9>nP5zSbmz8+!u7A#<!p0|y+d%*INS>Pb<$jsI)?1)ThmXYS=b}s>q?7kBX(`ZR1T4o=d_N+>}G*b2p=1KgM167Y!M1Ly8FukqWwOPr^tzPtq2=3B0)VeO?dAl+gU5(Iw74C8betwu3Nrv<_tP(d=+ia<|u<zKq<+4?4TR5q^Y$Y0qVZ(~LHa6_DH)jx<$EUf75*l5!-x@JoE?1;LMnvhcCFV$@*B-{1gCT-$Eo`4YFuF>`wm0JfQ@<@1M?B0Xxqy|khjF^V5z$RI9Rf6U$QDCQi=MIrn_Hg-01YqCfoH&;$OPV%dObU=x^?V!Scb5<u|uiKF;_aFpG;(81H%oRP4y`^n=w&d*kqp<O*-@jKuSP;dWBFZ0o8z>-p~F9C_^qSV~n`@6|a|iwKI_G7*2Rm!>Y~$81Nf;IQq=nQyLy}q1PBdwuI9p#?HN1Pg4HJiH})4AlggVAolLEjZUf)DOxq_9Wi`PRwha|w_@%u=zV0#WXv!r6BOft9eU^pn>fo>isp7ahT}L<decdWI!x{rn1F$+4G%ME<N`{&OQVMmsZURe<ad@v*TZL3iC{rjrBL_A^QvfEtG>;tZyji10Hr#_*VcZF*VStDcw4R3jL)cVdus(J{EBagPuApx5!G|G)9OwwXX)kzw<;A&@zDZ>e?0l<_oKKp{Ou@?-aZz^2akNYcI`WxYlnL-kK(D?ufw)z)o0bMO0<QoA1E$-`BQO02hSG?EFv4!1tb6{C_oBOAzaUVYm|C{BtzV!<_Mf9=d*ETEVVIQlT20_S9eXYCWFhFz+q=yA%KMm7)vLc_k)nAk!TQvg<r86ojR*t8d=0{wvMF%yJdIN_;s}Fwk*hkQ@ovEcEDMb8_;G&IJI#Il3<;N2%&!>(hy6k^;l`t4;Yx4R+W}F$(nM5lUq06mOpb%X>?}(KRb5+vrr=NHWmZN%}fXZILE0>D9(3TI5$k0-5rC0)!Goh?qc}W&xq=j&{HNP+bWXXJD175CkJyU9vc{-&~ma(eA*^JJ+`vMzM*orKu-oqM*axNFR7`rD|P2OT}@hk78W_;BL&{Ckj?~E1(E>iv=>qxfLx)WBbYjl|K#}co+r9R>hLk&+-Dy;`R~=ebzU|p&^Jpx`U>HoOrW1eD;Dfq14tj^I7w(FShj}}BnTm}<dViF5%MO0uQ)kin^hz;x$@bv-@nzc%1lJldxI5U{;q~WX%U*bFa??4FTi6-Y%_WNc;xnX<M=QkPW8bxwnX20=FE#LOASzGC{X9n!zU6+oT&t%61RHaW{;JU;;?);-L^z6fZJ+5WA&t>Ryj*Znc?@9#09?GB2`u<l`qS_9861;ptLT>RUG;PQxXy)gy5B;mNW;{!J9d{E2(uha$2OZLP&Ghg3ffq+>o5YUB7YQ_)G9<ty7IaWOa{~>Jw34{;3I!RlsSX_AH=HnK%V9CE$=UFT552wazd@ma-F2i?nnY(Gq7#;9r=$!Q{lMYe-3&#WCU5?6!{ofC@okFIdO9SD%;7Mpj7RGSQDto_hN1{e2}SB~?3QP~{1Wa|K5QrhW`ykbpuDx4{dchPSd(qcFS7UzqW1adDb6S)H3otNC<Xat)OdZCa5kPGv9lLfsovNkF!IRGaiV<hOo6!-k!iIZF>rjvbirK&WIAJvUD>4NaODz^x>1Fz+@wt7c~G=)+sb|GMVhE4UocmjeaUP(zxGCm3)B7FA54VYtPS%;;9N$)@aX52LBSAKANNV63f?8nsy)3~Xf}!9<J3T3VSLOhpVPZ2{rfDrzjUs!I@aT&+bGR2B^o7~|@ePd~nK_(M&8It{)JXFy!qzK9<6QVTC3t+Q)gWs(%p;2Q~R22Mfgy03AT{zMY$Mne4*3Ro>^Tu79t07zPIS?VN`=oC`^W6h-NQut<;Sxi&I)w*;itL_K^OaMB@**<A5s^ya#aw)<>nUi~nfztw<1!|fXl1w!$K9RT3;ttcG7@SQA&^&cxwerBLtHj2H*gaCGp6<~&+IMimw`ut!BNz7%__;nb@?rfiX^d0VVDgmF-N>JE<#wbV1+_Zc-&_F;Z(NugW*Mqvlr!b(DB-(8o934=P6x{6ax?7Pj5j5lladkcRWdF?Q+JtVmS!cR<OiwE>P`#CEJFl!%~yZ^_*Ewk)_X!ahV;>O#7t~Sa5HP^C+LCLg#Fyk*<h*sp7BLzWS-)4sRlXW#&0~b_P@VfQ`Zl$v!2966Dbmb^hxc%RI>s2;9@BO=o+_%16b<fWn&yccp85=^}s<o`PRwYh1-RpNnR*CAhv3Fgg(~QURV914c@Q)`hlm`Kg0<ofwvuyIb1H6)sd7OhHry&Et7QNM9Og2>rFz^>#TvvbEX+g=NBzJ$WUNz$kY$B8|e+cYhX7hL!gg~eD~u9yi4^5E1i{-2MD3f0_;clsZch2B&%VN7#&P`A3@?Iu`U;dH1ueJ0)jEpYo(nNBfra1G5e7f&)RJw(W*?ZfqQgs42s=Tl;*T<*x-ja;aw9{FqwWO6zg1JF>49NcEP8FE_gn&0uYHk05y||W-jalY8~b|OTb1BxpG324$ebGFXV*5?~vfGH#E@}@fg4~T?1%O=eU_#nu@ZL7P#G<q)QLsrKeIPklfkXoJ`&|mztB<SCU8oce(OFN1&g#ZSSr%!F5_0B_d4#x&mHt@jWA9{u-m(9;D-eK}B~VJ){xyM%)DmPEE!gy*T@R{aA6r=IBHyU6DB7fO0q0IwKlGlXueF?CUMUb>`*$Jer4_QT!(pGm#d)dbu#sfF9PT=VkuT#{8j@ThF`>uV#zSF(J>HzT)WYeiaVarrNkct#s~Y_mgn@2D%jpfznojE68<CRH@;kv+00T*dERx-C*Bn>`1=RcpHsA6|rIK(zvj=pmAYz01lX^XbtSG)%HvOTlS=e&aqpI-)}pq^VQ84<9n|^G<QAypN4L~FQkvJ6#XxMGV(n-y>I9fKk5~MNBZunzvp&UFsNlmGd+IKFQ8?ETjiWVcYpVlO&k99vqlUWsCxT#C7Qw<_Hq~~=D?Nj+5E506@H}q+(~DW3?&)S{89z4bM;%o8FrUZcITucYIA$RxyN1l2fR`I9`Nl?uK2+2`5xzv2dy0kq6Gwh&U)37-0k&nY?^1jvVF${dM(Svk-nw$6|$xfIllMs_9a*E8(_&>mXM6jq0s{0I3bbHufA6HO^x3aSyU{*EEHx=yfbCa4AzHM$(5fvcIOXoO4~O`$r`~Sc*u~c4ca!d3mUZp;#yfmb(0qS5pqq0N+aycg1Miw-RI>`UU5fZ$BGQhmYpYD0W*ncdz#Q@27Uet+ZE!sJHIE%(4^JUV$73Vd8z0{l913`<=alelP-D;ji}o%1apN6AIyJp>L~7yJKy)s>Anp73ip4m_g5W{ztQh}YhI`tn(DR4WP`?68_2>jBfoUdQ@w}p>vi+DBl*Ub1&6xnt^*V2=HDnXw{80Aoo8R2{!5Y37tcTS#Sw1z)xD9-C6Q7#iFd!}$*FZ;pYE@tt-CGSs*KdcseYmMt$JIuklI&281Y598e92=I_y)2{Y}=e?AQu)9?b>Xi&R6;Ye@lSOfF+qIDc33%(jgIxk6~Dp0g|24V#Xw9ogQ)xQ{#4W;h`^#qq&^7hHoU(Qi?$i2tr%m%24)z;CwHjdXHhThRG)7pZU<w4MnzT2x6)6p9X9uLC;dpv}eV0Gg2W4R1NviObL9Th>1|akdzgY+Yx0*66nT{_*VX<@S<4LuCGx)f&2|^Rs*2yy2_Ip4MN;=GyCxW7fXowfo23{pXtxny^3g@~KPD?E6gJj1O*n{=+*)K5}sMy`AT#FBCpr8r{3)iC^|T__5OH@eSA9dTaaY68ASDv5w#GtE3o|YZ(Og0R%ylUPL<n=NwKN9rbe^YT>B~+hF=XXfwXa')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_below_threshold(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
