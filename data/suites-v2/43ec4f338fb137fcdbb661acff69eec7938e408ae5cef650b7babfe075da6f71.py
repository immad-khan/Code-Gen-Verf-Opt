
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import separate_paren_groups as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#q&2AGh5DrNjg(xglRh6oZ%2FX1OQ@=<9spIG5C;yZCy=m&dO+MbaqEFc;03txSoCFxJ)ZH5?cL39NwnF&@%(->9y_<6dcB?*+}@j=ZjJy97*oUS>`vjzKeStpVu%#(>_~3<U~a~d=pAu-<i`qDcn)0Ls4b9uMnu3IDksVD4FgLLnRpj!C!;p_>n`jdlcY49y|Hw`4?U@km;7Rc5@%!j!3|_SlMKQ8Aj%B~6O6s?-c^x^94ZNSyfc8TB#pAiJYa$^jQ0&{IHE_1AyrU<+}bBaCh{?p@1s#b+zk5P4ih6i2m(oTx`<C;j1t@>x`5;E2eHyT@TnS@uwYihGOGgPf`~J~PnVR$!7mmWmbl{}B0+k6hKub2E_7%VQjQga6dxkG(>Ags+Bq8q>D`=w8B9wI5JD-NgC;WNr3`y9-fid$`N^y<S=2(2mhpbMEQ=)er({)wah;iV(mk}0fqN`eoHcU^xl&o$11f@98js_vhD4rb@&&VIJt|GA^f@h~wK2Cw9VlKP?*tT@WqYApQs_zd5GCf^k<}7-bsdMflbd9NC}e{IkNp^_r5fep6UAjyqZj1m*3<={*c#uMFwKVG?~*XGLC)t144=8X*csFu9cnd#+qQWM4!;!(K_HAHxpLVNAaj3^Fw`yhW)xHvS>m`6k$@NL8k!k)G}VTf^Cqag$7%(J?BwVXPL8ZhT?y7}Ioq+G88>#tCVXDE3BX_b@Q#d8<u>i&u0f~-1c^0X+mp27%R@Ha|M?la<h9EW(SZ9B!BZR+FvE!yzsBB|#_Bae$QmTXgcpfhX-2Hf2cY6LSEZS+#9aVT-s2%_kzzMb5lmFKrH5kGz;<9GBB~-2eV0aORs(*-qZ%~~pXGdV6@8+eLgM&HWG(EkOR@(RoedMGoeRZ^6JtJ}mG~iCjP?Dl9Q~0UO>#Hu?jeY_H}52esD<>aECwU;q1Crc@H=<pdi*Hv8J0Aa7<t>}@Smx}SMvA#YIOx>M7){{!E<uu#u}`NV$-MYzeM_tQ*DFOr3C8NyAY=;a{!1<9}v;so}K;nR8u(vKh;fcPFwMK$heCostYSqKn#RFxL%<V9<x)Woyjys`$_@Eaor;qROwovJ64WWwQ4`4#qLl=B8_<`DndA0644GDB&d%LWYRCt+JI2Ki(g$a;*<a_ka)`_Ds4zY&1qt9Or&fDPraU1)MF}_4aMBDK(Z#Qs<LkqpbkSPK$=Lge*~|z*v7z!bsY)sY#o;loT0fpm?n$(uQpYIvq~yjj{f|?kJ570MD((K^%_6OK5pEoP4?m{;SfkU)B;#sfK<++(qznPFjFMoyboz_<qf}#u}yof)i*V+1n)*MDH^)_zBA5+OcfQpZUtX0ut3xBS^xU%TEKjXGZ~w`<?lMT2`Vjg;mv}>7S9d}lSrf2DwIav*8f6r5SaV{5Xd~76m|Z`mbb&|TPAn{z^g8!V8iq0HftEk5_FX2)FYtu4vPU3KbGBx6d6I%k5aENke23i|K%JlN8`2Kzr&3gy`G9)M`>gJ0;sft?rfT@iR{i7AF4!m*1LN7vid$v9=;D)$aR&<0^c<y+nd#x$_AOxY10Sdzcna<>UN}-(XEj92W%5N2m')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_separate_paren_groups(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
