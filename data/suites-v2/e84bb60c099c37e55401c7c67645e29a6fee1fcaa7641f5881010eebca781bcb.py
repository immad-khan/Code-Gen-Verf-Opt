
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_solution as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|e+J8u&~5I#E&;o*yQ))@;LWF#c$3@IX|B2CH@g?~ZBL#DirhxjQ3m;9#uf~^hI+{|WXcXnsi&3Lu<?d&(-Jl40LtEzf+bbB=XxG@-9oxtw6$Bofot_U(23~u+Z>S(_|hL1Iv#veVQT|W9A%$vb%f6V~mD%f}zL!N+n2#`M`^l}Pb>Ij0@x<_EX;YAK_z8^z?LB9xITnihgF=R?K?zs4iV!GjL8G`HtWTtYFdLgp|M{9u_AjfGK?jD%0c{V2ER_$m|0KIF(;uOr)u!&fvOuqv2oQw(y92XX(*2VLVCz1C&yZ~v%(FG?Z=01+Y+Z_xqO8nnZO3ZyAc{^DJb24hI43RE<K2}6sNiiY<9!_hTVQ+rV_ouAZ)Y1~Xxu--@x;!8hYI%_z-R=*Tf28p~4$yr9^AX^emX;hol~x`TI=+dzdzL~%C!qYDAcmaiXzqOt<}C>@K$bxIS(<Nuh0H6~!9|wua3QX=TfJg!RU*cfZ|d$|vv?CrU;b)xv_>XM8I;w=PG0`*j8<ycAh9>1P@?^vHNcs0l44}D$x`o!CVUjbF&_=6&3Tqr@3%2((jV=rOdDj$RFnQIPtcX<q@?S)K$9u)rMepl$y8ZV+LNgErKrN#Gv9PyGP|g5bZvaUiX{6^TW5hp%`4wsaG{OIhRs~;x2$n%1;`YVV&OKky8+X%3GL`!s`B}0=0yVKHx2VwZt6hyMwCP#Ag6ywy&M8~RhP?gDU3?tnyYmqT>dM(Y1^N(>=|yz85;Asbq`?m!+-?M@cyJEno>#lDqE9q^3irYMCe_3QKhq$|GlW*_w<**d<p_Rd)lBEel0pB3D;J^)tpM}pQ#UHNzL<n+&?BpSN{ROR^(j')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_solution(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
