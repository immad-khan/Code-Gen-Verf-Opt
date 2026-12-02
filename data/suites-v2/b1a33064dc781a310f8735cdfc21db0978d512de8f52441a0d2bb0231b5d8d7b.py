
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_occurences as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q+OOo3*5an0VcxDn;jjLSVW;Y8}<rH&*>~afjb)uZfC(s$PiAaD%e;$AaKhk(((In7lG#*}mfcbf@s_MP{S>JyC>4)d$+TMPy_4s@qp3jYYKm1%>oAdB<?%eys)aF7v_^;y+ZSFpfeTKGweTdOJ+4m^A-JTCbtKX(J7urD&=3k5-pQ59`l6gH3^Zo9gUxw!&PQ)KWo8R60ufy{z9sPNdeS7gTeVtwmy<C5<&R5n#s&l5sAWOmCH$?v2=0Y1O3FALuu)&1y^(3R4$7!9ldSdy(a@TQ1>gyBkcJc4nA_hcAp;P~HP2T1g_4%8&%8|^&3k%YnR-@qe&WR2(zsa7yVXFOwcEICJy7sfppro-^m_{`S5C3hXZr)}s)FJe16aDCWE`u+9XOt1w>4<P!Bv0a&%VxOcaA@6<@VQNE)RGsx#YMdlM(GK#6~a2%_vo4hOh_Bd8v+V+Z=uww0~f7qDXelxn>y(1$<PkJqmUr*sIbJj!B1x1;sBeZ*I6y@+|h`(R{NqBJ%c$ad=yw%4O^=PTQWK|3uf+xNd1?q20JZBa2G}J`A-9uODP0fG{}1*2;Sd;(2-_`93Q*HnJnG^u}!fFM2Re<(>k1vczFao6OOti0jH)*#b8G*5^yG1GXrPh5dmj@apL=FwvXEmvkJ^j?7lxb1mK$}9yP3sB{bYh-H0Jpito{0w9L8933S&Aj#&u6=6qtN&mr>VQy_9RW*elg6|-_Zk)JP(=|K2Z7TV#MqZYbo(o=eOL~jaT`W~jSvGzQ@l`VzSSNm+{*i(h<*%7!uiB56oOOe{`@C<i#I7yX{EC!@36;3LxjkqgR&3`V{5ZX2GlV>|;d~$hK5j+AwYh-)TX$ocHG_9uA36;kuFuzXD4@^?6&XPPjY1vp}O|1!YBj^MHUBxpZ&MbMvQni&~gc5;vq>9$<CPx!9I5NeA_bZ8&vuWMDBk5MVV|J(3eiO)b)f)1bvCj6v57&>{z~rtK^K@D$EnpSSm*-N+nQh9e#T3w2yE!V^-r}-|+?-P#1E>g>FQRVFsPYxizD8;(a$c2!WJ<Ri6a?PekB`6aR}dJ7%MqB~Y=E&+n<{bEQ4sRi)0Z@r(1nUe{$83;j~@OQ7w~iWt|q$DCf^18N{YV0D#3k8mzz%m?;XJIErHaQbT8#Da{^^VZLQ&_-9#=%@b2<dgyo*SfQLROGBG<a{U-rT%gIl)u0u?WlUtEm^SFY+BA(Ey*tkqF6?mny+JcJb2)SNN+1dB7!^-0pmq`OYc({tN2VSHd0f#%fU6W^62^)KACn8ZhD`oG*d^b2P(^Mj7zsqSaOe#%&ilQ^-F-)~yqnB9Z4|WR#Roks2!)_X1Osgj1NhvC04CU6Aongo85b79+x>{vA?k^vIG};meLrW{$90<){kfkBO`Fi3#zzbj-pgnO8dY5`m350e#tEv5FE;}<kE{4b$CoBpf9vCbvhzMwO-jX?=xH5_#)_73JV^o8ArYTa`#lz<FKe*{F)sjrclBt{|*@_-zXE{uX0;Hxu(-0E_0$iHyaTS-;=J4ed8Sr4Qi$j(+VLR&?k2um<a;c!xX5A4387HUkK(~Jq53!NokXrEmZ8CmZ?UCpmg#F_gbL3*K0C=&=%#ms{uU8AuTT0Pi<UqE&rokDQ3YPw}rEb|sUI&FtzLzMUE{nw!T|{cqo1d&@$VL_PQzaG~$0>f@V-w1aH$}Yr1cjw}1B!%cAQGr7`vT;Hjh5?U%YteYuRSiRGVZa(!2#0_Tf7${#dKaPLG&uk{dI1i;e7aBchWiuE*cxyNauq4YlmcU{?BU{ZxiRgTWV^K0Ti>VcvIbVRpxCf`&|pYhOw-Lmm&R+S9e7<l0H-TtgK8Pv|?Fr8O!`GX>~G(<#cp|)z+45^8+U?8K^O#6BR*<%0Ft2T(tz9APf%>oUPP}`6ft6n8F0w6*p)$B(t48(S2OZfmz#%|M{wJ9kkN$ELe>EUkyFH!dVc&(q%DT&MLlhTyPQU5dJ(n+>dkJU6Oi`yYnzN1*}b(-EeG@FZ*>Bpn*h0-lK?oi(tJcFVMXJOE6D26wMx&?kXvxcx$;oqyJUH@mi_$NuqLmqmQc7qQ2J3W1gbvP{k(#_dd*8d0QM7IuXT8kspsK(uqw#4CT;xZ8aA*f?^;oL%dZXk}9eWN+EhBVhr6#I}_Re0qXr9?wip_')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_occurences(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
