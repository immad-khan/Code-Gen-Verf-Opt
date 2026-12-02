
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import surface_Area as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${5Ue@vBS6#l+@L4h`|BG_Vfe;`{Uqqtl(S!uO7a842Cg^?M-D(!XE7KYHupvAK0AGIY~Zcd%LXl#kj6}8r&l594I<;=z(=?e5Sw=l5LEY@?r_kDNIcm8?r-F@D3&U2pg<Go|s9LFgOkA?8zh3UwmA3|P&zAwg6ZO}F!&DQ7&`u-3@J(rG<kG9RF>vK7pM@ONLs%czRPKcq;&{3(;crDP{<_xN?A+UEwqeGjE9HmagGOXs4ZBnC6>v4VfNyeE%wk_1?=ry2^u62X9{sFY29jJO;#{EvClWD~5`6MPhn~a7oxQ;sVkMwNNx^Lhtc1E%)&}hqbpf?#S?`g*B@OGekUvosh&uVmrI4|mAXv`i!$J&67zbfK--y2pJ!8!Lf;~e2?;8U%h&(ydYHj)5Md{*wL{k2J9YctBl&9`$|eT$eH@00-TEs>ndG`ed!(90WG+zA%9=Oe^TKg{A%NH3*r2kyqr>6qYbGxDkn9JT7}XvVgT<(q&bwW5HrDy5@XqZ>%8iQA&SJ~gU-W!O<)q{70p$!G~CM!lcy1UXx+))D9ZjI-aYR;!y0KzkY)TFh827zL{jrrlu2TCIjgpw;g!OsjI1uZw9@H7O@pL2EmD0N;N+Ak{FeuKbL+>;IFTQ?5}eygJUR-<Hoj_t13H5meHkbxWb-+GSx8w^V!H{tM!snstR%2Hn_5-QFmxZ)X43!Fi7QaF?jQtzi2xeD65MSS9QMbaw~PsczAeR>|}#^wp7*QPHu+^NoF|LhJp>V7_)jpL-cMKiw&2!6y!M>RzZZu_PRvUt9f(pP<Id88?`bXYy^JuKPS&su3|WcroIrP-j$l&e!PWeq3Ku<pyn)r&;~^6*Ah}kjW^W#>V%Z&=JhUs8CLs#Caygte*~_M<)N?a)TXX+1y93#cG#rlM$xE%nz`=H7QiEy?AFH+2%1;^{m^nj?Qt^p8h$aaz_2ZgUEB!vZUw<Q}y8;xcNx8m><hIPJTwhjPn8~qkb!1SamW>%z)h&oeu(iv0i#MwgY6F&+6)JA#}4wZ@fa&^(I3r*o3sCsfuagIZe5e#wB67XH2eT%b{^-huAYVX8bAi|MZ2Zur>Sb1$uMO*DzaZBU|~z7QCwShS{sS&>lb+FT(XrQO0TwL+hxvZ}Hlev$#c3LgR9x?IuABsn)X$ZDw<Ks0;ai+2smblW#*OZuY$)wQAOA{W#E<s@>omkj9aFfb3Z(>uMOyfT{{5oM0b&xf)GTKh5%f^52jqjZP9;CHu*{L!*5U0FB5O)v7o!fW0`|k*S_{njExi^y~<f=)EqhXVCsyRBzj0Ok`yG_!4z$Wwv++ESiH~RAET$CtHDy$1!^cYm!1^yUQnVGhQS6(Ri+#z;64CZ+fEZeXG&OP9vkG9<v<}vrWGey}a)zvu(0hfNt%je~7)ZA5G;;sUM$U{it7KlhGt?&8v^Ij0){KqK=~tc<FEXlADeD-Z|J_*_sqpFr5FO`OEoD<ZJtCiuU7Od_VgC0dq7u)JOlstArXh-`(AaTUI1F@6@*4=ioUqEqcSx_v4Uy7o5G+^RWFNBx+~2')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_surface_Area(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert out in expected
