
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import solve as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${rk$x>566z$|a;01U<jB$t>HEN}-LQNEKET<}QL>GWSLYPFT-nwM(w6@BRka-?l`V*G?fW5+b;YKrc-{zjTc@($0?>+aNdrxQkvk>C6vmGk_kzXAlzJ#)!)&JG|;%CaqW-})8t`u>L5fhSKp>imbG56%BVxFm*QiyJrJ}<(>kBQVn<asH3m@dgaw+z6l_9j+|P_gE8F;ZJDM#nA$AZUhe9%46bPNf?Q#Ce^IimH}sE`rhTGGHnys>D#LCXF>?-SjC)C)+g+$`|JBJax+f$~55e4j%|e)4<ZGCc!CfNpoe!L96?M6QvFbJ_+gsa*#E2QY`0kIvWis7OuR@v#Cb0n*+56K*&smODnzd1sg1N62Tva7G<vse2xgnJ}R)qw=u5GBRzeDbkGG55$xxj?uW8>IDC>-0;xai@QUglrhgqPqu<rhu;3+?2l>?m7vmsb6XmcYvVnvqpxwyBaoFA%PN2(Wl?4|L?d5wkgre5)olpm${t)P=_QSOlFwg~5%2rr*`O1hu1#1C94;t7@ebG|%3{J-pG=@poi7_+Bbm}pV`zaKn8`Bp6tBUhs=mE9lunX6Yg32TCPSmGyh<j16C%CDq4kSzRxxS0L6-lFD$6y@VAa@RZCy&0fkqX$7(WI8z>N`=1+2@wyl_u?TgHg1o8Xu-<&VxpOIBb1Jsxa*F-6XsebbT1}1_Rf!ejT%F%zK<Ax!}Rn?SsL1mIPI#;{&~8hDpl56xTl?C>BXnnY5qp1hzlx@%L;!1@kBuO$9=dkMi}B<4IkVI=zgGzhYFTt6l=HUV_z>t8q9c7c@94U9BDv3N<B=r9u?1PJ7^biyjA}u5pKx^9BaR)>0_ycl_Np<MCua9p*P-AC~VTF5d?a+MbJp3tj<tk-r>1k0Bo&^(sCH!)B!@)~vO((zPT|^JPT4stL2Ic5)|@I}SYP9biuKn**U0)OJaOpwM){eCDEXa}8GqJ?OW?j8)DAjPQhJ(dwuboqN(8qjbXPWO*=p&?b10j0UV+I~JWacq!W!F2o&pZDn16=0gE36tH_an8d1eK4_3f$B`>$hA8&O;Tz`pfHx9A<v<i>bUB4Kx)wmvzed=+Ti|HwHu$5ufwP=TB9-fLq-`U>ga!hhjLiVg+)AM|_2>d}$@EV(J_f}4@zGb;alW<!-j+p#qHdzy^%X1ptt#;!gW3Sv')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_solve(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
