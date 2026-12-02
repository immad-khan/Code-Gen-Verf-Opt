
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import dif_Square as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`&}$4<jg5Jin`41^MD=txM}BoH8#UKU^=v=ndngs1HMr}Sc4=nwb^EF@sg#?jHt+<WJ}m!M`CM#2gj!XMojemwV=BH_pVqo}N@drQ)+Dd*auGJv@`*{L3&GLPDwCEQiP6y*JP-AV;L2<Hx&U*(apUv~NqGTuP54VtZ>PEZ$A>ewxZ-Ll9MlR14GsUPJj=oa|(!S4xv&)A_CbKP)wL1!~G1JqKeW#o;h1xb1c4r%QEij8`ZY!B1~+J*ZJG_RpKjJZk7E#l-y(76Me!t37$6|vtHPH7Z=OUQYN&TVvFpmu=TGEz??X9ii$@vk|Pn!bs-O;8$C0%eiq4LQefE@jL)NcN8Rc?!~?58P%2DxYxAA=wJvU>>zE%(>89#p!NfZVmT$0+lMZ-2$zHCP0UvB(faAVH}+{D2|-RI5X>~_6<}n9Y+')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_dif_Square(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
