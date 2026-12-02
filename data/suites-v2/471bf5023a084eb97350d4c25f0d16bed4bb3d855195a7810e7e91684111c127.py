
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import split as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E9%}?7%6ps@i#Nf6hu+Z)TLzYAV)T$JkN~i~<N_%TBIr>mV5h6JdEGJS0*Z!C0pV|4aXFTJXu^rn@g19(|J)U{r@Au|So}5ytbW(XT;K$>d^DrIWkL@-1!!sPuc<_v=XAC{#-ZRGk1;bW;^zUx$6+GyNXY@Ve&NFW4<ErD{-@5%fy9$4~WjxGv$(*<DD|FLDmkoFcUh+zIDfIKP-kZ9k@h$i@nhwFl=?`uub{)^qbJ4<h8qXNHc#YTi2k?wv?l$_3N35dD4t_GhRNz%TW8iM0AG_h@_5c9U72!>LFPJ5CY0xz=Gk8f#2O07geZbR#mu1wrczQ~Yun;Bh_4U!QbN=vYdNI7b|2*#6gyCz?IP#2RU&QBb1%G~WiDoYFs-AJ_i~cjF(KEWiw0I5M5Lfez8oAl#Zkps~hr4N!o2Ox7*J`GPB)1mKf#1PnRQxq~*#oTZMt-8+QOKJT@Rkt(u=WWLh>W+hk+GvyyH+eJB98+iqm~--lH)Y=7H7$+-(b-Nv#}C4Y&#?cW;ELwxSGjwRxP~lD%GWKaM?8NGF5$tdjuyb%imhZ3ZIT|?RBl<RyaQC>y`dsVpn+5cowh-2@5K@Fz<%k!tunr1)cLRGXiQ8hY--_gsXCYB+y!(?k}^?aB#z;Y$HO~38o7xIL_-%wA88$V=3IRW||IhM;5g@5m{A`6e^l|woFsZVq5%tf1}Gk=(0~KJ3tpa?IGm=P&SUx1zTd1it69+qGf2;Ww{|&Nr(porRW1Pm#nT3BZ)18=lDv+@pCer{M1K8tIW+XA_A=d=9#u7k@$cb2cNrw<aLl*8Tn+o6zQ(jiyFHGyR|5B#o1-?sBpj6vlxSx$mBlHq|#IMgq{{ed}R`3U0%nm=7G2%6rv`6jDn2q@pET!c02@7CR83Tq5p6g<1L4D*2Q+2rY=|b@S&-tYz{df88%qOOcCU$qK_4^f<AE(o1^X+MC}jyh^#e!R#QV;6%mGDZB<2t0^8ODRCCFaJldy73~R7Q%#<8YwHRc=!PC=4vo97{^1!GKtc5YJhK5!RbZ;sbUDSO0u`Iim%z}u}xs4N(>CIL;p;l%Lw1Zv`*bLFIEX6_DGc$z^ol#LfUqiA;b?f7M+mf&%5Ec*N>EvGrHyKKYuRJX;MMUBnaBxFvK)L{Z^e&`sPV-Rr?=t8<tI0@==PC|GD66CisX7<QIAofiYpurbR0u!?#=fo87OrO}8hPpr?oxzXr?aJ6IxRrmz{v~qI<+@c^XqMZ14XTH*&gL9sNGxIX%pB(VWLS>)Hk8)>B>ZeM4J**U!a;%g^DevJG6ys%_eijrtg**(0nh;J5F(?-X;lH(r)6Dt+3N6i`d0>rt(XFZzwdaO;9#)>^CZ%sSs*Ng_5|*tMwJMnQ6#qUP+8b)!RvEIUyAioSa%cbgJF{0FoL`pjcKDdzU9spfgJ*Q;M52)J=bPnsk>osWh}()bS0dj<^Z0?0Ylg&v9>l&V6(|)TZB<RCp<f1-&She7MMYTOh;ff-+>REPvDqwVa`7&{stROkWu4L$n|s*=zIZeSHko#~8E37Ret=rJ0Ll71UUo>bdMV#E|HPKKdE-4Q4N6^c{zvR5A&~^HK}N)Iy8flR5ScsK;55CG4l`55X`kH*!(+X;ytl+5C_+@cM_XKBO_51rNUo4~><96G~fLv;mO{-oF7HA2)*3bSEt6lT1npPKZ*wV$Mlq6E(Y=#we1iX<6-tJMr^ag;feRgepI6tS*kAh=Ja=jwF=I0`1}$SO;b2SjG@<4BAM_>_z8S#s2RczzN&3k94Bw7cGGKt&;2ufSDP<r0*~k(Irebco9KY*EFw_0+MhGwoBE<HW8i+NXghS{-%pHiT2N7%=o4i=p16fvhL<fZ2mh{(5<MU_#OY~#=!T~s$#o^IqGX^nh?eARJ7%Q$45IO3U}JPr2YilNq}#*wNoiTPW?K102?<Laa1n$6n3v?GwK^90ZvmL^b^DBRH8Pu@-6^QpY&<80Mp@6788JJvi}X3u~UoQwZk*4Jb;(CPwnuwqI0n?>5A4Nty;gNmd4Untt^YBC|#R;+#1MyrYTu=#u&B73#d@X*+W@Xa+c3Ok}OM9#UAkEO?tf-{5ffz@)W-#5k8lSu!MLnRg&yklROeTNRzw>UuU}ke5O#f2x0zUa?hMU=F}RLWUKdKZb$ma1;f?*tmJO1Xr6z}lI)w|C|!&D*Hk<B#*XNYyU_z54Ne2a9{o61_wrQDymQLlT$_1w?C71y&kF#_fq@e$tUq>OfVoeh|Gsa@TTUaP=hTu=Sa8otc8nxr<EciY8#&3ICUUTI<p=-+Cm94j<0T`gw;ZqIB>=-0Vwn@E#o$8$#64Z4m4A}Lr-(vNBq&E@_&?(p8QT')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_split(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
