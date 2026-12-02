
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sector_area as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|e-Yfw{16b_MRN6TwS0pmnyRRqIR6ts8~Dzs=T5WygdFVG7eRES`#rWPuqHHcNPs3-)g$e<yFmkPydifD|WV?+{cs}khpDEL6CQl>XIvU`(Uru<mW%sIQ?Ip6ut-pzv~3WYLz(gP~?uisR=FtG)7WG;?+@8ZM?9d}t_3vZIvWfxXPquxfKivnDf4}asXBv!EX2UkqxKlJktRs@f`KEyskbVkM^7TVcV&$(?WMf7)DkR6PlsXLg~FD<#G-Vf8616(D%@}msdKH%a_8DG#p9}BEU77$z(<BJiNL8e+G@D!&s^kF2(6zw}9XiZOkLI_#TTrb;fwhn~!dxEqIQhuIua^xp~jkYxK?}+Vs2)h|+{!3a-*6UNzZ=wwzyjHx`n@s^k@@Swa&tpCelROo~^w7GTv@RvWxLjJfcOpzJ{o<Dm6&L)kKuly}`lpNoqasJ%HJc~iEMvA}Y<k9+CTaxTyRNa?>-kbdpKBWF!8DL@$Rx&qxhX6LCJGE`h?~Ua)fR{iAVJ9B_3(`Ot)~%vfdA?9!iM2zvZ22bR5FrUF8>nt8PAMouMO_qRwUN=?3)N%drV4tZYNzCg6NBuoKPpw#H_Ng_={fI@L-S)C~D@Zs;&~X1oqh-q~*LoA$U3+?$*_d%T71aYJ>68Zbfg_WF9#b9UZLSdb~po8UD*WiE^_5ScXL;Et*g;Iv2icC?+9862}eJPXllHTj`j?@eY^<x@%<P7xb9NgpOQPEIPVuSrk;onhlxdd#W+dEB~`gYAfy_sF-0t<E{%EG488)&%o;Q?Q9mB-X<UFeOg0u3gDQ1l^^_mCFB@SegffGg>%*x&w4`GEi_xTKJt1K1OU*W631<lfgL*>NCX5z@^5YDGMqyUa=_b?x~hJsH{aKw&$vr>Ic4gLw%<$ZI?;K9^R}8G+JeB)j&<QL5NH$zRM5_sWFyA%14iq#)yt)`A`s(KK>dw5D?8kWlqAD@>|o*{+aAn#=67^|ZR}Q-aSs3y)b6U*u9`5!m}p?Mca;ripG`2BP+afxrleW6RS`zP9Z=K}Argz^o+LbgBsk{ujo!9t5PKt6W17l-hoH$VM@*$NUL)uYRotNF>mrg6pv4kd@|A9z??`k2fTG*34upO~&;bYmKu_%+rZeAoz>vzUt@kb_U_hp}zscY1z;5xoh4;=B+8>5MzH^%ke^*ioKs}%29dK?cAQ8PoCU^Of92J7PGzVNZ`#g*!1Q-YU#6!IY!(j+$C^$tSdK+tf*vf!-e8MB^&%WkMvJ71Ky_YwC4Zp~p@Pz_wg88lV-2K;VoBfFK$iz@x_j)j}B#I<a2vc~PBt4)&j}X>a$sYva&9B+=aZ5x1L7TbftRLk+i-#eWquuRqT7p>6h})1q-JvxZhJc;}s+hh`aXU}=LTv^C9?+W5VQw#c0_a@Y1?^hH=Ff}B0WRIuiBmLMTF`WICE*Pvvi(8uQ8Xr7z?GVP(3S2_&_R5nFr}>7k5IpFd}CuhB^F}a1MKko3+Gxhgd}sJQQA7b?7@UK=ZxRGs2AUp2o1>fD_%~Z)ogfmqJbJaVbiTX0yRDK&O7st!LdcZEzeffE>#k48I`~_de9{hhSbGuo;g{8%{(yTiv6k-`I}&fsHRUMRA5<xs;7;rw|6JjlgubE#)7W4b1(l&I3-}%b_pG;2!wDfKl3Y=SHlqSdIH*6`g{}rkm?eNHqFynEy17OM9{qKW=)>bha}zY`KlT0Di0RwUqO|p#7hh$gMT-vwX*wTb+9+O?<TGbx2j#oONqJw*8&)wbEA<{)gt(ygwyJnQn}D|ivlY$OS+0{=}YKI+gjRGSvP@jH*@t#xgddLx&RNFpbdF9I7v`K$%|v%b~|?vfPP7}D35yKg&3y`48e~c@)TJj49Rsj%UvAwns8SM{|%cQH<WJhy27vbx<TYZ_c<T<lVF9`m4+?7x_59LEA&5LO&&i')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sector_area(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
