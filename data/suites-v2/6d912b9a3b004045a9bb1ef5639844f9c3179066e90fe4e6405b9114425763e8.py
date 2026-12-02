
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import filter_oddnumbers as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~Fby>1gh5I(T)e3#gXkS@Ujg&GQwprk-TNQjbx3X1}X#u3%gAc2HvQy>aDcqMp&JV4|Zpx`ffc6GD2yEAjM_NCdJeLMT@&d)cq<D4F6S$1o5dTIS<v9lgl@U*%N!w7~k3^@!13=<ei7%CV*VgYX(kZ53X1M?b~(!krt?c(O^T@b2axDCT27@ooK0;T|9vj@XI3|G41lX&R{w$PXtd5gXvwqRc1LT2;7&(F_SSvz(46FwTu8N5A%k2i3&8kanT;c9m^0A7Au&tLvn56uCH--F>5yv@2(aVvH~qlJGURN`(&IOPZrG>OGJ665H61dLrRfGJX7iU?-67sjY%5G?UXJWRpC=uXpr5c6?SO0o{iJRxA^3n>f~oJP{ubo0}gDdFzKBbo0wMat*8<|{IAi(Va$GcWecYS%L|>}t_lSs$gu7@f}&biO)=j{#Gay?$sX-;A{{nt-)~&okyJnQSPmkq0<%c#cxfm3$;Bcvu)phcX|GY19g*9<(YjS;?fF<u7=`)YQx~CN<s3f<(uM;^ypvDR1?ah&`Cn+|}>H_l!j@?E{w_p<^*YKjknB1~}xRlGsP#KgEP3Mjp?*M}z^SXpnP9?k`@7*2O7OuC*qnOg2aVNlocul*y_xFH-bX;sigo$gpw*V-~uv@~VD^;=PJWsh(HO2-Fl+@qxuuTD7;2j;anlRXJ+1#_+`~Aw6iHeCN$Y{|a2I@Fw>ciaAbjb@q1=p^PP(hbk=DgNKdt;PgX8VUf`llzB4W`Lwzl8&93?b7EUercbWcEG1k}$!5|VUn^67;B@}PgC+`Q%%;YSVkNsxSwHS~s3MjSIVf<&i4Q#({RR4+5YWMa%PbBB3QNj+GPf5>nAqITh6lbKF0?{VrbKJ6Di&*=N|qz?NK#`Uf$9~(dlVyd_B$r5-X9SJL%WJWQHkXQOze!v%M>ZtIwhmMO4PZ{;up~U!6!|rSTeFoz~rK_b2wdI*zqmS=H0-wr6|VGj)K$SZ6^l>=|}Dum>17|{Fs!+S#+Hu(vR{I?l!%}CEQ^p(WG2ql@Sa@A}OV{nUYe{QOzhtWm6Dhy2vCPiuWa%4PW-TQA!JpDy24{<V2GysL)<$w&X*q-!N>e!D%U}#p<(=h!AXxf|<8376H5BJfh6S`vu1{0WgK`O4^MKr6`AHc)q|;K{<5n1IB7}my)Eu!|U!E`<zDnVp!qWni{gVS(B3OEwNP00{!`Mvma(Q3*rjD)~5UkCy{WPfSd*^(WnMaP57MK{+o;>7)A3T-*}hQl{83*K`Fsz+qjCD;@;d;WxK*mChsFYKG9?>T2ytgzZDcOw(a?QA?1p(ZZI0{-Z&Fjat!>j@)l^`5vqDm+uU)myWODVaLqtuExY}ci>R&ZoJv2a0Fe#Yh_k#Dgx$wTH*(f3d^ZlNMBR1DRs8-1Q~4{3+YHt9aSb0ucf?DUEE`M^Fkpk6kcgc<y;_?4i}w;OQPptu%^r71!X;OKu#th=U;S;T@NDZ`;e^&hjaoJHT_b}^bChE-8P1j8=HhmlIVMZ*;ZLZ+0@9svirbP)yQ;Ns=N?g`c8CR<PXsiI5x<L`aleax7L3vVFCdzjl5PqVOzk7!cYLq5jwdH{GuX?gJ)GRl_!1w}$r2Qr66~R;_ttV8Ir1gNNxKQMZJ>)=_DEZvrb<D8kEe>O<bM;3$+Q')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_filter_oddnumbers(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
