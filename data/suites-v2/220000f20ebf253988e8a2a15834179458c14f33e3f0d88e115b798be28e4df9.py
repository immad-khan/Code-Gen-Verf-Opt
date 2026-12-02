
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import convert as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|%xdr(wW9LF!P$O4)W@({;IM2yHN;DBMNtS`hd^NpyP7|9|6hL{VCYl{^FYDf+xDH*vX<cm^KLvdHbQYJ<~5fK#xVI<f9K@{W>=Wu>_cQ3zd_n-aDZ@wJ9=llEJbMJ12lH)j6lM180k64ag&AuGFT#e;Wl0(f;Uu-24h^=Ipc!W?q0u>L~koAeP+V&q*)ELR+b1pUPdw90R*FY@Q!vE&4+%Gng8HhP%V}!O(+*+RXQ|K;RnLKM@SZsu4s|FEE$;z#(*3WUfGgKx&*dAYE8Qo-P!;0D9v;&^4W%83x_eV#Dn`#YL=D;Z5v%|zW%U`_FVYo7+(X8nc7ry&h$f1mOUnZ_M^z0za*#XU2DiljmF<eqDU(7rk+Nkn{&jHVM1D*vPltG02G!|W0Zz?~o6EsB&f5dM}RJMAZ&s<@<If#%y&q&TN&r-dnJUry0-n;*iq4?!BAm+GN-YGKvZ1ivNzM$P2UK(b)?2zF*`fe+)yp1+t!@31&u**TlZ#S|*m}hFEzbQjxSX1DJrR_efK0T~<seNA>Lpw@GFL-EZ1MWdO&jaH8RT*Qi)^IPI;-~Q6oIi63*dWnC37@*QCCQU-G+2|B0nrVr0^_b;tg<&Fo*AMe%5h7pCd|9DvYX5XAi6TwRj_5*sq`mA42X+ECAw+dfp)|*ATDmI-{9VvYeU3<xcHrrkB$`T?1>ogRp-Y4I?P{QqVt@mFn*jLtJgs&3B{x86gF>9)e}PrwW0Fu@&4X1sEeF+41LiKs=j%C!@0??oroEVh!d}7z7@2=gv<s*k=Ym@WxM5!WeaIHAl?*J<a7_kA=++0d_*Td^Z7C9h6S;~a1a~nE3pgbEA^s-k}$ga_4kqsT^94jP{P|?S98i@vAcwL2E;e$GdBCcCx4j`F(5Af!FjZMOF{>U4iFa?$v5a+UlbEDARe8shsMJ}JA_2XP^5!BscyBEmrRLgK;g=}53V`kDPPWy4oV`?MISJ+-9*y>#64GBwr&a=WllUZ6!H8|!5GIs_B<wO0OHXV?EUs~gmpC$1L9(h_ozy>`%@wY#KoPrq)GN$dWjei7l%7YBIb8IAYwpVd~Qn4=GDqJA_l~x`!0BgS!uH=iH_kQ(T(#sRl926Y<>r!gdZ~gnJH4c2hYj5!BFJf2%6gKe(u6aB4&t-xi6#^QAdr+$OZxN4d(Z>W=}uzjI7LXkd-w_VGT(WSMWCoCE*5(;)B=aDfEs4DB<%wLz-0VrEVvl0fnB+HkS3omo4J23?)40=3<qPB!eEg4DsPtCG51cS*fE3BSVop#Veq)_V+mYz5$5m>@v$mAuXnF1q?-2Hjhh?)<n=ZMnHV!#3$3PM9wp&&y;=?*<f1v3X?>cgoqi6*y!xd+n#xyKIj2)8_}W8BXf4rJB6W$jZNc%%v_`BLzAJ%@PB9#bpJ)nV<KiKGW=O<3f0Mzsb@f;=hq)B^RIqS@6iS&d_+|#k;SEHL+BHhA%4iD1pF)M_Pa<r2#AaAsy)L@cXkmmAf9tdzKPe4diq6-p-6Px%~@lLO3R6up@=wF?xza;yoHDvisXFDvEjDA%`@T|Q0UnyFFnyIP46gx5}xz66U_@Ow$_uC0rBW!%9LZBC(v&bfI@L<`T34LEqYH_DB<TufK^ZU+<+>Q2E#$pxKw#fVr{CoK`7xHEOGMiE;#;(Y!DD{xBp>tN$0)m^fA$oB2AgCyB-r9Ye~`o#G{+^=NY@1d!G{<fVeo|QAOsiRQfIoh>OqP?8-TD_a+eo;$pV~rPr_L=nV^qi+7Lz`dUev5fKC8(QSMB@t2NXy(Bt@BEzq0^oYrgKSsn1MRGp&Tm5ipIsMiKh}#HvYZ<DX)J9fjILONB2i8=3D;H{cgTzX(L37~`3ngQw)UC}mCTRc)ZG=`XcS~EZch*4(AJN8~Hx;h)TFC|h@eO7yv#oQoZ6q6HC=y*o#|P&V;^>PjAl~layIot8&yFNwKwPZ+O0lS;%YujjanDD$dcI#)On+ElDDoUUeB0;r&t3HQ4M5yR;M$76J!9w>F+kjg`ebgRaU^{+XE=zB@@cC--9BBfgHXadm}Y!CU+LCJItYl{sC#Xx-|8Ux639@bgXtqv6KCk?`!gWEvbnM-IOJH1=9j)VnSSK0{2wF?1#<')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_convert(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
