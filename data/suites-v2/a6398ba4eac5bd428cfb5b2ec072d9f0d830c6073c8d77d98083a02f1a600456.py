
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import heap_queue_largest as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~$WXN(n96vt<FmtAlRTfn8WQUWXpf{F@?f{F-;paL6LR1~5QEHK7ZX|Z7U1D3>C5<4cg#BLC5i7m1F1zkT_qB4ptQ8XsHzTX|@&dhyx>U$5r{Pw+_+veQ=J@=e@U-yNEVT`NnuE_uC?30H*5R3%-gT<f$%mnlDu&Vep4OCJMSiL}RP?N`Of0GuUtV*}0Q?%MG>QoXBME{~%MWD$dTH|SFufhR}r=pcW<F){$Y)aXpUGes!$^AebUrqO`^Y)FP2{ikgq=3Bwypu<6LcUgR3-~<`yCYx5-VWOGjo6#PuFAa~I)fexhJe9f5E$t1p`QQrmt$*ihag5|*8+;zeE|csTL3leR%uOYbk@kPqroVE4y+O20MJ(OasvIpFfbNO0Y`$_U?Di2>a9VeiLaBu#DaErNs9>EV5J=P5|(pph&8PNvLOc1DQ0OhU=Y^9;1GY~SR}Wnr>DmnPd5f%ck^`|pLX(T0-v_=iDBio@=5f7<vOcnhddR9MN^^yYpTDmx<FszS<=3o|0$-D9R}A!P<vvOjt=?-B<rYzPtNL+)nsc8QChNwy8>{eFha^>l$1<Gn4lt6m1*Mbw>1+#9UwgGC@>>Q<IXA+>ygH7MOBT`%(y>m7C06h2aX4b+&TfwG4|F?)~l-Jqh+t21DFeh)141a0t@^-^euMM+QVi}d7zoTOv<sFi&f5|0_6y|J_g``oTVs+FBaZ`hP!xl4rroVBrs{|R#i(-D!RI14Fr2_brq!S6}iy8!c%_-SPGVa#hF#IC~|^^XP%|T5)UH#NYc-6v-`lYwNf{*>5EM_wWkr~d>UE?&ID(HmEdf!9GnBr1uHU7a{_0;8#;?C-WdcfoN6zLo@;O0jhx}~%FMGwyv#IVk|&4sN>~L}gSFrSK-6ws1TF?^3`5y?boSrpB8Uu569*KE=_7+v(P*R*TEhA-tq7Y+D?)pKtfq5#UF953|Bx{iyD*e>TFesdD$Y8oqBOBPC{fxvupVpx8^I>E2N7f>=|Pv%TnVlMSA%Peq#KTS=Opp%wct8%J-7kf2yOy5gIf$kaWgfp1hjjoF6}5xl2iHX1pcZ$D9d(Dk*HX<R@z1rhdCw{`EGRLeh0W6+y-t1Ta1{k`u}<1_`owKvM}B?=e;Xq?-a)%cgBb@7n;43@z^^m3gvzmxEtI9?lnrjt0)dVb}tj}rQ5+Hw{h{nx5(}TTfzO{0q`Jr2s{iP1&<iziKV=CC=u&MlFXbZ{KvrK;0f>)cv9`gm#Yb(DhZo7RPnO5Nm8J(XGiH>p_g=fv-C8020RO%1J8pOz>DA|V{hG(2xN?0hugsG;AOBK>;SKTSHT<LHN#L`u~_>$SDe-#_mMW#q%JWV;hW$sAkJqv^|anCy_UP&H}tLG*j-*8{S}p$y$9Y0pMnp-hu|adG5AD3H@bXNmuiM)nJtFuwbQ4tr8xhqmJ?KT%wFv_8aOn~>V*_B?gXEK&%qa<+lbkN(?=d%@-=m5XF6F1w%?@NS*Wd*uA}p_fUP4vzNncbH2o5M1-=H~s4C464S0=z3%&#2gI((Ivo2`Q<Ng4C1iyjZ;3x1i_yzoG_#4oiItn8fdFrSOgR4`Ev7}*e`kBiq)AtA11O5bm88PlgYFT@7+!(e55~%-gx0Ui5-1D!};32L}L@!D0YKyZz&#wP~e?bp0%;Jx)J*gx-z79%drIdD9+7y#9_2GqkgBnl`dYS5S^Lp4KW2=tHcKgy$1E>depw>(kGlqLXubU<wG=mlq9D)93f{iUYG<Cd{5}&q;L4bi^I2Z&5gCSrj7*=4u1o7e2pp5mG+Tr=)()fIFgqbAh7?p4pR>-fRx7Z#c{9L-#BJ*`;Mn;=aOD1I9h$gGd0&9v==@!p;s<nf0V5~?g5}Da^c4duniVn4cp-#37=CD0Yd<}KLYP>Uv2M2*EV6xxL<vVB1e9x6Z+@7uvjns9>O=i5VZH=ylnp9m+r`j}d1UMWV<~MkA&~p3ibUW7c(e9q2p$E(2e?BA35K08cfSF)cnHIP1vL|eDXS?i)Ufc<;6J#C}yzFUC*njlNf;a!(oq}$2(HTY#F@Dcgj$@kKuf9Dukeb&Qs>xYM8B^mq6gd&h1@pnY#6giSP~jJV;dcs)d9VPS3>Jb#;1qBwI1Mb(b{*riOw)+)TpgxcBt<0KkWfAevH@=-32#jcQ*$M^4Nnu4+}2AqiMOmXz%nz#QjOk>JvGH9le!K=`zq!lI>ee`x8Y7A7W%FugWV{B$8t09)T>eW{<^S0=&-E$X02>I>F(c8mP__im-<Kzm4DAkb#>S#TPx;9+iR-Ltr5Hpl`)U)MLMBz`)V|_3gp1~;5;+k8&;)OPV_>mDzthz9Ax&NmDB|X(G(m+xiXlrwAcAHZ-U?FT|!|CtOaWd4hOPb9yvaYW5{kX#7il+32Xpe;4*MIxB{#L8^L-8@gFVI>h1')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_heap_queue_largest(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
