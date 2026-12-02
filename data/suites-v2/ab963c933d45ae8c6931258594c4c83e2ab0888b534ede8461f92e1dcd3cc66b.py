
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import largest_prime_factor as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${TcIZRYh6#X;*&u0cf7R6mjL>NaH0h!P!K_oGXi3{%HhM@RdVjM(Vz%kKijD@ix))p4V!Wau<VJxhvs3;WoSE?YWEWT6doPS?)$()?Kop<m33_o)mC*cl<%pY9<6ESAvKV&hC%Sa<k4k4<=SUro8yLARx%3htuqyuprc!k+(G$c4mnP0k{k%G8Ej&q#Lh#biN(Kkqp5vR}~#q9M1UVeb%362UGFa3>?PsT&FhbYb^*_RqaUym4>F|z7>MhfFnjTxAtKz37)PB1c!IQ!Y_yVd&#Q=zV8&NNJhIkQc6b$bpWC!zCM=H!DDatZl~zW#9JUS#K7DlaaPQ;0mDy{6#R#K@#0-|IbeK2O>86_^I*gw5-y$6-RckgGYMJdjdGW}&aa970YQPMTjwcSu$BF<GI$2(y+WkD%r)RFCd~SDd}B0!gx05$5?0bM`v2o`X^`bsT+dW8^ckce7%L;I)-Gr(M~_C^(y$lM8)vXu{POU&eXoOMUueE<I)`cERc^CU;Qpvy{)3`=$2)sbl1)R8{Ymlc~F{sT+rx6WA}P%4+B~>jfvQPW!D255rV*<YK6L!za!!n4Qe|>dW0ZgZH|{kt>kvCUZJn`8t!X>^<tp%NF)T9DP7`p^lkf>M7s4xKu-R$XqIhPThP$T;%FxP86IGkC2EbFM#La{&4n{md?f2{H(J$wbmRSks9h6D^A+t9JM%`B%*v=>@G%fa1UQHayexXzK1F?;XA5~?^yMdsH3(u^BptyTMuw{Prj-4tqSujq(rKrE~UhbsVfFiucG8NPj01}Hua?I8Mz9tOfGrNwI*sMI^Eks$ZB*tu*b`K?XXmh!)t)QL=`|9Xq!~8$*#-UYsyrp9xSAKwp;a-BhERhS*<dNJ|Ea7#F;52<PYBBA#;-GVr&8BYIWqDuK{O>zq!tJxs?}Fa#L2I!X(c|4|I<4?v#OZpD*@r)I8P5|4UrQw~0BG@Osf2&elBJnvGxR^m*WJpys!XRGGel7jl6$bt&s^)IyCnMa02D4_=bxsIV;&%5s*;7fgq(eP3g}@<c{vzW@z;SdDHVgN&@-P#_`~S{t{}%GHNBrF{L8=ps`>NIy735sI_O(x(buE^*WvC{~xws-dnSPU9j{BVz4N1{3v~k<})0;47@Ek?R@HSPhUH=cvLZ)@+PJ)qAYQE{ju(I7RiuX_B3$qtZ*S|F833vOQ31')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_largest_prime_factor(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
