
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import number_ctr as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$^%Wm5+5On;K{B~j&4jQ0P3-nMF0U|PeqD4>bvH#G(f^$%;f;kBFrzT&(zbGG)!dX&*eF?B6cV}m3M|r&KbUN>Pk0<KSVg6SXJMrg^-DKNhpGh73RUgK@EcV+>+>5Ro?xl>&o*S8%i<hao%EZ7qdFaRvT)fTlyhzGI<XbUvPsS?g^@oq2K7YBAWA|W?CM@BQ^)O7#4>Jr?rf<r=8$7iI?U60JbkC=GE279eQl;U+&_1B06UOMxE@KjSo0v|j_t4MML0RM)2^_D?o9bna)lL0y!f`~g1*8xR-SCCVKua~vL&-s)%T<avbOniX;Xby*NY}DpA~)V=>W7q#D%dF#Z`-D*L3?O}g3`HColM5aO+DB*Zg}l>msIWHm7eMW3%`Db&=Am>(QSPV0rwOxBJ(N*T<fY^8))7thG;i2ibr~*B(yi(!c#Nzb$?p3#u&F#mhfm<i`$%e3XiIuNy{pVkr&>ijY`65$iwTRvJyHr&XzY>3r4-bRRD6_FTI>GV--)YusEf2tx0)yeGi+|Ybjw|rG~!84k2VV6>y_=gB~8POx#^wH3&dGw~J?HsJCwl0ud#4RGDT-Ci4V-_-<0<EgeL*KH0av(j1i`uWL77iwR)mDNb(fnHHlXi|ZvOYjE@X=fB+^gG->Xpnb&Q#@EEaGhYHzBY8_H7w?gVg!<0x>9$%&@fCf9k<Vo_l#rh+0h?w4-Mb>kTU}ij*N#z?mo>`J1|TK6X%O8RFI`3qVbJEcG_M`$=n{>uOS1Ud)>ugUQ?N8(<~+aM9^oo#9E6td?Z}USE_UD?ys-{+OyElW59LXyuTfxV;(oVa+AkeAPpenxN^(I~+(OvW)fjN&p+MolcqlIYxitw8xM@kw06zD;A=1~qkM@s-?W~3F#(Tq3IdijJv=c!lvrttVpJdd_7w*)&FW9hj{-OB~FRi22')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_number_ctr(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
