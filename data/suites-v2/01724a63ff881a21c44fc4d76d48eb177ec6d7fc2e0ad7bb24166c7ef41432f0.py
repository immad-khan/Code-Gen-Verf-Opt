
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_Primes_nums as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UE*Ge2=9K}~xCH7tsywYf_2$tA2X6+h{U9lT7K@jG~H?rUO0=|eBiQS1k)>yzf!piYGH)ok2=ik5G`swj_a=cps?vE1;33SEhCt;8vCNq#!BG!@DCCf}4m)PM<{t7u3a%hrX$3tH}JC@xCrrW89#4%}b#ZF@K#U$1~x?f^XBP5<lokX2T_ovd&G@?S;vj<N)duk=~uIaJPq}I8R3#ncsnRldmKO~twmy)Lsd5W1-L--cXfOx7v%9-RrqPW&SY<`8w6{^>BR6g?5GO2{bF!=`IN$n5j=AEw~8BBaanuJVAo=HdwlP*XiPjPKdVS6F(Uhj=e+ABN6`s^kq0cM`pk9WlB25Du|2{Oba7ZS<++~O9i>}iH1u;&gv&#`A1nfsZ10{O)x2NJ=gKyErHv%hX^imTsC_0Q&h>=6I5-#l3$3!G<L{$KwkbBAnf)_e)pgG7Co&G!gtm&_G%<ra{6CLhfyoL0#*Bs<KOs5UdodXy<9<feskuQBnA3n`PiiXhQ^uRyt1sTpNG;bpF|=LaN>NeQCXnT(kISbya1&mbF2exueR=Lz>et2Z(#lV*Z!g1i9QkyA1')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_Primes_nums(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
