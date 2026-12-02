
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_occurance as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E9OOF&)6mDh)O&l7GAVR?C0*#6qAp#=7SBB9T5g&=Vv`LQ<0f*cwV=`fli7qr6V+`#50miM-jT_OmfdwjVu8CXY(ypqm?(f_>_kFv%8BIFXT~+6tI^Xx5x{tcmSKsM$I`_|C-7xrCyY0+Mp5^^BEAI}r=T^mFE9VC%mTQBpxp*%tOtRI&s4(fv4aDMX@AOJ(Fxb4mD)P5a<#G-!7K*cC0S;a1$PQX;DlF=cM9Z}u^>H*Q&2C1sN9%J9J7t$#X$yupU=ES<F~qGH<2ao13d2L(j<GMs#ZH<T{w_1!i<w?(G1Gp--InSDnCj<AQdQlfbG#38lq5%|gr`&nvGL?nh<mRlSJrb8J-dW;L0Y5VqZmlV91%l}nZ=gR69{-N%f&5t;6)ND8j9G8!B4QkBTC|SjJ{a$QOSA}o|(^7n47`2Q3Ws9wDIXjC<7Qenq9F6Lm$lYkic>?2KkWWXH6DAYN5rJj=UEWyMSg{rJizOTSE}W4+SRg#-w(#xtFRFR)6$U-Gy_SCZW*>9m_m5Q_jjmi0rx_GWOG6gIVr-x0r%xeu;RFFgWBM?8v9d9PNvpx&bFgSxiIru_B<af_AZdv>M!)_h5F%QXub3g80*n#F_=rg4~NAk?e4%{l;57gqi(9EZJl{g3l04c?4m;UaDs>SB1CUb5-*oci>en6Z}>L{+GpHlkQE#euVZ_7&Io83D0OB#;m^$P<F~=EBwd<2xfQFr5rd_xXGxxn}e+~gzl0HiA{L!w>WK-j+6oBbB9$36)z<P|2fuCz}vfXuyvPuy-(vAJ9$DsYVpsX+S57GX+K`VW(+l|-B<+kPy{?Hj)M{%?o@hbSVC${h*j?U-x<#$DGQX8Nfmy|5r>PvH|O#>EYfQ>b=Z93@TO#|A-eLR^QmvLeE1~BF9(*HHqewi@)5-Fpyq<AE|u8iLDZF4-3*x<g7PuTFV(9)?mutFUa(k%VKXv6oa$n8aWY{WYUO5Z<D`&Dq8Nc)iZLP{$N5Q=ZP&O8>R+SbpjbBcaP(Rl8hDVtIJA0AVM=%m>H9>1?He4~*9=gLC?3yA_Hbh@U2ViXA-dN7^OB@!tV}+RX#XTo72G^*D{iy9)>{K{v>zK#?4k?!jm4GkDpkgUv^hBO?xqxWijCZ#O4_!yO)Blr4ISN*RxPyf*)&q%;8i_nn0rjRyQ0%lmWBRw`l}_B{A+DyTG^YrE2dgcK1F{7`w+oPtf(#**M;AP;qPd0GPK%=RvWWstN2%8ow!vDcQ@H4X+obw>_6z9q|Drsit&=-6oUEygOMd^yerMEN0K$^yRcn5q&`y#Dy(pCeW?&Dq{J3E*pW|(IXZm2{R+yvC96i)Bk{=t?q6L?H?tD0GM(va7r#_c2Dx}@%z6#TIGpaqD38Y!PPzNhW=1+H3GqC6wF6y84Si{s<L!2&xZT2AvGCh7HT)@6*{ewUXS3EH^p%zD-qNsj)%#ZA^Z!OKA5szJR=$R;Zj0@+h8l<X&*G9v{ZnF-)Y~`bw~qKfnS{(?EGKI8*+wy|6O9oulsnZ(eyLwt8Ub;*VBVM#`{rtw)K$?cAMT`l4AEXBVf@s>Y#Exp*Hu(&L0(<{i85`?)ISOQ6|$<{a4?*uFZC?3ojQGm*D5yoCr$6X*Fq3m1uoDzf8#}O^p)8@p3|1n;5K^;1^zpj;2?-B@okW$oR-fZ34e@(hY!@+>phDv_W@vifUewM*IdS3b{mjcn-ne<4nsc3e-_uiucGHEhyBjpqgj?SEV@_jh;zDk)<`^Z&>t6dASiLiKD=cygl7UBn%gS`@;H6p+@p_Ub1geL@<+*kSgIQcQx(x<+EoqLM(yO&`qu%O6dlJv!zw4s-vNJiQ=}vgLf|cQbZ$KiQYz~58@FAXKwb@Rr>w>%jU4&d@(V1d{*1i*#4?kJSZ`)ymEu_MA?wR+u)gkTFL`~#ID;Ey>k!oLxZW3MqSw3Ro2bU+1Z#$d1V~UP{2J;>j!p^FV4T2#fHhibuzAOe{Qt>$RJS`Bbu}SbG+E+8h@8~DT+s6`Y84K|')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_occurance(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
