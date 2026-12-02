
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_woodall as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`&~eJs>*9LEnmuTobR(hec)is~c}Iix$nxwEc>tFh>JcPXi8R34-AI4!qU)DW>e)FtL2r;&#wt+_BX4|yzlT51SsYwmsje1H4A_WeA)zn{;qM?fNxOw@W*7C*ws#goVSZ;j6{9;_v+87(2@jn7JjwOPs9qGVMrEG#TpM9zcn>)R)pFBHW4awGLprmcbqHPD~8R1d+jB$8{Vtid;?T8-(gbx=WAiYS^&RcN6_1b2s!Rr??(p*ug9)*6R|+N0_+AwK{ly1HPFYXjMcgoc%Jvw(d-od3`q+l*X+NXswYKR1JsAIF3XMa~{T2GrF!7F;BvBT*ECA_k~ZrKF>eZeSTX!VWwxSjTFw^4$-lex!!BzaRCQ9X>7cphF&Eg;G>Ti-9iB7V9|U`=MIy;Rxg%Gk;B{AF6OAchB*4<=CM#zg1dnh@|3ZYo^mI3yA9^D|x#i2gvg#{f@3AFCb<PrYYiIm@6=<Jt4dh6*o+Cx60+Pfe7Z4LVp!F193O{@$8Vu92M{VG!>JGor?2H-|f>o1ccvEPo2JrcZ7^uX=Whym28sjCAYu|v(=j>-m0Tlb>pn$l{b<xe&fC6M|T1-IM6;N<D(iQ#oX+Xel8G6w_TXSH{6{H{qzr%IPA-<j5btCGX=t0!M>hTk8vi-*7n7x(}7g_x3Wub;VX{|{EdBv958#+GAqw8cOWIlYC=12!;BJ^j2lD=8+V55)bxhlh>FPtzAhx~WA=&}+^V#jMZY5h9?5XBYkEhss9TlxMUtY@5$OhmAP4DIGCUPg38`NL-TxG3uG5rs4s65f>Vh;?Jl^B%=nQO0kP7gQWYpl&H62t!`^q$>uL|G%0{bW5jfoYuZ*)y{IE`JDhb89OQEX7HlRMN@srEpo_v&+QdhZ5eTp?@w!ocifPgct^RCz#F_oeAEX3c<H&wUxvBf$zaeP|qWu`!U7cVy(tkvL7?#s0&z!|3&vV?U8gN1~yx!IWlTr!(^>Qb|>)SjR^5Sl7W_*r`#DX<Qusi3)3DH#9GI0m7rE1dAoOe-H2S0}{@nV)26|Q|cmo<>I#2sbjBjD)Xa1XEl>i)u%R;!hulyXMF9Vw_N>*JF&?+qVD{{zp4BSCN4>#')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_woodall(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
