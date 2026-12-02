
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import extract_values as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZTW=dh6!vv}ZAltvN|U1Pv}pwa3*L|rf~uk|s6u&g)dxRq;+4I~vD5XMH2YJXKf_$lTz2;A5Jho3=ghgEZ_do^Wvy2Gws~8}AMqhNyNTwjCHme)XYbC)$6wyR9-1@>)nUZAiAiyb5Z;K5PtX<Lh_1rbEc7n%e+zFp+juiyY-cQShjYYT!Jvo<{VCpgzS#KqV;1^85qaY;7OQJCX%U_#W{F#bBW_cM*kN>#^3`}AtX=%;xskt)++caNiAEDlssYb0RFlgzxm=SgG`X47NjKAud<(ZV-I(8zv>08iF0U5;XT;2QuY+jrF0mW_)J2~*E9?;=t%IqLxz|w`EN48xeJLeAuxyX_%#C0{AHmP0jTgdB${*PAOtqOQK*DAwe1s+q!z^8dLyU_eJr)ng^HFa04jEIF&D8_DCQKju3iRJ9)&Nmhtq%HfH&`*$M6zsH*dA&{y|jD$$QGAzf^Cl`n$?0W=dr_Rmb5p5wOPC6gXrIV6pNVQ|NqH63e3<#4X!6nPLLA?`UOHX*CkuChxBslm{vYc304NiHgA;u2Z-ZNqH-MrR{)Axt6Pg!O&xQ$Iv)2xNNG?O(KlN~nnjz7`6=}P=Qnmt;tiPWKrORHQ~T5m1Q(x?z@f^d=kW=x)?j^C_4=+r6UuK{n9wWGjN(gfQ{n@NswS0J7lMJ>;TA9w6C+XAEig;;UTt3cAO2aM|E;e-8*5G}<)M^CD&W5_53FWUac+bIdcP#PrIzBh?r!VS%I66mOF8*<vT4S)6YJgr=Azdh|KPC3R}{FU8n7@GlJ04Xz<iQ#ILfm8&^o8MhTYH6jYW@UC599_CN(i<yq};ekU>Q$+v;K)@cfuvGf5Kd@$|X~Pf6NORgX?m<~~;reo^k^cVDCvDfx8R5-|Og9y_fXl!!DTkOPG|?n^FNQ5g-rPa6rT@C;ZOH<nQrL~rY!fetb#+WG*yrXQX?SWqrRTGDAS7VLk$a0UtqcDJwR_}JCezAX+bT7(i1-6@PH4Ob@hSXXaUqj`3zl0n3)inpcG*QNc$PO#yk!0l&eE8Dgn+R5y$(8fECeFO3f6w(<YZ^UTRIuGMUks;$4AvGe#*dzO@2h^N<=O@CrNxSJt@1Eu|Dh;nxB`fcSUW&l#Cgt(+C1PR3FlzQAM=XSkpy-g4J0%h1>{De_HVf9N<&RF#`teO3$Xe&0osjoXh|IjocA3j!E_2woypzsyF%fvxw&E4<Da!%xjHx5KRlg?Gs<oYF0$`?j+V-UYmKuJ4N?zHHvRrFG6WJU&&NL}|?;~rj63O~mXo!T2B4Z)6nef_X!E|?|y%VVY(k3wrYpXnr@R*%fe32L^+vN~I!()!61@e`jn+pZi6!@(MaDEEH4J5+FeW@icFdeRevp7t?)r~*%rsmX3O386Lew;2zpRymY$kO>uyYvjzW%-~pE_ja`2D1H(n(!*01Q}JJ9}<rBkl5B2c#`<cTh4M|4Anl@jqcM%B<sez&3C#lQ4)a&Dd&#&0AK6@DftcG{-XB2^c$8s#_aZ<C69O6^K^?IkrV4vhVf)DD)<hymuS<}ARbs;rQEv2ml?AsGKbIbEuCYa&ANh955o_ZlP_g}A(ESL6dqXk;}+op*)2lQBYegVm^(uge#dH4sm4r)hq$TzdUWK?>0AO6iF(atrW3Lps2L<=JY0_|JzeX`W11mP@+E*d%kWFE4b?SZ9qRzK>+#C+e%k{~s(jM^2Ws<+!T')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_extract_values(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
