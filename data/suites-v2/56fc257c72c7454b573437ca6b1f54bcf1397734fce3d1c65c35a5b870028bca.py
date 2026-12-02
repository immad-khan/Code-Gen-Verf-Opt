
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_K as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#qU1%d!6wV}*Nz)(7E((IUeb8N9e?tD6q@Xrd4ciBox&{~QgY?g&wAB*o(w#2&pbIJpuJ|A*C<=n0FQU*VO<`a5L0|So6IMiAhH>}71uYug*12~w_ixU<nKW5!;b!KZbI-l^oO93l&YkADP$+af(hQ@Ys6FWX*g9&Ws4-A8;50S#S}u8vhOHqAdbT5oj2qo!v|~<FqTID1M8U%1sCf`IsLviogi%g*q=|*$SrK;)t*Hsj;`R~IwGjy)Bf1rxTVG#YY8mr$FFOA%W1+fKtDW`UDW_gTKdoqWX?69bvNd-8+SA)d;zh56S!@W+$~O$Tq0Ke4`G&U8&=y&R@VgUV2U#JXxm%&5!;pgTo*_aR8aEr34b}-Y%4xUBk0?nrCAXbyRX$zBi3Q_c!`Q{%-QVB0ucPJ{)coK*F-o^W`0uaD_Jdw*KMWTMNi<<2)b@?qlk9}G2hir)?or};v2Ns6ag|843vDLs3d5)9HlkzPob<nfh7_i9pNJtbyU^zz9T~wl$x+lCBi#3*=037G*{g4lWUc?W5(hl7xHAd&@>alRqWX>oJU$L1a8e+1v?ZSGC^6=e2W4UhA=$D;G^4<Lgc`)Z0vkOdA>am_=>Ty;^O*Z3ke(x6YJ_&WVMfLnZ5f+WYt_d#TSjeadj5s^R%~;siaK0hJLY#T4UA)GYqJ1>35KoVg{qrVa9)Aa4Hj;?G_y@J+qB?X3lkeE<8w67lDb=(Zaw$O(BAdMLq$cXZKAbRJjRO0Sn(Ju9;1A%l0|m6SR;V>NtfUUOoWC)GV>bd#u>pj;?CXGZUQ+oIzg59wofD)yAKyDKkwZC$XYqWnBarZ`;VSI@=U$*@!wak-nmw;`@D|EmF~|f369KpatG@kc^PGF$XgA0REH2vjhuPL6#Wc7LQwB_T$@!2m{kh!DUBvBW%fEiVxLux5MG%uflm_#R4lj>xHRe(!kPsYQK~u!D{?KV6QJpYgc~T!^T%G7&J30}2lYpFN&p=-Ko}eKUVRt~LPY$=!;I0W=N`<j)niNG;Ris6VR-?NRBx6S32D~yBBA9)!d_yhK~W{BGu{zm;8_*?YlQbNsQSSxUPc5rv?3~wugi!EVj8*g0LLlFI-4=VqU7T%C;?EZ%^l=8GRvTRam6zFT1sJkQv!ojMYHkss-}jo1Mbnd6}#6(m^%>SlDNEJ0|!P!{?JSfOZv7ziQqt>54Ih(Sbxi4*H7^jD0O-8EIPMRoj#2dnVa~~j!fg!+UE51lo=^+th03rNt_h_En+#HPBsdM(vyv!nDb#1MjXloS+0d*DuML;GK=r2gkjK}9pYV=SgpIVx;elNW@4?<(KQIj37JX_FVv93cZtQ{F&v=AKL9q+{aX}EW-;+cxL0|f3?Kx`VLVu6(-2@3nu~&9h|X!lcR`Dkwq+iED4$7;r_-rIp^%;!cb?K%ghR;X5)--9L@J%l=d*=EDr=_^;ZQb_$ri?Q$xJevO6QZ~`O2?5qsEWh&lb(Y>4GyRo6hBO`D{LyoX8i-W+asuFPVBKk;=~Ed{B1&%}6>iUQW8YM2gu;np~;KfUgeDpsSq0jeEUdNi~%Z^`L<|udf#z7}WlTwQ=tAsSlrbAYKUnksAu<Vf&BLJ6}xRU8GR4G4th{D|4snzAIk`Zt@pFzN6KPI@MGGCdp0>UCf~M(b3EkpT2xY-I_TQee2uGSe@*Qg5c`Sv7Hka%Fe@Uul#m7m#kY~eRK27*O#9vS{t|jbmjZsXB^Vr@k^&)f1GNlE6k=z)pg5DXX1UXFDdJ1@Pmr{22fV6`r<5up%~=ElbB0c1|Tu8h$sCY8kC-2Ux5k8>g9f=yPG>C&ukAc+XGDh0MaGYA|yo%cT)n)@<C>)uRwYLhV=)4=r}Rk7tzvDhkebfMVN#F+}d7w`>sFtF5H;3-d$P0Q92*#>H2n1yse|nJz5))f_M%XwhS<{HIXoGh`b8O%kXPW;G<IG0yJgN>qX8d<WLlQ48R=xhEs$uKy}j9*BnEQs==a>vLL$&8|Z_U;vKaVrrh*G8e)v8k+)m+Ku*B(b^QqksasP2m_F>FTi@-z`o_k;BmMqfBKIX8r~4C<P=cc|{;#m|UN6vMAe&^1UAzQ*#fmzh+^?wf2%&qoH2UZR@R=d?Rq)0A2Svq5p#')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_K(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
