
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import list_split as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DVTZ|mVvFCBSw|8JHgKaRjAqgl#hJ1vdh@j-aWMd3I1Rfw_g^=&zdw_vVY)3{40R)jytl%iT1j0hfM*<{#<|8i-B9icaipM%c35k5H5D||EoB`r&_1si<^>)wpJa&C3_D5aKOm|gvRdscBb+7k@jImR^eQx_tV@Vq{oh?mgtm%w5or$J1*>tuxovEfX-E?M}&TP}Uvgusabhb5}t6LuQ;b5Q*LLd=xY!JXOfF<}9+JzMWH2_BdI10Y{fN@X-Fa+SpHmJ)|wHyGP!&1PYeGBNefMg4Lwt#C3h_`@73;4HyO$(^CmLz>8iI)L52Ea-Hs{pLQuSWw|4&Yb-#{*c45(BAl1%TrKtd=DPnWD<IyS7hXb9Lm;ZrRyZ>H5f9ziwURpL6!6&5^hH!t*)(hMPzfo(SOc08YYpp9Am(04K}zSt5MHNgnApL7M3s2t_b`t14R5MeBKJDIZNO2zj*eKq5l?&c{cjg1iQk;Y8k+vGHJ@@qhkE<V{R&t#cNUH#I%OP1O*TxcN@Q$8|uHqd_bde|su`FUjnNsGwpj6?8%_Q4QU3n2yv(0@T|ZLQClA4Z#E58zm8XTZRsYY+}b;p14{3ZY8?oan#OkDk<76_8JWjDj3ogBpWybV_S$OLQa=3l$vmfSK%X{PpheB9ZSBBC3DA4g6;-!iL&DOutH;yRhCvsB_PBWEKx)sJ&=-&6~mC>a>5~|CfEp-yQ%bOHxX_m7ov<v3{<V?AZx$V`C>UejXFH)E^Cm~T9gxmg340Y*QK%`sd!LE(Hw((IApO3rbkL+R2)EYNPNs0u=tRcAW1Q5kFbd`!McK26|q6YYKRRXHjG|D0S=&+I)I+Yo=;*bb~#f`_@|RfulwAR;sTQI|9ry$sGV=hWTLYy``nT~P=QJg*?f#gQicjWO;C>CrN?rUmsz@Bf$X5njKR&o*D`MDroG>3i{8wALB*hapb_~KkacFyg1<)ES!Bk<=KS>nZ^43w5lJf}2CZ~1OC2-^5?eL~G=$GiRd)xAvRzf{zGBnUFP64yq>{y^{RZ_CqB2-qM}vA0VxZ^CWb4_32M^9a9Ui#ujSZ*I2``TPZ%=LBQ4i|eyK#%8c;09bueIL<umNqw-<=EG7y5@A6CaHEbF@wq&5{I!h}}3M5oMIafWx|kOLJQURxbAW05;K~jLJi~fY}7oYBI_mFOSkf2~8RpZFJ0gw>(PZ*J>WqG?g>k6!A%fyGqhT+8I}q9u16saljTE>Kf~kJC>ODmY41JV)0h;#GWkPlmN-AaGKBG`oKS`fBbmk-25kd?_oc9>Vi2b-f=1y1GoghrA*06&0C^O`y!Y0rAtrFiJfy#Svbcvq_RbZqKONA8H!;m%#v?Bk;;|&*6Z!HN01OJh75yLGJQ)+lyXWhvT8}^DG5qnMoSCV)}!syzQVXJ2wxI`W(Xg>q+OB92#T1m@MpaZEqTk?S*;O~|Az4m4{y8s)31vq;LBG;FYP)b5Nm-zcJIIAyy352JU9Q^*eg@}-LpnS9w?lK3qJ;60>D-P(*R~!5_84@Oahn!FvIe?xl+GOeYElG?({6gz@ZGIAEG1kGY^|xGR>>IWI5XqD`mfIS@Bd3xab0IIt;R$+>tvy-M_hgEmP)46AU%GDXL6v-#By8Oe_hvU!^{K(Pis*$eYA!;z-iA2990B?*Q12#^sH70N9C-ReRkSUB!5ERYPrv{9MV|F+b<@h~cB^#MG9t@r4SBx+@N(NVN;uUPt6EkmP4767`^@4aDc?uHSvm-Wv}*B4Xp7#!qg2aOPVh7&axl^HF^d!1VyW58wu-OO|C_8p{kKwY~}48EOsup!{;SFeO`OGA18gE0v3zlXl@Pq#fPbh&*zs=FxIRS2r{kRE+J?k|HJPb(5a`ORN=^1+!}~JuS`TEVHmQK$98WxkdJj#z>|2X$?&M$Q_?bso^R0P;RszCLg4gMJyY;5i=BD<EtR?DiN>kyjTWU<X`&T@yp_sK$+G*0&p8k!rmSLKL!x8UT=N5sxc6jRJBSkPIWb%^#u{74$tMj1EuBfZU=BDfV-0M1$BCgrc3<rWJ0^EQG%4Qapn)!do5cDymI9$<@nK9OQrM<g=^{<u}+Yhp_vkyb_|-`G})JQ=3c}!iB0ARsm!wbaHP60$+5l3W5G0^`(ll95qZ7s`Jhf~_Y<wr5NmM-KulN>6w<Q^<!*p+jXlQ1!$Apj`GQh1O1Y$?+rLHb*jQ|iOpYnApHc&`uApdfM=39ey{6b24dGWTD#!F{36*>o^ZZ1ulKNLtnT+KiQ(wt+hAVnJu}Iy4#m|A1R{RWA^K+`(2bdBDN;vovqX#~t_1I&$t{(#M3v?0w?w3qD(|b4>eGt$?Nj^E-&4PfJheg^%KhVs<=uKr`I?8-pL|vazAyPYKPJc^0T+pnWhxV}3P6Ji!uA9^}xiP=f?P_iNDhU*wA;m@0yel$}?p3})Itr!AC(3c1RX$DSQ_Raam(NtkuTfs2^yeqt%(M1ah|$Dg@oow%j+=}`-F&hbOWSrkgPg}wMc*m=>O&<44MD~lNcx9Ey7~0;$(Q|um&z!Y1NP=T3(BO8%M<qse}mX>5&Iotzens5#O4rt6tTw;`vWVs?jHvI0a?!SbZ0ZXN2as9#}Uhvf+|!n;Ve7t7ZKM$F#HpMKNE?=CzzD|Kgs%+w^G$Fro5F}XRs9Olz7GT834~xD?TS%@%f}jAnp8K0PrI1^^)A{<-`igZPau(u(WnbJC{s0F1TsoiRfqm1sQVQLu;Y+j#HoTRr;;V`A@;R9F?Y|pBlZ67!76g4Ay)_5kIMCu=@b~1;85s{;K+!v8+NWDqJgnLv{Tf)%7M*k`Gm%W!8diE5QFGDok~`d@ewzQAsYa-{1nBr489i)%Xg=g!xAfZ)s#|X{0MwvL5J}Uf$N|1q-e8H!K$Qd|grh9Wq2|YmYtRNcpc0HG#bId!keS+x+#JBRDJT!TjL!Z|)qu=ZjKSePU(v`rE#8;hd5*gzo})4~Pcg`+$D{;NR-lvL*HQx%`KSeT3Kn#QuX=gxJT3eS+Ahi9HU3#SbiNUB=%^rJsh7Y7(EtpP3rKqACugGb%+91*!(-03$LHCDJ$!x)Nd@Vm@L6h*c1)A~uLv%~=eS=`gSkH&_GcSf1hXT?20Fsi9_A_y@kTJY@a91iihYf|&JvK$r5Rqze3csDj;<KrPOEavo+Mo9lymbtzpmTQQ6$^O@z#eC<W~--nKJn4AbJH(r+FSDdO!EoZdEQk#ilxD3QNTC5Lz9FA0PS?<{X#CZj}nG%v#nnIFcW0L7C#wDi9^jQ2C9bPV}ND@)62Mf0q=oYJO0`fPIt}TdrIpPpg@kZT6a8u)M6%)M2PAVq*L_k^%ZnOr#S^y`2)BF$4+h%<')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_list_split(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
