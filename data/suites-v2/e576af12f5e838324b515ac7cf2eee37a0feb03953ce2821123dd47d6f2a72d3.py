
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import fruit_distribution as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}45OKg-?6rO2q1+7xlGHq3y)(3*kWM(LIN_@pc;=&4o?`NwZJ_wR&Fet%v!H$Iq8`Q)_qY^g0wfNTHvm~%}fjc+cuwmoUDCcXOnLFoxe?K;}nJ?#_^PTUUd+xpe=_m5J-0IHL9l2cYwH51%Q@eNX+&*2L+O@5?zW8!|YS)hK)8WeVe}*OJe>N_L>@(yg5whHhtTd3FhU|!tl~!c=e`MVjt}l&{)mG%%hRtne^JxXyWyoABvOikAQf{mt_S*U#F*XXS+Qe4P?p2WoYg?hC4dhZE)mSUC)<CW_o6C4qO{NS~U&7gMBD)RQt>h_h$lg|Dp+bxf8gv;CeqF<8kA-v*7gPgTAM!NSBJQ(RCo~QD;0bcT{JcgXv|u(10-<$NN2n-Bizr;KAV&;&nc}BKgr7xicFPeNpW#xeKo-{TRk$x1vMQ9)LY87riAK8p>LezV=Sr>U*BZ7<(EY;tOO^E#O^;MaLifZbG}@^k(VQ<<kjT=IqP&%kQPS`hBI;H6++cp*qG+VkuTE^1WIk>6dfe=ZmaDFoXcI+&^eIM1RO-XEhMdsEJZhA#P{JSfyAAOaEw8K~LFpQ0^{Q{;q(G`Z^<?!;KA}WTLyK&6qjAYcEYZ|khT=hkIl4p*DPZ|wMfU}nCi62~tsqf#Pb%GE$cvfS?Dk!ZL^R@8CpHoLor;)BUi4Yh(4ZoblFSk!8c~qFi}cXZs5t9)D=Z<RQihb9H1#b~A7dHYSD_MdUyEB~l%@XaXw)5Qaa55?`q#z2Hsk7XTn*a%PmTk>J9HsBI*gAupfC8?&i|WiXL~%fO1k+#g0Zv%iO84(;d$36r~|)Q{ePx$yWg<SO3oUzKBJkPHf)dN?XTv+r<!Uk3*in8i!;myiQ5-_fs<<J^Sc^B?se^j61&f*c6=-?!vmgI2HoSTk)~i!j^EY~-)b7TfRg#e%zmPoJ?Na}*aWkzc_Ffol-7-TB|7+U5t_3hP6BI2JKWAio6)R?GHo3;2c{&eVBi@^TUOrTIV}g?Sw<`x%zi0bhn!KKgEhVom|3K2t0Gx6!mvpq)^bpPPbsf1CoP6FR)bQqVY?w8*QmmHADx4;cG~$|`$S6F!gfC(vE{cJY85j4T#*)<#z9HjSbt7ow%2tc>glA@ATO9XPb>2k^FwqCK^uW@n~W>S^{~{pU$O)|9IsC%&Mr?D>x4g>)k#gU*5SkLlCX|?vRJw>!gWi$UO=|yU3GC0cxO2WXhq{vgTr?4q2%q?=E1CF6=T^J35uy~LV~W!Wnc6($--20KtZApMK=foZM0U}MuM6|)~xfD76R_XZjfXMaX%n>i@x=TRJPZ-ZH6WRnmr>0hN8(hP>;pE=#)eOcI1b&I@qfBV?b9)1wQXuH??ZLAl$F$5a*+5DFYZ^4oR+}4vuII#t$Vlu{a}ssU#Nd<r|5slLq}*F`9T{B1lYy#})o@I@_z*^iL8rQ>egyrM)PzYcTfxZ98=UoPMB0wK>;*okv^SK37#4O$Z*Wm&BUbj+qN5y{>5!Fj)OBNrKq69+aSP_D?Cb{_3OM*-Bj7BN7Lw*BLPlsKYTSGVHP$k51*-*^ImY_-rJO@HS<HFBHk*Iw5*Pr6q%yN{Z1*TYkBMG@IcHsSHsue`|6@Z+%BHyVdtBLMm>l`ZNbnv2RP*@RMQR((K}ZdYcrODJ9&iBmo1_Q<4TIU5Deo+BR4(<dy11D>@~4fF6HNVgO`q)_R7`BjFy!Y}jcYEN_jA&jT3u=cK?UT-RbkM9uC|kf@n`((-8Ak128~=H0UqLE_<NSXv$$d{i--crT1M!_3}Bq;l5xYho10E`|Iaw`H-A(AhWU74a2w?WbMlC~{xT3rIBfVFhXXR9Gb?6sM76O7uFTK%P~CPlzOIr`AI1aB^nL<LUqAoYML(phIB1lnT$1smU1)y%<T44HeLHEiZ724pCH)b1r)3sP82VnfUU7tPVmqD>mnxnhWDuT}QjLz<DX-d&H)vcKm8PgOTNNXA<Au5|MPcR#GU-P`12(%A?Vrbum%sai3D+Y2rg7LMduQ>U#PC8060?Joz_?{@7;Q&?gQY;e=t2N~GH48-^5T6CV%~Wa0$OmPe1gUSj|?bwbGi?v>^>t2iYcQ^HD=3Y#P*<vx{q%O+ewtMSt$D^)KnYV{Sf`j5gYzSSuyK`r)OW;u2=+V<(rGvVmxNyY2coQB2OTbd^zl^>L_j=BQm>(AuckF<1G@$bFdEH-NGS|xD}%Y>EqNQ3x#U%q`?<-X!3`Vqxy;u|#LDS~RdgeBDqWl8UMxF?7ou~}Uqt!E@sk*d3-GxDu&rlSrV@;!j*D)E3xT(xcyew3oZW6Wwz063<clg#?5mLI$m!e(rtV|=AZFmY#2)PfB|I;3Lt?-isEpE3mnZd7I)FF=OGxNwuiD2y)8EBZ@(tH*-E9rT-#)ficewfd@L)gOK-)V@mzYa|A6P#%^Xz%^Ms+hmkg{e7ufU~7+dA*NJ({T+XC!&sg1RI&JHeXdvwhO4h@&7#j2Akme-q#7(&vj>5yV%Jv|<p6TIQPO}vv{9=FOnSG&hH*qeBK$2%6FBa+3mOwHHr`N-;<o-fh5f|ojv%3`cUxD__~vQ>4O0IDDc()I')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_fruit_distribution(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
