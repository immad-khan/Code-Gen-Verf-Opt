
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import dict_filter as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~Fa&2QX96nC=uXc7`y0s%@Xse}-qCfLq;oxLDXqAejxMPU^QazL(PEmk(0<+W(r<ieE;M{Wqw50K!{3b;~kE&L0u)WUJ@z`;EPzh`@G&(1hruTi9z&D%FK@BQY@@6DS$*i{tewbFxO@7IAlwc^+S*8Ha3u-Gk6<<7j_+_qcuD^}|=*v%&U1(nn5zS%k3(_UpaQ8)P>>g@TIy({dFr%>4sI3?i3P(m?+Vid(O6ccDv3zrt!jiDG%j-YQ2ikfVK%mq`ZOrc*f#pA=n!??ovms7CG<Pdk%YPXv<!{yzvi&o3~VNcK>dtkL1Hp7M8(FRy;n>|S=cC5=b?Apz}7JC{MBRfvVfmw2PmYjVSoqZ0)3n)&ZcoD^E6fdEe&4&j2oeLRGCKd1u+RmYfym%hP$s_%7ryAf#?FCEF<qk+?he_lI@@uRCh(E#7r%Ui^h-V(O|0oXJ$PstUKZi6tcQ|l191+Xr;RTIUZb?@)=O1qi+|q)v498J7tf|g5+SGCG5F87+BY@i{4d*Y<m_lY}Y5e()^9ZM$T>E5myIos7x3LLlXf^BN207}Eyt~@EKntt1=m9KsT_^Ai6ebEB3Cm%KMT4x86GcrHIk(uI<qc2JBB0`*$7wS;WRIX$!r&nD?CeH?>G(44E1hwlBnO@h-jX5JjQ})^N|=K|(TF8wX~EPf-&B}Mg^6)6(IDOkY6(xW`gwmyb*`fi?7O~pmfho`Ibj-$%cf!KOL|pTRb4CBJY99s)O53~>*b1On1){K<@3lrIe2bKGmRP^b+hitCB1%s$Vi=wLS5%(^($@ntL$k!p1~+1;P4K9BFN#Dq<L%#T%hKT;2o$&>v{oSsS}&jRW_CJR1v`iC<&KIJ&rNt>cZh3;fgk46^A{fl}~eD6~ugh|1Zo(n8Sx833B*|qz^j0o}O#cU1r~N1Jl<DXg%F1nYiqBmc(rwnYb#O=qE<ixy$iTI{T!i7`z_>M$pmGkfdGq^ED$)d{OT7eJ|M`-Enq04jWSnzUJgExbAeKRdVhT415tD=my=fcEj!fwsHi13B^|Gh9+s-<Nit|*ibov_fG+r!b9Pf_Po1l?pWwtbp%lj0`qvVgZ2C!myi$E71;q7-uC2`BZX}WDvo^Z*ieuQ&!beq$ruM!Kx`J&pc!#E^UnpbrKTf%)^(BnDow{;`aXi)d0zk6kMoo?PT`%?keUl2-sa2;D9S}QA<`tdfg3x#pgVt3C~Hb#90ylvFM804U4HKl44i;E+zEVVp@$g1V;r1~;LFhNs0;U-(#+|<Y}c~aTn?@^S!~#Ur9Ifl2Ie6ijw5?Z@C60WEk<644@lNg<3B#gzwXBsMy`-UVsk?KtG)rwP?ig2g@A7ddCQ94SISC2=&_fU3hJ;Q7QMMZHQLp@k2M>#gIIRzJuQ5{U1lL0<W5@cw*UBT(`3CnCZl~xR#7f}lXNv!)z>&h#ys9HY1QCuq2~mpI*84Fg*}wJdL0Em6~RqKP;~{pTb8=`1%472lg!kyl{6PN#s2F}(M@sGM!3^^U<KF5R>P*)3+PVZ$MC>p1}0ZaC%lKwNpY2V!1$!UCZ$p|hg;q3x}9@@Z_^j}sk^|>g3O?2KsJ=jJC)6Hi5R;B@1Lj|i_7IoxvEvQvbn6AhTvXY%o_>yn+KWy)6k^~_!MKqCUpO)cw<VRn{;DLdm@f;Y6jwsF6KTroKd2Gu0`h2SAw&NPqIryRzdp#_+La{A*l#+Qtw4B-cd4CiOlWCZ_+6WDKzkPIE&ASkJZ|LPG=NC')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_dict_filter(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
