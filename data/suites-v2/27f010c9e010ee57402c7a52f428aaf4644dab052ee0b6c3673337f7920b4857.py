
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import change_base as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$|&5|5P5#H(9+3DTYSmW^^Eo-4L!r{OW5M4jrJ;4L`qJtlR8z&|L7GjSZfmr*(Ne5pDp1~ljpOa4<IdL|D#7dUTVR!?$Ky_7jW#(5kyK90qRCi_N&zE0jR?qW`(az3?<LAZB&d#Rn{*2w9vqI~ShSh!d=hUx`RaM31e|LYn|8-U>rK;{f@!7oF(n&j;xGl8lw1^LO6<gm-<NDYMi?5gQ=uy<i|NqUdUo>&CJ8?7di#9GUy2U-eSjWX>_h;r8o47a|lsg->QK^GLhI0q0dUH7LtT6HX&9?{9XN8UWZ@wGPDs0qX^P_lJQPZmKRwuYRV>-}jZ?llFNd15bCVw3>pL6FHWC)p;clie-SgT8&<}K(IR#v_m+`}|jkN}F$d*ri5#`hHCJC3>*3NTjSYDs5-Yi4NIy=cN%BX(zK!yS5=Wk>K>h^AUegC}5c8GXYvo3Q<r^uiohXH2n5o;62x$Ao@z?)ywYBb_sV3>;bFX&*388mU<i2D0sl1xTiK?*<ZZz<@_7xQHrr^un|_rt=J~E*bbp$d6gF01-?8(+g6qma64A?p}Pbr-XW&5807Q3YsSf`j`QWC?z<Wj)lmU*?3QK@$LgqOUU(ZqIbW~(y@{u?74$N_+FIYSlq~{^v4mq{*Va<N?0Je#&H!Wf5?6%ZR-=qO4|y2_b$C_8VQ#%U@llZL+?c4XCun;`z#lt3Y&M>DmndUEXq_)LhyU%Sb5q4bvR&xsTSOeR=7&50c}fAF4#QBl$;apWl`-Jq?T_k;LT%pl##KV%UEvSBFmUozhMG^J|-B;k2&^0+rF`2$#S1$uo&Mbl(6$=%r~U*_ZW6o(hmjrVadV<Rc4lGc8_#uNQd`H2Se?}&S((4t1A+{els0nKh?U@nlfoU{oSDUq}HaPbbOcNg=lE~<mVSZ3Hltgx@m1=HKptNx4-{GFRs*8Ym{ke=ePd$(`k_Swo}0=(dpu#s98~6|MFn)f}^wAM2pw|{LiZ*oV%~vO0~8%5pL^0|7G0on(E4GMFbu+^7~5LI2KZEEB)fVxaX2hS4LXt?KseOWvydv!bLdF%iL>C+pyETjX}%7JGDG+62jB0jKo7A4U+U)ysYI3Ugx)*F-jX#8HX2al0!mi8RvN)7-d|cpz|jLCPoYoqgG=>2^8YsU!G~_vda0*=|Lb2&hcTsp}b;UF(eXMUvvVz+<o_~UD-;vGW;PT9Yz?oM-h)BFm(c^UgR~T7rw!CAc3DndYE|SrD8s?yS1u;=mtK4rf30*dCz!l_pGv21*NtxCIERa`#3tX`?v2Rdf!6odBWSTYwPS**2srmpF_7<+whOn%)4ygI7At($z7Xc=@aNPlOZj*m$FI$cX-FY<DA|(-W%2ZmvexJe(<$vE%~FATtzH<6cyPO3LZtw2ul5oD3z7ihcOFe|F#~D!~-Su@yE_pADXH+M@BXdxU_eF>t53H^SE~e>E$C?y398fXRQ-So<_oPCgB*|&{r%N6UGR|X<l8<JHZ{CVl>ct8A!n!sVWZM(=Vg*`2ZWp&To6Szf<t2?*({&@f3I?fMcYyBXC-n1Yq_Lwt5d7sIETwB1JWJ@XtR+01<!i*j7LqUQ+4Q)E%Qqi$lsAC=ouo6UXX?y2U#&ED}ez(t-n)ggVs;t6HgWXf|qU`2*v44moi2;L3}mI>?a0N{FrBH0cU@Eluq2Kp>03y#UH#d<Jg~%fNXaHaD~v=GqEFxL?1x27^}8`N0q+x`7vI$s(V<%=oO9TW7&qrLD29Tc~98f?(ac_%-cHNx|~emGo2ZTL8L9L14Wh#c0cc%nhjj;~qRB(Z5Kmg^>?gZv>bd8VW#3AZg7~--p(R?kJ>tAjhf?ow&LBJUWB*1_cor6Z<l4Bcb~U*=Jp=NcHh{8YeC7T87kA4E|q5E&lHQ$e0I2IQDK_A>(FyVa)4VI+k@0jSQiexaV@9CcT4W7Sb_6flLPp9n|G%!>YQE)GXk%u9~JXEZg^!Z08wwdy6VGR{bwp(2X>-bGc<Fy>XO(gN=7H5jcYIIgAYa(r?B=40C^fSE8kP`H4qMiQd_z$^yH9_?42?naSs(%QIE@N1nv6MH@Zu2St5d)xJ6F+A<9<Nj_>MsPd*l)5CxYECev2eZCFw-aQPoW@?6!fQ8)I3KJ^=iPn8j>epx8l;=hrmtERII~xZv;)K_-T4))x83fHcFNDSw3DfCl7&$K~(2Yz($yN055PS)|GfQ~qa9hX8@OBYZFKi`uimGCyTgw279&ZqDZ}hZ_r)K@k;ZAHmapHk$siZ%k(o#GgV^uN?`f5b^S<6h~`T+;XY064P^68=^KG>950V%Q!hSDm!doU0OYj)sy+6-wv$DF4;4FjSVep7c+13?I~_Apq60;FB8)DkxRBmv|#mw6BZ(NDT$+6j#PT7r3zfcbXX_EH&NUT10`yB_3bV<XLG!GcyN2?$gmsPtBXk0r2{`xYUPI#e~w?=MOSgqD`$PL{2n%gSKtP|uksPDCfq>cfkaiQw|U@0!-#z|TncK^|4C;SbEua?rx5$eDoWe21u@^aYn@%M-Km8!<jwi2x{0TBap6ybW|W5P!J!8*Wdav60ATpG|4bG%b8%O}@wnqc6<^akE>93Tfo}(DG0Ldbynh$vMBu&Haq;9;KrMJ^bX#0K>bYXM;g1y%2=%gQd8Zp{MBxT4bnHS|T?+k?PS`F>Hd?9$Y!}KuH^d4k;%K7lecHEV<xy$_%{S{!>zyl!W;ebjw2iAT2}CfDCty{6h6&r~{p~MuuHlTg$L!J0391zq1%7n`i|1y8j$Smi$_bi{$2QziJ7vfCdJbP_$Vj@!`N2epDf9x|J;zbmFTV5R>mMp}RHps+NMU3M$~aOz?aw*SM4Rj}lbDCB28quImAT0_Q<te%13P2VekJfBV7w^GOOuE1k!~#oMXPT>(|*i#z-Q=cr}Q8)R{jw9-uImjkX`iv@QAy!1jsvu|6_Qq7ZCO`#uwPL?husf76}rTz|+3d4Ew4Uj}V&U`(rq&e&}9{Yj8INDENi35Jvm57zbuoek4ScZ)02&1a2nlt_*{FGSBN8H;a^+{H$k?`xoXQeLkD<l0lC>%$P1yjWD^Ew`OHB&X+)T-s<bfkr!4TT96k}>&i2ls(;(t|Iec^X9!_g~ppGU{9Ql7~+u*+SDAy0)5s_<foUiIva&v3D<FI9@Bh#)%Ft31W&^Aedw*Q!*KsNisgUo^p6cBCjY(i%*j>S<}O3*K~xE;v{PlIG2ec?MmiBe{F50V<XqYZ|P>3H7BBELBN4qv<!q`B`rPRgLKn(pe9_=8EQ06>HEu=<^AS6q6o0K9+9C8bI)>#Tg#~D^dPx^ja^^YT0ps^+bH0eYaj_)qJ#)wUgn;pFR@{-?B_u+qiZ7aR{{X6AY^k`$>%cU?1RInx$979hH2V`-?8>z4&babIJ}AeI@5zxAR*ypL^l6k$fn)b!bMsFbNH+SXCcyHT*_VdK+8FNBD6A8)C|BVx22P&x2AaIrlt1?!hrdqcLN(Rys)dkl!Cbp?-ZbP=6|7}@Lt2?Zun6V%*8Mn5=5R|_7e!eW-Mw1>E~B|nMrv1vH_Z<+S6^^12marV=bZBm-kizhBcye<YR32pqjze2|fLV@Q#(clIt%h`P-aN;{TYCn1&n=XPeeS2Z#x0Bq|VhM#eR{Fkmk{&55^ifA%tl;IO$t@nP3H|H|D7Dj9UBs#F$7MeJ)CM|?5#wg08Qw*Bb;u&Y}f')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_change_base(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
