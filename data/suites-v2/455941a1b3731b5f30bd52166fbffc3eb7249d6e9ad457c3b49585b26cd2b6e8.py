
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_integer as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%01|O^+KjbY_yt?xvw^D<rlDwqJl~Pkh}FY6Mk4)v6yfMcwWx$+p=7MIvPjonDaoAAmEzgF}xTScxM_Z`_6h7p_Q4o*ny*J$@d0W|D3Wjz6B?v!CCmJ<s=pAh^(Y9?t%DnzJH>S{luYq%jzd#_zG;zn3PBSyxX$LSq6ztUG1RI1A7e01`n8UE_P~_exhq7YpbeiIbsYOL#I3-%p|SHXBV_P^^d<5=Q{tfxbv>r3@?YV;I^{9Fu(=z_AL&8Z?jVJL1ce*myG**mx6BMgrwzJ%=q)3Oh<4yp7uM?u1G)Igz6kD-;kpN7*)S*Y!LQ7<YO?^rZlo0$kcLvQ`r&+&!<Y$X&H_awMgO14OcheX$CnV&k=ADo97xBx?-}RfS?24yNI7UL8%t-R#iaX?Sm59Z$o(V&QsCHa8WnWCY{1Y@U$^Qc7r1a#RVUM70)~n7j(b1{9|h;PfRZfOPt@?1Q-}%uP>P7Ur-`O@|7VCX%a^cvY*4W0IVramGcVRNHmhb{@@Iu~oE>XuHv@#GW{$1UPH5o0@`eNLpWBzk2)fCrNzs)60);OwIw+`C#s{l6dQ*2VXo$qFWDHn`xhlr0s>IIT#8o=jnqhA+LcbD3m7Ml=7jgr5z4sTvJtQAn$H)4|q74S{0=wky=LykH~j}^4k!H`ed>uX!CG}t4>Eutl)+y;q{j9mLzC8PicSs_Jhh;?2|I1+7TLDl+|O!3hA2UI8X|epo~ka@lKnqva&Rd&<TC4Fb-W2-?G++A{n@eT3O5sTM*?0Nw=k8%Lkw>A7Lsdbd<>k(%f0hOYT{c)|FeI-?+A&#E&2D-`-|E#GkT3wH8XxKvc6L%pq>dCRhh%2~4BB?<^GOWRp45*K=f4S`MM<608oey2rEPdDxI~MX;@_oN1u%{eF-A`Zn$*(P%_+OC9v#T@-lot^%V`TeT|#i&rw|iiT+1WC|MUV%k(6hNT-hnx^!^Cp$}`-CaG2Cm@KJIulYL^A?}pdgWF2<VqbV7Y;`T3R*J|1*PA13PHZeb0m}S9T(FTSFaNx<xLt4T1+uhTDQWfedTsfrW@2iy_Xn;N?^CSZ9{XZ(}?7U^R{U?q;|Q1B2(pcmF5bkMw|{oS6~(rzbsm&;=EQbgH=9~aOHFf`$$`*HT`E0ESA2)nxCFlYYhI3a+n2b?1<_J1zNy45oqa=mKK<JNOZ$zsRWLuDgad6rjPnYh7~Bd&RE#vMlpyXr^7{1_e8uFIIc7BLFx!s-yM6+!0N)_kxe(;cAHJ**bXdanmW_bUVrxM6-Hzk?bY4~P1<M&Ig+UIS5`*NWbkk(Q?oYXf|yT@hC|AF7{)41wyt*aRp4QMj@mRr%<FmZ(NGygKO_hikO`H-V2D-)%8XY8QJiP$Zv`?_mw8GylV{_Ti*i1u^F+$-#V*S=j%m&8?3^#YT|+z%BV~GkDhPPzP;S9zL!4_tHs>{0l@8arRA7TQ7<l1Z^W{bPyW?eqC*Bc^WQQU5YA6eIcxbii&59@-Z-zymU)WoQ0Gqffr4b0E9{^fN*-{8`d*eTwo1gtQdb2w|`Sj+&scYS5z59P19v(7V-7_fTs(KizdrYFeJ(In6g?(`@c2PT85UisnF2S-Hv`*geE%tSn!eX%cRTaL_Z!Y9z2x{OWXFjs()huZ}4GFp}!{#VAC?=91ZlCXw?^`I4tWOItwLUf%Gwcd;iGY!D*!j(6dE((gWC@?YL;^F5X7z7i$boXx4EqVx0#2*Pu=o4pAHI9~;lbZ$yR0oepR6QnkG}u<<12T+ef-V%*LVK;Z~MosXZH_gUNL<a;DyVyUf^4AeC#0k&EOLM`01CQ*WcLcj(?9X-Pzc`j+GbW5=sTOEnl6$6&9FB%0@QjT(siWs|Om`^f9K2U}>9eGI6GFW3~4M+=!`3*l4e-D`Vn?>VdqH%PYP+bNK$S=(R($-)@mZCrdXP4E#S^#CyE|0o(SaW&')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_integer(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
