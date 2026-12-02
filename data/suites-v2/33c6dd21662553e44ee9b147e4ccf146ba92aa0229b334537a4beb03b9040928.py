
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import min_Swaps as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EA&2H2%5Kh@r#08-W4sf9ydnhClCj_Wlq#pMbfD;D<hduU0;l&V7f#3=941gfp{Mh4+9Z$Z=CfnVKyy+(P_?vIWW9Mi4>r;{>$FpBIirvM2mZjP1GfVTm;=p-*Vpbfwn5AjDa1IqUn?pa7<w3E_6T9VUp%L0HPC*4(enbI*QUC&FdAk!(T9wr<wRh%tbG8J;=wOZ!1!V=|)zk85|FQyu>7eW!RHPr2)a5fm9qI`@8XRAu#w*ZwOC1m<`CS{(=TK*;L>Xidpj%H$^ZTtB=1t*kBo)$f#9<m*A%h8?v6qM1fIx8=!joitO!Gn+8a<@PM?gI^r7SZNf>y{fYO*F7RHzI%f-+q#GSHx3#Cc~OWqbtsDHjE#opMo*96;!hQAoM^a{$N?0rbtLpTnP4B`e#TojKl|4Y?NO(Hk-wZvk~kbLCR*>B*Bg7uWepR^7o-(R;vw{1YE;8}1y&rtP+VEo)i{FJ^)8FS_H<X`IXM!bS?OitmF|s2#QS1kl)=_kux!(^Zj)<2%2py+8sllv)cUbo`<wF-u4!5b!l^P5@oHg98kR9u$ucfex%kOeOnkX9f2%28?NiJ4Xc2dB3=Ev!9k83hs#I)@Hx6#sF8526vw^n?F>(`HZ!9AGOSR`ve9ms8C;b!DEJ`$>)O3T_`}?@Qg1{jisX?G3(JM!f_<5ufN)n_0Pz{h69R%3U|zaA+NCb(!aZkX`q1KG__mPhZRNrW$+G|nXO$(khbA8o8K8=wT+mxoZEoT;;HqCh7Lg{i_GG%3I`IL85LBB^L>Y@8j$FvQgE_CCB|<Qf;NIE2>HJDdrVNqa39gUR-i#e3617gU|s~<Q!roLupyP@i%Rbqzp8#1+|_Xu2yZcqxwm%5!L6qUhVOxR_}$)KlGu5S3(&MGS?z($)FTa6#0LZ&D6j$_IwckYAs6SG2Ia6cdSqcwUtGW7CXoq1a9)UkQ(SZmc=F)r2x#K?Pz;%1J2x{&1Be(QK<r1@&r`~&;`<;KYJY$(+VQ<!zUk<n!g^lh{O%&BBtOx<>Vj2-Zv}Uf;?j?6*e$MFvSVQ-gFld$t5Cm17;;REET7qcULXrSto0D1xMzm5yxFK9bO3l{$HG;Fk|Fan1c4E81O2<fLI4b;!@&I^Yg&{|qy5Y&Z2~Z8fLImsptB=>iE3$m{kwDYi`Y+{804N8x5(-59jmcczcoxAJ6$3uM6kSsjSoTpO#xU%3lb;_xzdd3@A8nWiHJHpWOl5+T?ZSSUu#4Hh(*(vp1K>~8H+GlYx6B={~#l%pEy%kJvi@K0HX*Ea2Q=_3K%FUk2w`YT|^cA2kS5&CJ(>Yp^bAA1--70DBCZC*QA{nyy517?drp@T>Xg5_zT*^?k)>=Mdq36Q&J%{KZDy`3us)NMRe8?q8d6VsE_?vvGj+jr6|_iox)XCs5?3ODPW-Y#C}}e4eAUUk&7I_ew`iWM|T>G2vA}mc>K~oakL5R<BFYgud#D!ZhPSKRu(v={_1x8-A7&)fw@vlk%kV+&|kqYF@n+>BFqzV@e<JNmMu4*PMb;VC5}J|W*69kfbP~GH05x*_)bWLnx7pBtqd{xKYyCQe_Og|6LK79Yq1Hc(xEuNK5r$U5gCJkmmP~5EYf7~)lEQjti-KGTKP&=CIN!d@;ha_l_$HdEmDu%9$NgQwYRM{etK_Wjt-%u<UcIXKy&')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_min_Swaps(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
