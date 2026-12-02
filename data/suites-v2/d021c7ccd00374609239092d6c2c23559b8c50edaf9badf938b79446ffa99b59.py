
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_dirty_chars as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?QOH<o05QaPm5K22R6#7=D({?)Tp)K@z?1AaA)5)br`H@7B#9%uR^i%0S;nbC6%i7p-?9iDcj--|J?d#k1-_w<ql{d}54S4XavoLUI6uHyz!sjg*MSRVn?)1Vx)-oO&u$Ye6#AB4N!9RZz^NyHh9@Ao7e-^~d9kY=i@pc@{n9JM#7)Dy;ZExt4^C@#ri4z8w6VeZ6<YYQNi%4+cha`sO5#?9J3kJLii~Oaz12!bmSa_f>*zXNlMBqb7M8{_%pG0xUCU6)dlyCQjQ51=3n4M(1Ha~nkJo@zc%hzx3dHcN>@U|Rki4E$w9`XBwA#YQMxE^nbfnGnr_p*u?8^_vDXn{;W-EzH36Nq6Kh6@#!QhYC6C6TeFH+KLAbpS+zI=tx`dP($FXxG{OP2n-S4h=8RqN#<I7I#f8QXmR-+i@KO%e#``iHoD>RdMvhmhia&n06(?JrnA>f|_Do6Iczf)<A5D1-?ySLCvFpXs{A<V_ON)Cze~(0L!Ce%`o84i%-dt0^fYoj6eh7@bIyDff3BWAO%U1&L&R`FI_BG36cRWsgQP6jR+2hFP>Zg;el8lE<9Vsg+VPiVP(QdBci)^#o@-~QkfkLD6d8>UbP!-=X~m(I>9CEKA8p={L0AM4SBF|G4C)c@8TUf=UDuKV(e*YjLoTI5mpYMeyy;#d#kD=QF$=^nfG=}a2odWLp#=5dMpUajqKE|-jEO?B;cFNua4stWZ!pudg)zD=7Xvw;%6=eDU}w(9An!27U068oR4JAb#uT3ovso+m-QWss|?Aque`nhdx7z5WoxY<NPT=?h%w!82!XK~3-&ZEq@U)<kM-WydBY5lW#Ys%RRytzW$9wX_=b-0CEJ6_YBZh8iGeQ8b7#GZQx9e*If}mkg#|mKO=5@GK$LV9&Z~%05?Nu3wgYpBx^*j;_(#lTsYM~)p{vAaKnpFDlij9?`;HmSiWPXbD1fox{5~s@{Lsp49;r<zKbLoAs~^<wNsCjma`>)h!MpDj``)^cbDH3mc2V!90Hja6c(0GV0~U~^iG7y!mH<DEyI-as)4GK!@b4PrSf|*wq+K$;!K+3ql>Nmb&yvehdc9p9s<r}!^|~-e&K`fzUQtYzq~Ro^;bQn*{g`Dxt{iz)%xW_CZkIZ+xC0UO7rt|WC1Yn+u^QvOU8=KOQV?*d8fhE0WoGHu5hou3ntmH`xS&MU?o3tFlk0qR5#NO;%8{JOHfa`!75kMIR5K@ghZUZ1MN6`vJqJ)82xdDULCf@idi|1GWz_r4-f+I)8!4djV}#07{*|d7t^*6TFWWlUd#)NWgQ}UJ(eT_{RRyLbKEtSpq)bT3)e6}nfqBk2{E%`6MxC(ONFcZ@W-&oH;KM7#voy7`Y!hzQlkx2MA2%ywK>')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_dirty_chars(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
