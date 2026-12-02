
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_Diff as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|G!OG{fp6rOk$!ByzWR}pJ`*7`s<rP_@)iy~+xx+oM1cHuy_;>t+({s%!QbZd8lHMOl#qczd0XkAorVa7ze7KQZQ0dvo}XU;5=aOTW+9^ZLP&Sr%W?ao=q{gKamgos8Tq-^4mh?S((a-fS>xL*fVFDLt2KE169oL?nIUSITgOiTb<!*|7^FKuRk6n9lcldVc^YoX~Pygc`}CM+L2zV23I67?(2VqJW`@!eDa$LTyAXVb%V&3v3XZ_7_7%a&?88nCXJ(RnsGoTp=Ovicr!q8#C~t=tdbK3Rk}uN+tjkG=g8dnHWFzrO|1x<aZ{p%}`rg^BbVvf$+uVQy~0%F1<w^E~9u+(-RfYwm;5<_-O{i5OXPCEvm}lytPeE#1IGq@!hU@+<Ow3MDltM4%Uy*@N891lh?kH`B;pim+O+<j~4==AGt+Or88rYTa$IkY#p&!LmL-q~|I`7`s9F#E^vo?FJns)4N*NWY(!S#PhX<$##o}9?Ra?x9q7lW{x&c#ea~RJYjG{aL=muFh7}df*U+%;IcwTO!kTPddSSf9}*wa$y#@0nMSUYy{L{1-FgXgl0V60{9`8S1o69rCinwnO^qWCQ*dV07}D(`n_mbgOdrT}2J9;}fNZXkjF`=<J@i_1S;l)FGN`&y?xRS0L8hgXnX3rGH51%Zg!6MR6TuEWX7<Rn;Z4{;Z_g|AkK;3XAqr#?ZVdK*p?cP$*Lsgs_gR38|0JIGH~')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_Diff(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
