
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import change_date_format as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#r&2CjU5Kh%q6V!x4LRb(bL5Ku$S|8t^#7H0(QH2yFRy+U_Z_wRcRj^@;cmme&M!ZQ^_1MSr<G<s3!v*O|I6mX?%y{OT8JlnaY;0_t{`&0~`_E!iD?RU2-zmM=R2oJw^Edyly1wuF$zrpgzzAl<ce{An>A4-x-N?>F-+}$y@psF6$$x6UcG}pnaU(lJ-<1O4;Ah8vWM{;8)wv&x{YY{7dOJ0pb>?ERX)a&{Gm(Clq@P*+W-v<hn_1<<{&oa2;=4}d*D?R-yNcIOyNTsL=?DAC^>*_)exJkl3I9H^{0)9L9n9eO+sK~?`^D{v4m;5-uDKO#O1i1VEse&-NnCLcwahFv@Hr?RKBJ|SK`sx2t*hMZK|BPP^an8zW`r}$OSZ_%jQs=M%m@m*vU3Nu<wh`}iQ<$=<$lO9(f5?;3qRVgsQYio&kmC)*dyuKzQ)d@pllNpdl#&;W2D9JM-`n0U5+Zcc#@2-QBZ=fDfBg*O*NCM+4-z$xb84x5sWlvn?uGRs4(Re$m>pqR|hQaFcyJB$5$SWNa5^P7lYaFK>B^+RtGYSioSFg`6MjvYLc<A`dIjc&N{`ha0*@Zij#a)_i0$4Bw<aIOj71OXQ`}&=ZVy3vD7vbA>zl>xW`n;9g<Ok09qP)%FhbZRsse(e+HKon^nP4*z>Yt&k7>@5%3bW#wZby+Ch}$Lba3F>d&N`Ew=h#@otvHkt&Dtk!p_TUBV%r^mYk|C{dDrHzRx6oOd%yD=g#fuw(EizQar^J!lv8XGvzZ*zH4nDmG0!kUT>Q-XU?K{3|pj=-uVeJFsFJKMvxcr7QM-41an55X9A!I3VB5)*%Pvb=8XGX&o7}C_Ge6Ap6rgaAqBgmZKEg%*xKb+hkuYvf3<j;v@MAJYtsdh!Lmf9<v=m15Ai0M@o(>HQXFryK4l_$nVcm|Ef6HS?XX79ySr05GIp*Wa_g?RMTK`$Dwx-!|)V${9RfZ{^mxenmEB{${seD?<FNGr3sTiDKh^6rfFj4C*{c*+$Q9>%emM^W6LwT-?`im`=jQaU#D3mm-@<v%y$T{c}^PG#<{R|03-dxk@SIKf9&Mqx*18R!Q(b~Mz|8dd#T8ImR8s+#nOI)S^=2$6JUz5=Q6>!We`RW1@~p<)LMbZ01wNG<y~fZ*2(U&!=)^MtNxXekHX2d95~~<1|%S@8?b35Usu7`<7{XpKwJDJbcssHz>3bbhXriwxaP!7a6zF<DD4DWoHT90d7p=pVp(k*y7@Y>ys)O#Rm8Rw4o0G5zF4}7w&KiqRK(1xmDO_|^Pa87+Nlh0tc-omvB7hodn$1=!_dza`^H_c%;GHMWWgPLZB?(E&PfDf?E8tf%IQkt`Eun^TwPp6)#g&gQ>iO|C($GY9oLJEG^Z=ZK~U_SP)xuMYx|fCajWZPSSh69y5W7BJ=SZG_iYCGF&4RBk7OUL_eX+N#N)9pbmgq}I97!YB~xGQA%v)4_#S|5kLnkwI)}!bFlvXbb17@FBO5Q3rS;b}oYv3q-XQ>@2>8fXWOPsH?jY(S8g6-CYQE^YK=YD#>F<X$jghs+z-o`IH3k;5$OopywQuFFvlb-5+Gmi2r<&z%_O7!QZS#?%j^>upKcjXAjQc2?m7iTqb42Yp0x}bYo=><zzvvju0XcepXz}=2$=9yoBfMoHo$U0;@cc4&pX)!Id3u}cUv%|+v8BS3E_*Y+<hUx25BktXpuJ>38(G|V9%>2XO<!uHxlQy^Gmvl-vrP6UUpx-nKu?^;p&9ov*}Nn}j+$|CGh?Fc<d>HE`0U-xqsFWVZuY1#8S*pvv^sVu2OjG{k58+khZD+IOl!iA7flrl2N~@6qUd_jRK{dqObQWpm`!7>X#|Qmy~r!ExQZL1)xWOr;N)I<BjkElkKWM6je(zxBkwBhE<FIEK|pNuaML*v485|y3cH8B)7v~A35D9dqoVs2P;i;j>%E3LpBSQ~4@%}?hO&q8pkxYWl){U$J9izshI~;bn*4p~AE~FoT<lv&e<9FXr?=b1>+K7P+v0k=x-!nRD*ev|`x;%2kVX9Of;TKouvn&%fXg@owcIG#kbIM3k=Ebwo{7cu+tE{~Yb19oo!Hya6KiaeAVQ$Ffvt+CD?QPBvh+kZhxAWY#UTqsPnHEDT8sOCm621h_}bmBvA_K~dXYxJxh@ZO)F5+n|IFToj5B2V0wLapEP<ob+1H3Ky4pdDLI<7eN4DzW3*47~5w%V#EIZAg(b5l9nvt&qpQU6iFm#=|v-D(H355SXFMrXqN*6o!{8{t<{{i92ntc')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_change_date_format(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
