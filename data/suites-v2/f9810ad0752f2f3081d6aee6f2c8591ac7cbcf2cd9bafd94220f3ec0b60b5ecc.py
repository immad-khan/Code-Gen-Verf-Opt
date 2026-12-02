
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import ascii_value as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${U?NiRcD7{>9^5Vi0PB&}!@A3$u4H4jCNiNsJGQ@K@RLL<VOg~V1^G!Z)sE5Zk`6*eLw`LAs3>D|bA?%lj6zmw-Z=e+m6B?Ey#P4KO#u)G#E&`?<8|L&(>Jivgso_fna#f9>C!;NGjM8sjjma}fp%dM#`wKFkd(o;^k-4iU7kArJ-9kxRgOn4vjbjhdpvge$62-<yn?8#*zLcXE$<h>7gzdJFB3cInIYB{KmI&qY!c${(ZF1x+~@*tUjOUsp1`o7Hhl}W`so8R~M=J(g`+-Ki6W{#Ziw8INi74d9-ogJIwls9>FYEG@BQ{t9V>p;i7#0km(apK}N*2FEeh|{FS!wid)B*ne-iaY5PZ?GXAV@%vbkGPLM@f1_yZMMZrEQyC05;xN<&XN^p$cWo%7tb><Zlg`yNTYa>MeztD;x4-EKUU_JkR(=F6^}A1o@QFyL5FydLGdJ$;uI;dgClOGRlLB0c$sDK4m;u%R>X76iPu>d8;p2{8F4q=;w`qsv&@Q{Xc8w#h&S1E{RjQ8Od$')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_ascii_value(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
