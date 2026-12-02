
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_nested as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q*OK%)S5Z-z9%<PgZkH|uVgq3(mD-j-!5sJAGTlk@b#A~l5i<_~*@nREuY!fFZBoJr*0v9A-;lc^|7w`id3AkBv<b*UF%vASIPrqhncOJV+BDH&ax~r?JzN)UOnWuZTTCHuIXl={a!me*YW5b~Co6twl)M3E%^ze^oKm(6Fm^Rm6j342-4qhBj^BZKb8_n>5n%7_!$8%k>m`?MbBa1K5O)o>!q>GX8h+Q0U(TtijLbkvldj!mETMvg^aUV<%gx0oHC&Z7)27U3l{3_)rUT{+Lt}w^sWsjM$=zf<7M|MOCKPIQ}FGs2(A}|C>gua3I!cDl6_8AWJXeFgj*~P^01Vklvg^GbWM7W3{!APMmYlImLf0>LHDF0!<L64!se;-qr0Gz;}|2$srzX1Ig$?0E$zHk(a9wySLbQC?(FXe=2-H4>jaN@l}{s14|RnmVI`qzkpuTy!v22G1+#tfX9nJ<odtE($#wE%4_Ebgu?2X=obT>d)De*>B~p?Qn0bOy&n3O)$i6dyz^lBw%44$?qks$rBcTg!kHGt~&}?e)(NAMStZ|8sG1;eSY={5H(G0nIy%Sg0MgHO@>cF>ALvEwIZ{G*ZuTU_{TSvwWtDf+L<O7%K)ghOdNeJQ|X@NdZ0u%?Hs>*)O+>DzK&C(<!<EGe2`Plj0a77K0i0LIvN7aO_R<h$dFW`se{nOFixsyyXbWP@?Mb7^k?_fUxA0)k*?YpMSGVWl>`Cjh!rJPNox7GNm{iN=|K8gdtOjhC0PppzrO*KhUH5U(Iga3(SX|-u>7xgZe`6?wu!xJ5QFr<n59)DF{>gy{nXS>Q4p=QUv#huUYX)h<|BFTBz7j9q_niTK!NSAmNJCL;+iE=f5-UR`*PMzZ>Y2(A=DyJJTk+fpKGMs{3B7#`B;4So^l~^XzH2t@)jhLf}5=ZZF+FUcB2o|MB)&^ZLZ>>G|pO)5bb__u~XdQV*OvkH6_WUf!7v+^wyHh4}|ND?J_|hnu^H_d?%={khYd-+Z*)JJ=80<Ij8Ry&3QLpbs!~w0E%4S*Q3*3Kzm7dQ0KYuGhisGHzF3g4f0URcI5A>aFEGs+t?bAOIDEuRuu+IUFPw!W~jk6alAmIffo>F?95<^H*0$0&+(-@Cr%TR1hv_bOi;fG;5WNt;7_=h*JzU$cNZHj@*e#3>>-RxILVq3fk?mPDWOn0y*YD=IFfr03kyw2V&)rp~az8wh)`Q5LVMg%!DT^n+cnYXaaTyOjAs?LmwyyHU)qZl$HuxQ}Tyx<WGiwd~m}4zYvV#M0yjN-@~8dxD|?C&CE(Mc@R*C$H=A)CQ6`wu$o+s=n<(ljK_xY-A01%796;pyM~lI%CZ!I^S*=r_Z;B7A4UT>JAL!0prb;i{VX0uVwsINm9bIe$H21qnoE?X;(FXK(EJJwTX@M`2_aC$__oAC2YnP(J1WjQq=oS%R()Ecw{0KSvmmtfArSU{gWk)L#ruB)veXc@(zGq*7xmKIESW9F2`XR9R{h&{C9!`(sAQ^*i-t_j*38=e`q9SMX&FKv;d&_ur&L6Q51WT*YE-JiV^si<;l$j*omdHXe{wCQnFFF+Ev3m}QjX(GNK;G|Idx)^>wQPgu&+T7Hp<vWv7s2-xQVJ}{N|AQMvT5=CetGQD5%QHev=bRR+mMzBspk9T{iEJdw)XnSB;HNlv`Ao5lbXkOHQZ;;JMe*0hqfQK#BJySfunZXjolWTh}N}2|bIkY4-cU>_pJu+<`%mSwYd3$s<EM9j@}h(pD8coVjjy4*tcx*n-Aj(J}jyWr-$Eh~k~fd+}jV8xxd(SmhO}x2c08o4cEb3xnC0R}J}5i4k`qh6k#!NhyNlIHYR`jr)BQS3Mi`3xjr}LPyC`8QV)35jQ-*(oNPBF~_{;8ojE<BE0b#M^Xxvbv-~qfjI4|O3u<wTxlugV-WJto7TeSBdx}M2jUF*Ie|%!jg;RM(C6G+_00E$X;m|nmqvOiE}0N_7iWFgVI-L{J3j139*t3bd!!2-ONn11v%`GpQzV|u{>~_Wc~mFt#JNG%H(@9)Xk~qd6(^R+`vh!mE;2lC9(oJVENX>{30l9PQAP4&D#D@+EQx`cqbeIzQ+%*WdH*7ojh%AqSn|RXb!qE=a=k5(')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_nested(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
