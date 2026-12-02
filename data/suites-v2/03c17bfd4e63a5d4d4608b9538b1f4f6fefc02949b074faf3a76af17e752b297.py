
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import split_two_parts as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~eO32+rf8po%T_g+Z65%5A#HgX9b8%0H_L{ag4>}pip09GI<x`=Uz7T{IhfCt_#peW#d1QBJoc2|sAitFNmu3Gh2@8kK@vOEfpSc>^~r@!g$>6zD)mk3qAOwUaB*ZuX^-}iOT+t}=R-mvnGWgUMSdUc?{I^d&N;3x-DxR=INT0Zr0Z&+DFIo;quu^}y=^Ev_<`O1+}8eYh;#vGfHV^ediiP!CDk+*}c_?38#7ps6R)Y=(dyE(_^<XB6NP0z7&a%?7-)zJnQz7?=Funn*+wYDA5TWzgU8-UVxh$(PX09-?Ox!?&wUeVfqAD}PL57<GKi|YQ4N>iTtv_jWyAR!P#vgDvGuQyogXtU6sZftIzF|9o_rEzA*|Mtw(>C=3FPJ61Uv1OVzE&YLANs$A9fogMUnmiQi74snZ{9caD=2Menb2Up+s+LjLE%p7~X>tdd@(Vw2-n_Z+J@5_iC6MocHk4{$4{C2PFa#KCnpw6`#o32*fb2(Sm$UwGP_(iqzcIp`#GL2vrRZ7w5w|*Z&I{T^?nT%e*oS(`@9itEw2|jM{_p+TeCxOm=Jsj*t~NiW>g^THV|v%+7e2db=){Es>+&`HUv-_P_Znb7V1Jt3QNRHq8Prfx83zHQfrClLA;6f@#-Yw?El@|gIutkz7@KfmRd-=wRh#4Jv<+bqYCpvTVLujo5#9stqA*ex3s7HS1KG0bHS{|EI4T|m91R>}TD8k6HCCDJy{Oe&9`U|wyINnJ>|tF0S)10LyGMla9S>xI@g(t2z@LE=%o*sMIliE|%Z{AGwCz1hV6j=6;m6Ai2|*pjVq<HQTzITNS>X#(Xyvz)cA2pB*tY!Qb?M`OntrmP$7NqGXd1rqq_+IwH_aY7`K$4Dd9S8r^4k0VSF0HxkIg3orvMXxQ-Qw#c*mazOadkYr<wDcjaPJ5tiUK8yT%;D>a^8eq&kaeLtjx?|7P3?f=`(c$K;!$-&27mU>a~baE57(@h$VKaPz!NX98yde+6a$X9F`$8C_dr^hnbtl1l$vzz1fL_F91Rfb&)Pr2S}rTrS5|)G4PTD(W63Nfe`ZG><X|m<wD$<GT>J2)H;jhu!3Fd&w({(@jNGO4PXCYf3|kCNCM$r?ghfzZAGk7KK~8Toy}6EL1mnC2$pu>1tpeFh6=BiRkLIPWeK*2H?^4THre1dSIbvWYY<~khzcQq60GPyGb!j!i$;y44?PJ$?MI)E!0DP@7B=#cZUN~E#h|IZ_={-MZjWU32+B+r)PxeKz_^oub0-e4vsa%=#JR)kGp`ofn{V<%YhZZJ;1%deZc*m5y}(oE=4gEq7yfv2e*(VIGeyj@=DCj!=c$vo~&H*%Z%mA=5;k$c@$^`RsxR!tANLW)xZ<LlfW7;HmSGl1VwTfPU;;t9QH$%z_r9}I4WuKTqjwbE=$D*w=)cv%>*x!v+0(7MDZq*q!;doDXEBxhK<B-9QLFhThdwQ4G(!9YfxMZJWV}r1D*k%1)d8@jETN&OY7?9r*|tBhMxysAc^aM7lHo(FPSqEjB)!lOV*EG{;ivvrF{xH{=T9Qe2uLKUItzPUIktQHUO`CouSl!!z&@u*)yFtfwyE)sN`)~)K}>Uhb5CJA1pI1*OZWsT1JV*BtJw*kif>D8pI{5B_#E#4Q~YgPd5Ax@GkHk@V;p^rRFTE8a@O*0zM}Bp8%f%kmP?Bvf8LaALXD(m7%}hkkab-p95c*TGiv-aAWq=<4@(4#F5W_?2(SEqi0Axv!;qJtW2!MCYGhgEMs<4mf7uR%!fI}X|1CFHSmpmCE}P$Y>?6xwHFJM-^oV}v9<LzG;he(1CL(4Te4MaUqhRK?|~o4zJCOM0@{I}Lt1v;;>rhh|Njf{t1OECY^J9k`~4DLZ7nfO0h41*p_m3TKn2hXs06BjEtp{#a@ai@u(o1ePX{dL$rc~J<dZ(4m-;5i-v<5NmdWCFOosg4xVJs)o`kN<3(g|?GP$h!LBtNgj=)a9&MZ2i>EaOk)97}^)c_`wr-A0^gbQ~+Q3-t1?r3=s@CTrp8Hu!$y5u9x6%0muLx7<)H^WdIZfdI3Ag;QD5s)yFD-PHj*oWlri{c+c+KZ2jc27%hik2g`gN^}&7vrKxMyu`bk8zA*@|6SB5v90BJ6%zrQF351+1Iw^yy=6`;Ar4r;E<3-Cr>tyEaAA+)>5&=NSQ17RLoB}G19$4mkq8CsyY-n3>XU>PAl~Y)0YcP8;65~q+aTK;C#A>#9#%KE>{17mlgIM|6xfazffA#*QMg8;1zJGbK*CL$3Vof(xD2QI8GKV2W=Q}l7lv`p{(Bi_)z=7@s;vRg|N|zhr)v5bWwDpY>z7^pkF6aaH%J2)%u#~&?e^G%q<bMAKGa99C~Ow;7j6di{|Wxx19i0ol4$TOWYm4JF0#*2-eWJKM|M&Oa@Lfqp!8)(58~N*N6tDP^6oRVv`vcqCY*<JAR>noz&aBaI8Uhp14`&&BzIhT6D}Y_jC;TOeTlQ@14ceS9EJho{7e+sTmM-Hc6Ywq?<ek_nJeVpenJw(nd1EXe)H1^&xVWX0*IU0$-xQ?o`i1^XKbMFRW}jr{cpZ^_*%pEA5;rVngK+^_;d*b8XwG5*pVRN_+y=Ue?&yEuXQY_J00_ETa2P$Ah8BmyHa4l(S`{{FnTZq}d6#@2;0H&-7}sUw6Cpyu6?26Ib}9=*VTj<-irdmB3ZN)xbO`-HYx`%%&-oowQ$b|MzNLKie*Vyla?TwAZ3|9dJFc5V!%jF|<vj-Xz^s-%Jks7PNdTa2s&D!#1(zt5v&<TGTiB4`dcW!eU?va0l7-ohU8^?s7OnAo-4Bm!aY1zzX0V3fK3dcpvM^9J_o7SKapm5cMGN5b!YY2#x<y6kCCn4!udD|DZRjMpi-8<G^a*39^PKQCtK39r%aYn*`xIE^hx5jsJ_{_P=RHo(hHREpeNFgSEu%!hv2mZU^s$g16p|NJxSt;AseN1D;`86X7r({{zS1Y{Ds5&lIh#rw{0HR;G9%kFGvezE9{b-RY=8br{c+t-b)=tOH(TMrswb(IY>-d{F&0!%OJFe}VPD%fKtZtH5i(2H<tz4fOOkDqqtx')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_split_two_parts(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
