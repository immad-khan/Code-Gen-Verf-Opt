
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import area_tetrahedron as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`g@dpOit7{|vjA=i;x?Y1@UQz~PnH7>uO*=^LMCpL|lPz}pLX<227TF-{Xy6s9X$t7xIYNIklmu)poEBm-?7t64zFeAAnMWH>lTj%&=JkR<3&ilUS`@ZLUdUjJN6sBsA3jC*3g+GAc2d(F=T0?T*uNuBx9eABY%Q=;dRu`hx;18=|Bu9?|G<9oteB}_wdB5rdsyzjY1CrOo`xQWW_cu-apH1&W1TdUY<|K4ua=}rB&7&c=D9;bEiMO#8Z7=jiSZu&I4M=V%m?40mYkM=%L`RV>#@u9j#BL=)=Dy1w#Ys01d6Xr1=2f6U0!K1<+lw7`h;&J$QVHFX3%a+3cT&|uKV%0pn_Q14#=RoI=iH$us?!E&k3p?i94mND0JC~$$}JZ|M9d#vmr?~U2yi<2k<L|`79!t8CTjccfze(?#~9lVV9|P3c3Zi!%(y`Dt9$RLQiLjqOn1Itr4Kb*PAT=M6kwWN_UVaDsTd`|lbZI&SHKL?S@C<hLrc{g0{H7o7CvKqg!V)Z_Ko;@O~7dRLdqp43L@4`QT^Lq%o4y_emQ*q1!F|qkEO0Y9RL+|V1x{u^28J!;OHqIQdLNxUGjiezI7QQL%P+byINqh;vkcmYkRS1wmOpD)*1>4vWNPntZY6(q&8YDbF33qtzCTCsxlO-`pj5*&cIoi=f;*nwI{>N5!tY|&2Q27)+A_;j@}%vj6g(dbCh52ZFLefTB){%om!1ZYMz))P+=Zf!fxA}v?Yif?A)&*(w!r~Wav?C$G@?v=Z8-O@y{s<Fc>lEP|-bswC?N@ojK41_gs6qKIQm`3EIQ`_V$PkbBX{*9M||1xoBYO9GtjYm=Aj@U%M!ex<en4+x3jHnXlDI@asQ<ypzYQ5E<JZCoVd<f&_*0vbpee(TKbeADellt4V@4$3iA{&tr4lZy9l;x$+qSDys|SU$j#ZIaI+vHR(em0e8<)*_Y)uSOvN(8V#ml1uKI8FcP;~Bch&AD>}r|BEgpujvA@zfXM1$n)?Df*wdmg_OgzEj}fVhFRSv{^qc_aO?}L+@fILby6r%-<PjA{d)l(p+RGe~rBh~_=~v*Mh=RcO<PGYGWb@~Ja^qlaKw_n-sKM0vCC$}fsa%x=_TiaP=0Z!Xb7$xNHepY~{`BMz`BT*pVa1Qu(Rccjfbrc#-nCnI5h27K8$0gI6Tmt7uJ6@LixCl;xY0@#@CFA8y<9R279rwG9g!2p&<{eL@9kyxU}O)&J(Ruyo^+XOUn#}J43Q&C=vk}9HY9lIa9pr7HWHClv|&cwIGn15ZaE>j98*LbX*Zcab`8Lu)-j9Zca&%n6NM>$83{02h5X#aA~qK7qL@{(wHG=CEhs8sQihyDsqq&7=hJ@Zdpfgry~_!BO8?BY`?Kw_v-}uaXiEu)lgrpyVwuXoCO38@pE_&=?`Vs)+pN40^Mb6$I*kHD=(}1uRH17idSd|9M(?v$J$RN7gJNbSRe{bTJ3QA=!iQ=GlX>|I*_gXFT09@DYJ@W_onFcNX%?I5=IWR#3r*N*Z(3OVY_TdLNxth7GuojSWOVeaCY;B-;BkC#L{lgoI#{06JsXgS2vk@jTHiyb>}NZxgM7>>uUDpCcykg~z)<-A{Cg)>L1xmXHMR}#q_3R}Lk^^2H}Sm6pLL}rP`BCT!8!o|({0){EuCi%Zz5+lU7Y5P-Na{GE}8C(fO%fg>Bh@MSf0cCE|?X^!K&9$$D$&Bz^X1&<odJBU>BS$=T(F<tPAHl*7T)sg^pYmHr1q8Z-h<9)h$h&T)1c4ZU@(-0drUVZ}POZ>%jgL_$k};=Y~*!sw15R57)vyHL3T!Jv6XAUJtI8mrg8zQ|Nl5ZsQ?aL`vrFD;<wO4eE}Uj3){)4UF8nlPs>od8;sL%UHJ)&70Ev-Q(Eq^hHW;8T#HhYt;j`1kSUJ!}e}X!CpR=C~)k#5a#%++@#1)8_V(Ax>~I#cc7ZnY5ZR%SlD#%bjL-bM$kXyx-IqH>MTsn=EeKG&%K?s+P1^_16T)&`jdMM>|n*74qj>j+1N{d#3p7XBL?;+>+{nmx)QP8oXHsxjg~=DPWkMLc_$)Di+4l%KwTD>R*t^cG5)HcIR^S|hCkJ)J`D5QajtnPy?QYT5_+v0z5en>#BOtBiL^#afCf7YO^a`<kTSaCdeX5^;A|cp<h%AA#BO2orz!i-9)!0eFnI-IQ{O5?>>Kt-Ke_^y*?Y@t-=9x0W%!Mgyk051YZ(Ky$xtQ@5y>A;K^v9YBrt5X-$g5RL}XVWeX6&mh5$UnEx9LB4x!rIWcRZl+dd`0UYC0*o|-QaDa+u6%`BNGhR)QsU*!A%eehr9OUTO')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_area_tetrahedron(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
