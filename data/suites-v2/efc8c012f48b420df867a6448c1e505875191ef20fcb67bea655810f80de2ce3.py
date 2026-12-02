
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_odd as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}@7S8!ED7{|}K3HPRO6A~1pnTr}Bh@vv1bQQ+{(gb4-ICdviJTH#j(Fex{_VVJ0{lU@Ev0$4)M;)IO+l(69i^}Q?7LY*TdjH?fetWi^oS;1XIOp!Sdv?FJ-){QXMN!mM*B{sZ>#eIn;7Jq!y!PTX!BclyihdFGK+*Uu!D~{o<wX;)AKK8V7vm?5KvP;YQs7@kK&GJj3A_r7E*c%tk~;^{puQtU0xbc#q>bm(4vbEZ+r(3-Q}d8L%iO(%$7odp$(e^fW2{f?saC6EcMW|5z(2tD8eCO~y$~G)b^$wq9T26@jRVF56M%`pBu7W}JfBvzVu2??Py4eyORSHIGe&_I*1{@=KEx<sG>=ha#U7F#gXA~AyR9mII%j89teY`d6`RKHtqQDIEZ!PN;@&NFk*I7eMdJ8{t+Gcl1(*tS0n>oPfa$>Dz!AWV^tXzJW-Pr?gC&w21sn~`R1Ky>mRXHuRza)dkR&jshD@_+rwR<y6wno|oOIQ<0lM-jY!)yZm;=mZh0O!z0}FuTY~ys}Ur$eW59y{`{!;=C0S`zHR)$VG6*AqRUag%Bl2QO=of92VP6Q!cmD5uPXs+Ge)&iP`RH>y+-Aa9vMZjWU32-v&bt$k6SPrZJR;tz^-9Knjsq$68YT#6$hrfCna5`{?<EvwoTiae3s|G{ImK1e2b(|ef<2~_&{>d6(t@oR9j$`@jZjc0Hpi}7}oHWh_&I8T|E?}))2wVhQ3|tZok>q^dtwjvS4mw!od`V93H<tpJ0ha?;@T9K<t^%-gCszZBH>Pxq$UWCk=m?f7=Mwd#F?#a220I*ih3$0(_KIuvRbg_s(N-pfT?<?XTo2s93cC@wDN_08X5bdb)TRf@ne(LSRnGiY;I_z$Wp8=#A1i|*kJief9Y6(`Y&u`XF<1@*+@9{#5Hf(rS!Fi51Gp2o3%Hv#eh;u7*pSD>qKdqc!^HOi_X7_A5Ap{e1|DG(KMFkN*QHtZNQG)$a>e7>>T(#?5^-%BEG0YsFNg7Dd&<zZ?H^C~92v5Gr)&GZ$u*F_*(vJ@U?cD(@D%Vg@C@)QyY6$q^Nz!6B{#AjbS>bnw9aEm9UA&T5-4CZvy@D2T3atT-7`}KwaV@<0xvm>9cO$!wR2i!{L8>A>eV$E?K*jj7})?}8X$QUp#AJM;C0}QNCnj<;7#By;B9Vr$5~C#3I)FbnnPibd7`4$oUx#jvKf=KdVAa=`;;DXvoS6;gvzR5jJ@x43KmS<ntT9!2z=z2z2tsahUhMKVQUH>N8T(LN@Kkq#d?-qQD095OYB$~V`ZLvLWfbEmFd+!j2ihlST{VRJiy*mNLW{gp8%f%TY%4i&w(%4_+J8F*_!kf%JR2?A<9>pTaNRFoZ#2MH^8@%3c-HhJK%fZ2jIuZyKVW3l6~4<bVy}Z#8LzZ)y6ty45OyerK)~%kAK<T;3+ZsI?S`e&%iIhufSH;I4&lV-`FL7_XdW&i@1(ZG&D5y6$0`!pJ#ELEvX+;r&)6AVA<?DVvu`m1O5R1<YoQ^{0(decGynb_ug<qjr2<Hv=bNrb^*JALDuFT+jT`7YsZ%ww72BDr{bzY?wPuB&{Z4FBaT%d_zNrBzJXH^ja4;QpzjvV70{FPAWN>|ET|z<DV#5<wO7lv8x7{Ff(6ikxsMcMt0#GsFCgVEO}jxuYzK)BZu7b*-zAY0(3@4k_>JXTqI43FRT(=gEzEnUtgw?%nM>Oh)wLtx6=k3WXpL2{jKWh}9Hsgu?XeXxIqDo)Qd<sb<zvGk>6WV}eaq!b3)ayk<p1)-uY+KWKL|=g8eI-VmOsGO!muv8=v7XCJSH;%m<UW_-5-dj4$^&W)f}k{MSXraD7My;y?qbo3MzOFizk^3Ix*2hfhoXLUPc$5rqL@f-5)UpSL2?HlUW$bAm^+l6-A*v10O!p`LKB*LPwI+wV`n(&UIz#7FYY24%L~;vqGf+g^|vRb!I~)%CpnwIQ-D@;}}flSYQ?~n@utYPji8Jz<h34VCO)sajBl*MT@H~eZr$L+LiLWf6JlVeFEmOFt${nYlDm&khx`uX4PtMrtWUxx%4G#duP1}6J87~v1gqljFOXLRlDeGCvx+p7;+h~99Y5jS&64pfK|Zij9Ai1SZ9d95zoAp_T+_nkCa>ZsXs%|pHxP$rP5j%er-iPWSw&+mV6d)Hh?81Yhsnt*M?o!ck@AV^62?5;|GPU')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_odd(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
