
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_Occurrence as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?SPl()97|%?SNivz~&ekp!bobB-u8O^SS?ko=xb@()I@&FW&~D2($Xa==s1d}2CoA{|ym{~>RPZc%8qtGz5$eUxDAY^GTzaVr9gsEO%O-jM^O6}@-Xt$yzI^Zd`}@9~ylNQ6L*}FoKlZqG4#Cy9wmq($AJ;D6eY}ONc!|t-2~u(|s=*$9>cHZ`Ev9S0lI<ZsUM41Wi`uZXNPdmvX*1&obdjCXC9>osP2$~a#>4<(gOV>H_W0L`Z)D4)AtTO6qWuJWbPv2_)AX6xr~}JN;qekWd^}Ids+H<2a$)f}?b&m4Mys%_r4KUBPGX4bySuwlmsT9M`0-*z_#{7fktU%et<UPct?9$h-~MTGX>){Kg0?|@X7zeo<w&rf_51xG=*K@av74&~9nJ(>qx6FwD5)P#0xvaAbSC414}S=jUc3x%f^qH#E|h?YlQyVt2TCvX<i=U4WFfRZ2YXw^Iod~ZHW{rYw>k#)DFbsB)^%2;tSF$h(2?n_S{TquZf0kjzVhwz&7WU-v77H?7w7)zeDdj+z0vg6XWMr^zR@2EXx1OGr$@fn7)^h>`rZ2v-Z?$OSv=YVm-`Bw{wSy3CgJ%DF*AKO*35z^K^s(*pvPf3nnnqFf{T*sPA?J{ZlmRS*|*DhlV%daBy(k=rk;+Y)s#J>Xp0R}Dqpt*-2GxRCim2L{M;0}YS*qf2Sgf514UUa)TiH9?exUvYI-!e0RcSpLA>~{YNE4bnxXJWQ^>Ea^!ySjlsj1~SG*vN6BtHbqnWs7B7+Z)+Fp$TvBTJwp|x{%xHC3F^X!Gq&^-Ox4x45)168OEfjCt&j3XeX6IgQft|7?0T)8Mvz1R`v4MTKqHRm-257tOl`Y_#*kg#By3JXtO9(7AiM-di#DQ4#Odf<yXct{_^isEBU;g#mB5q~odgX!Jv<s;FDFON9TC3BfF6%CV=DQgbPzC2)eNPb$am#()k4UGz`28`My5E!SYJxhf4$rrA?6^6~rCoT?7op|!8;U(r#)v6#0Sth5f(?_#=rF*fqL1!990d@3w{G*$g%o(AD+(pw1Y`Xx%+$hNG26cG&O}sb!1KbDBHN4K@k1AaQ<0TkIwgs`BL*Lf5Uw*jnydt#aVA;)_E(aUMI9WR`^V@<rDjon4!PKPXt(bo`Et5!Jwh(b8-j`^oG#0lYna0N45`f4_e&UMAxoSyp1P5SB0&fEjG#7-mel&?{E0csg&Sph!=NG%(s;2Mhh7Z=QtEpQ)ki-hB2(+lIZ861VVW~w@yFdcAcKJAKUrvgbypWNP3d#z6Wv?sJ@jMMko%<V&)}ke)AZ`)}g5FV{%8B5?KWt5u%rk`u!qsS#@LuU&i7m|qA+OAKOPPmtXg4dD^1RfR{78TB_x=yQztuR_9lZDJe_x+D=8OjEByG^Tv2@_kcTRN&zhAxm(c!ztyR_ss<H9rC6fP`IN_Kj#fLPS&Vc$GRTY%9#G_?yrlqNOx!1lx%zw+bLkNtJ<xo+6#UwrfJXI>AeIDeLAl6KzUg?Z;4HewN>>jqboHQ^57B@6Rzu3(BdYqTj;Taos1q#gu*<f!~e<U)S=?uvzSzCd;<%qow98M;F?6?nk^1t2p?P>=wN2gT@(Q~*hp%I4zQQjk-S70uwy2f@-JPN~LHH#DNo2K|{CQLnS{<?{>mNJl-}qX5|=v4C?D-c_Q3veOA`X2v|rj94TG%4Si+e?iY1+<PU5MIyi`ni%0dYPMGdfm?!T5kX)*9Gt3y*E>I+{vQ?|wCw')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_Occurrence(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
