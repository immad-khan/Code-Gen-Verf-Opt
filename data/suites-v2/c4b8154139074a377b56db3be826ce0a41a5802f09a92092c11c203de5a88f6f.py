
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import replace_spaces as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}>m*-jKe5D#z#HJ*53>@`3%AsQ5nk2*%Ou0D96Mqef?GcJ1w3AkeRQ}s`Lvd^lT?wa12jU?=J*VWZs)phir?=v$q_fGsdCO_kg?a}wnUcV={cXQDm?RAGaz)}fI4Q$KNpHZ-9Kl8nAesHK~!p(r@{8s1ihv@8OVrz8J+aDboNGc(zg*e*ZGY7Ns1FWYyUw5+nTNeg^Srj5vRfzFonuhA8DeyIf{Tnw@`v<tQt$aA#UlT|B2g9uCrm2|%)$IDiM;n{=1JF6kH0M!Y&_bjtO6*XRASksUpgx`CpI-F(+2AD^qV5``kT3$=Qg|L_@A_1h!c%crvj2Ir<Up-J#<;#V!j3cti~x7eL9EkwbD+D$=-EX@Z!wB?LrpKBcCB0=B?AKLi)e#2X9R?$YrYjOwT2-B0fro8g%-0y%cr0F`tD2TS?0b7H!kPC=yMy&+w2FRmy=wI_YZ=FqK_Aj)SCj;f;&tlkWO%I!)Q0=#IaD|IWcJU^bbI;Bm-^>JQ%ocgF@U^CI2J>+-GaJ?W|Oo0L60Rj7`J^3s$1SpxLL#TbKdOX5w9q$gLs5Jhtd<Vpd&_uH%C7a#XAzsb^J0Y}yY%S2+_|R(i4(>F{h#{I&P1Fe6?UdWH5n4h&rDNi|i7HR`j#YFB}Q=%VgV83H(0vPwo=$!b|~T?wtW8x<#2EMHd()L<d;{f=VeGkmXa4_DLh+1}A$<mt#As~>>e^`+CCSje4s{WW+>nn#HX%rmxKJPLA^z9J=Xlq(@17sr6VXKcs@PcKkcC&h?Fw6nu7uNsZ%rebVqDI2W%gs*F2)sD5>6Taq&RYJZUG3C=S;9td}e&qwUf$o0_!~BNlB*qK4^_0fKgw4Pl7`Ox*4eZ^{MJ~pIz5I?M%~6A!5xOXn<jNq(@Uf$qv>7%&obXxvG`KMt;t6TtyOAPgA_eAxHk4IXJ$sAG5Wx9B;U~vZtOtQ19$3SQaX!P=g^aOxfVkZVqH{x)wK6zw;0XQGRKl*CaJ`ua_ItFZiqbME+RJT-3*ou~2}pZ<)SN2xMfobkzU%g++Hl@3Tt!f%iy<mv7em(fyOJBmn+jd9JFWsQE#QFv<UkcD`WLlu7NsRG2SjgxO*Vo(EtMn_a}A?dka4XngO_7ytkM)x_mDk?#LC75G+P4kL9YT0-j6{m>^*x0Ftnd&l?5$Nm5!#rg9)uACh3s;djH||w~sYQy$W0}Nfa#s<J&=K--MVyjz%v{l(F<Lz}~b+)7BX!z9c11TYpUO!IjcNVU4DjYGma7O5SPpB4NH5*GHenuSRd>LFROfxd~#NzHR%;W_@LiG6ZlwoYWf7-py`m3LeY}v9`$cM9o-BRP2W~InS6}lx}k7uU?U^CTywTpGj3Z?3#zVytTz&VFon!nZ^^8E&8f%RBO@~s<~as)vIph%vN*t*+^_TDru~H>RQCnAm#XAp#IV4Ac&PFoyjC1?YSYHYNPOu`9Fk!Mo+_AK;L~UbZJk+3qd8+=+>5?Rp>K0HH!6Kz-<+a<LE0p#1QtC9l{6J<n>-s#P~tIcNFr95^*h6q{-pm3N%~)0OT^dQ~')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_replace_spaces(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
