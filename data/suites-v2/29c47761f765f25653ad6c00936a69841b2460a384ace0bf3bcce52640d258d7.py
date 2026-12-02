
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import fibfib as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~ZK#=yX!$$Xm;NWEkN5g?WuRHTR*B*K6s@{$!qupo<YfCvd>5iSrBh%CYbBr=5<kwo}FBJ-J%L_|O$Mm<Qjv%(0t8h((Pm25~N;vkXG3}%FgC`jZEBO^jY5+owh&W-9X6qAdDFx<ln68VAbW?_(sr4N#bC6LGgg@%eIqug~3HiV2ANUi%Vge!`;K_V3{NNOx#x_?A&W;kSy<Oi^83N;ZnxuLi=1T|EwVCEcT5eVJjkK|7QjBp3J;^kCipEJP%1g=I3r0b!vC_=;rX2T)VYiSoX)DgNlU`D{zTEo=dWj|W%X@F!3*fkD3NNS})BDw$75F#=lk)&Pj2oYus_X&d3bci8|*uv~ga9XW@M#BT)K2R(c@geKBgQ@*r@5c3lu@xaB3o>`Z+h&A_97v>o`6q;kJV<1s|2{^zhyqCDz!MW@xQGGB29S#zIE9>}5#stV@ttKF8kZ3!=)uJ2yC-x0L)c{wbLmpXXfyGAq!euk({aOnUWpDHT-*pIF6ePHKAIaYZVVI8l<X3JA_5mTfr$rcGUeo`!NpBs;%B(hlGnJw#m!(YYWMw=_7^#iDS`~YaQi7MT*MQk7L-nXOx6o(L>H?grEevWYDIyYTyPP4n8}J2CluO(zaZ4=!rY?a-746H5chzYFOmINPocyz4aqf0AUR+$!H_7QRLQKlm!DH^AtJm}V6u-qwy{3<>ShbJZ$`K~5hh#Ua+z~yu7!?U&Lf1$?l5<*&3fhSP^4W8m(hl~vsGeVmIguxCy3BNPJzlG-*3F|Ss0#58(?}rCEN3QBUC2C+#;CTz@%j|)r;BmKNDOw4M@BJ$+}lx;8aupZ@7(ZxsV$Gux%|~')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_fibfib(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
