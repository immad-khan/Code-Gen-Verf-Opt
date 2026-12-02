
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import tuple_str_int as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?RU1%It6rSB=lg+MavPsQ<b|-DIGcutw*`JwdsErj%)JEH2G+5$`RU8PmtW;4@B4`z#`p{~yFQFAt5JUw39>gEeRuC%Gr(h+0a`jcAApYEQW_RZPZZ^SrI0?x;=iGaKzVqF?{+y<1X4`s#{CK|0a4p@lbl)`FYMtaSwKRw>A`ZuE97~_F^dhW*ztoZ-+SoNEOD|h`1=h5~zf&MO=rvjNMQl0Xt%^pDf#|1KjT(-PAMx4vr5OG~w1SyKJzB8xa$XC*{B|<d8ZvzRhy(mA-Ng@74uXnzwp$CF>)BXkm*GqmOXZ5|5iQ?yE9Fvg3U(KLpnU5O$2)@$pS-?5_^!PFP^4UF#Kh9;2PYoGND>QVr<p38y$T_%LP)C_5LpnnfPm9iA%s<oR)!9NX*ggV%!7S!03N^v_y8y91>DrYWNiS%1PBX+3*r!nIS`8=9s_ZLc5?tD9fmoKF>!{njIx5#Md_jRQ95BRGQqE8|G`yq#Nbo1i(svXh}TFmgHwY<ERGT}Qy{|FO+@cr%5}z|>W+&AwJ2JnUes+kIyr)_>tTU%VUO00smqG1tCerABqFtxfniQm3$(F44P&%D#$;$z`~I!zKs#4{b{RIVJ-YUIGB(mnjDRvILEufZy}A>Ugdz{Zpq=KyDSAUUm@7;bX38`>aF4aiL<APm2+o4|1H@vIZ7@~onr7FQ%9gU}qXieOmC<q$y*OaAJ<>`>ma>ucbmWnNi^{gjlepVbUD7Dmh-4D;z(#FIM2k8`BoQMp!+ZO`df_--z>Xc;EC@C;=u+)76V`U~!tQ`{7QsM=wCJ1EXXsK@pW{)HD_Umdja6C8bf6yT8O#HR{v>uKn`!6ZeR|c7@W^~W4+=*c=Z+>lTX?M5eMkE=*$D{>HO+ZJ(s7cOt6EXZVX28Nw@Zo_a<rIq60*JKV-t#WXd8c~B<YCat~Y~GU1Gj&zsNX%{RQ^Wja;PKLsHgS&iHbqBOpmxpk3O?NtLH;MJ->wpsr=cv)c91^@-0p*ZF4JGIiM&hLNGTa*FcF`BfQ3(d7kbZ@mJC4aZgE*Uz6lA;T|W%Z)w9TfX?J7W}v`!RxT6^h73>`01HgXGGBPrAjXquBDVIg$M~LrNHfh%-C4$G8emScuIzz?i@Tr?@XQm@Q{*)zNTp`fX4t+drANpK3Kj$TYU&HQxkl!WDy1>Cc?wa^iqzm>G6S!Z4`1K78j|eu8B<@4zUUiqL+sm+;0rIcmd2|nmhQOI{hb4uFBFc_N2O{^>g!wJK2`rS;srJk(0sNnS``^OB5NAQxIE1k<%d+ndxq8l^Bn(eX49!HdBrCI<oHm`?vG=$h!NEmig88`2VR~LV3(iBrP#(8KNtyUw|F#P6QnHp(Ak(^cpRX9;iaS8P^&Nt5B@KB*yOMga5QIaV6Lb-dl4|&Kr``MBv>kGK|egJq0ofQa@lgikdlnBB{x0Mi|EIMO$be=DOX9(4b(Qqas3ycn%Q7L^DQYmqTR9tcZ%kmkcHSks~Q~DCL_`S&qvxFi~jAx;Wa!XzqyarJGz#N8;XfgyzKrT$ud$U{;g0aL%yhcgQN-9IGaX+cm|&@ulx1vsd_mldf+Nig)G)71chzPpLK~>E-HyNtuwd*;oE5u{leJS}wRX$<FBg)PtWuxaRglRZv_)x%s!-smfRGhuaVnhdw^ol4xUla@1Sj<OO30&l4AD%<04Que_M=TjEGPJ0^<CF>&AP_S5uLAf_XvbLRyR>@sXcY)54GgJ^0(4^UV^V+{S&;J5JBP@C2^d21MtIGH&25xEL1@nZ*hOsSh+>cY9!j8caL)ZXTGrmGQ9Y%99H!v|1L8S8)FnU=+xOn@mly<eE@m!gL*yOr|j26s{s-E^VVxP8_eZy8>JwV65V=G`A1xRj(%kJM6+Cdk8did})4Y~$_6KHc)$4`Cdh1Ui1{d6R>V327Th@5x{Po@MXJB(I)~+IjV+{o;dV%+g)+w=FH~Q4KtDT@k?Z+5$iDI11G`5U$=hMp39}`uLK{!R^eIRnun-9{v9BSHIRDr6sI%%cPWfq2lI(%M7ab!dPP*-o1Zqce;M>{SOLX%83')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_tuple_str_int(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
