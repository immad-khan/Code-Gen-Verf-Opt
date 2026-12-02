
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import replace_blank as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?RTWb?R6mHs7r8XGQ-fXQiIDKd|Di%RRYa}!xA|fh?A|)+LQkrI$ZM`%g2!anHA|fJ)AcBY>f)C<<N&iWo+_~)RncF5I?ZY;mbI!NteCIMJ-B}+P7?>a08H|3lM(bXq;iJIwgNE16l*B=aA5>zsiC}xH?l(~o`n9mSfg06j?QyjhS&&#pgp9;8X?$=cI$B4YL3K4UD2l&}?C)4<cZ{P5kQgJ(MzZig^pI#-6#cX_g;ur@{Yd-a>hjg)m39V)qd<Fi@~*eJwbra5zv-PqTTlJyQ4c*2w=*a_1aXUr11=lgF^dhMHiX&`!=_WLc^d0s=>0fT#CBH3pyuhGyhr?96A+=t_!+<y0N_r^N0I>*7ZsxPv0QP88JL4I(Cy6~@G;jB2~#9Yk#HK4mIgfwg2dx6*eO@ALK#D4+Bm*5y(ggR(HNIH?bpn*nS(S!%2g+_rkE56AxunUD)Y)idNGJGV>g_Kr@ZsH(<iN&Pn?D>7op2jrpt=YQ>M?F(+NiggdqPceBm$^qi}?ME-0g9Fg93#(d3bqTds2+wm?pKn9ZpWVef58&jpB33ATH~NNc%^dJ&osfhfXDP<5YZ7A9GQl9|9=pCX(RB!416_Q5v7r3I@rsc-jC52P@l!hi|`F4QhF9X?8W&Mn1>c@`tY`yl#=6T$ADOfN>(HKpqU(RJ71=@5#m^oHJ|?DS@bBsY^ubIZJPjN0L#x1r{=(r><{;qE~7{ZvGe*gNmRwi!_#>0_4&itd{O&&;SulU)o`#|aAU1sOi<=1yiQdgLaE@>ACcT88RG0;|MY?uII~8?!pZU$Cl_Oq~#J??LidB{80c03~5r-T`F@axCaPy4Jd%4eTxJ-DI6PzM<55U4-MqaLhT)V#{OoILZByM4%U02&*(J34!}fE42-B77bjWQ-f)M3Y^3^t=ylO?X1%uFC@=&RqKwy%C!XpS#V7%_q{6mYr(ZwDV9pyN#ILej!MS}Q+BcE`cN=KNAZSe7h|yY&BDS^LIH_+Va_2lF~nHBpqL~(%z|td$3%19uP>n==hAZKD6^c!P)(WLQ2PF$&+E^*I>%$>6%29Qx<ZHzV%)kxc<%c`T>%_orCaS}6!?Yl8n$4TM$OOP=;MpU^%kBEZzbyQpkT=yqihm8`XY5ezlXrHX#<)FA3s2gMP|@#Z#ur;d<2MXF<3ttTS4B~3Z~uOiaqHwRIj*8(d&7>e1R2MG%f5knXFn?8{)LlzDems(k-32^%Vw8byIekZ!m<t`dX3g8!Y)2Dg(LPHJ%NSGxJ?(xOn~fq4Q<m9T~z;SdwMA2Piwym45m`HpDM=SBsaM-!NfwmP<>!ndAl6g)Y49CXj8U#g+fZprNeO&^lvnHA2$=hh|z4Zq@0(XeG&dwIAC5rWS*|7#IuxV7SgLtemo=1(pAc|DA&')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_replace_blank(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
