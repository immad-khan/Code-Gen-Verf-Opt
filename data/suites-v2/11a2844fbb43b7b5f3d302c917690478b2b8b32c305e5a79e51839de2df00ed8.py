
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import decimal_to_binary as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02xNp93Y6m<_tM`09-!W`BtjH)&eU>~F~Ll`7ZV8Mp1H(Vgx01}1`Z~(^KAqQy24bU6_DP!ZZtNwf6@*;{9R8Hh}UjM54!~3tw>EBP1<YcGcDn15d#VzkzW6Vr|4mfC}fGn_{!#dVlK@x|wV6iqF4)bnmjhH+bFK)v}#m~Owso973cI}>+woCbBlFt`b?$_One=w%Hxli|C%CD*i`P&*9X@f;&R!wFNCfn*I?*1(za8V`uYwkWycidk;aw}KxH~Z!?-b>4&62%PHWauo~sSdFfeTbSto3S&<sPr}x{y(I58;qaJTk@Q(`u;^Y*^-0CQtza|U%|Ut?Csd8MgEQ_{;K=C^VHf#vkzQq^EN5+kxHd4t8}Z>WYqK%7ZB2Y&6)Ll1Y-O;7?&Z4@uq`2DXp^M5!hVy6B=e$wh|bn^`{d(NwmL>`V&<{qcok0B|3nO*aI-y-}UJIMZ&w)xyWc;Y20FC(iOeKHp+HH?h?Td2h~Fe*`gONt0K$3&^86BIx4cMbI{l%5uGwfzK{73n1|O%(vgCXr2n+9f2V^Zra0rK7`0mcuaL6C^fJ&|@2*7NyPTchE)Am<Zv=eCWCHwwGl?nQ@SX|lfuC8~{=#y|?;+tcvU^<Wi^1<@ePw!E%FgAv0WuJJs;aN5WVS%z68uwqCGfcfYndWb!ChMGpnrvAyJ^oa4xntkM!k=z_4FZkEq01i&ey|BIZAU2lp%h77D-^+vnUznyhEG=dQMD<1~-X_S|_@Z9|G$;dSlV!;V9R9jtY!YoQApsoCs}7h9{(*b;VYrr#+PF9jhfs-Y1d+{R6Q^7E%#QV*Z|_{9hRleoHIS@QboRa%Jv@$|w!L5Ny?M@gpcOgHKtl0Y3rEm7Ek226l;dZlHU8U}Sh6{fvcPVF%y{W+_^&l_Sx&If8q^+Z(vF>`9|eR;4C1zR1ROY({J^T?6~riYWd899j+E')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_decimal_to_binary(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
