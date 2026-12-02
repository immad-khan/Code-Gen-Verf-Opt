
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import rotate_right as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~Fc>5mje6z|!donsF{P>=;YvMR8MY!(y`R6JM|qoT~jV~J*#on==yEEX#$cqLx=#YDkG{e&OXczyEv3p7f+qnN-Kuf$A(*C%x}!TnWlzv`-~>aLm|H2E>zRrRatSFc{Z_p0{jF3<Cp`A6HP{~79-hFS)I$C?kw0@?vNKps#46ai?#vSC|>cZ~n)1b~J4VHE}z1{MYu2A08S*B15F9(-!+(ko|4+jWlG8mpK{<*re+b_(Ehz*4{fU@c$}unBMnU?e08+M*dd6)+DlpSqp}m<>1?Fb6QVp=&;+s9IY9=mo3*tN~mJxE@dj+$DeYVgN?W&H$VVIE%yvKGp+R2w0?cUE^PkLD$fzc3wzXy9#gv;5NWk!1hqWLD%O}|4RUn7+VJD11tyNQ`p&na~i(dr^(3Er19Z&0Zsxya<w@mNTJ~?0sT~9qGFIDJ72G6S&~wL^o5JQJCs}vlUAD>_7JpP1z4TP!UjSX>KX&Aw^w%Tn5fos!<FsR|JQR{$Eu7yP|uE3rmFRh>cmKu4dYGlvHY7Z0$dEZ1aKi>O#`vNwK7%rM<%z`3)PA0j<L%2sd{#FeCJp_zipgVMn|iG!g9*X0G9)<0IUP7jZ$VvkL5?Izzvdj=%q_*-hm5tAA@|nI}cXdyx`~3!(03rsc{Ld2VfDgs{z+Usd8aAb$@F2<S!ooudr^Yjb;@!_SXHK<M(qZ_XkB{nG=n!fL#l?j!Fe1+ZfJUza-0`9+{0HG0~!wtWxkub|-ig#wRP2S~iOxfi&3CjKH$%>g{9IiHXS}Uuw&n?LCsI@K;AN!~AW3z{>}wtIuwtmz%<p{t|;hU^hmG;2Ri*#F`Y}>`UJqnLFQ5YRfFC<;)u6ElN5Dp_lsN&EX@_LcldI{3U%nUj%Xb&v{`)+3kQ^qXe{j##=Ad-sMRaotgqmK6wzaCRu68mwdz|chV5I&`2!#Xb?r3PqAlVyNci7f@ZdR;G%{Oi!L4JsabqInKbQOuQbi|%4X)e%d$~ER_nT&)4F`aaCm(({W11gYw?9yRV@B66~r5Rqw&&tpDnatCVJB}4J0efY<Wt=G${oxq|y!@aWF7fW-lWbwqV-;V}NnM-GF-lqn^4hEPbhn_q96wnt(vObD?rsoMJV!ku()UtQ1)CH3kDZzg=f<qI*qzNH7^koh*f3jm9aKs5d2nw1vAZ$}G(@?`wWI<HiCeIx@Cx$q1ZXbm8^i2S8eY?FQ@wOhqXRnkm&Oir6d*iB&Y)R^GE;`@A&hi_7Lgz(atC0gnJ41?&OrwNgC`PpF*;bfpeX2>(|4n2uXEY#to1-aEQ}&rE!lt!$bcjYerlrmJt<u&X?B^B61BXFmpb9Pk9-Nx)NpeSoLER_@0+Vlh^65I{H8=W4QA)6&)ybf+Mo5zxSBkJSbPx(&I_P^x2*!d?nMgBj(a?=uamS`OQ4cNyJYwIJ*=vSBT7r7{^5zASYcF&F-`fad`F0S5rjduCf=;dmDks|YGt+bJ@r9p674M!1I?U8E;3lG=!H;{}b%8MNJKL6^wirL&->D$P0mM&Cl1HeG2lsq9-c*?&h|X>!+mzE+vWYim!8mePWt(bW@)N!}9KNt=9Tfe4(EpVWusQQKv1w3!%lRwL)sro;~7=gVG#T}&f<U!KAy38Zw4(M2@c`{X@<Sui)(o02X{NSAVgR{^g9Uh!0;uVj$hkwK16AioKC3-C7Jb-)`9@+2XsGO-n^i9q$XO>$4uxkgik2h*gnX_7$FRFOw7OOKN1MJ_fXf<8$OrTF4#M$@8VY!&C2MNqyE_yF(@;9bCbo?`ZbZBn=xI`1O6irraKLd>8$ON!rECI6v|#F!<ua8F-!$?u%`<cy|n<i;(&oto)NO;l32q<W1;*D0S^MLsPnYRHAZx!j~V#l$KKpT-DkjFFoWj5TxSKGJqBhjD2<F0p5Kry!saXyVHzDcj|NHAz6fOi9T2rRS7{Or}bk2_4W3V!)M3&WWepjuUd?F7!<tc52<<$m#cofRCs@o7N@S=+Tjd@wD1}b|LZ$g6|M@`7z)V&x<?1Pza@XR-~_HRk>$K4xvpxi)W~mlop?kPXV6+J_mdO_!96HfakTo_7r0p_ztSuPzc5s`VD;U4+Fjfd;|E_Q}=h<b2`4*#bKQ>9WLr=nB^@<S;<@)@ur|Cze^@Kv2l$rGus}pCyyX)?pEB7=+qQg@|m_4iz72G9o@NEx2C|E*+n`%8tJ4t<0n2@m5o=@bobYUZ|HKnO+GS=Nu`^OjtCTf27C|r0q`T>C%`_h^$`?#VCe%fQ>w`}%fwrVRFg$zO&`u#&c3joIm_ACNY%QN3}cGOmf*yvh{`95xh09V6|qvZC6J`Zo5LS!;_&ZRz;A%x0e=Ag4EfkGFTLa2OQP@86j<_UE`y}Wb(LF2Wtrj71^31bhbWEZYrGk4yveNH9XhD3Q?pJ_-9VHBu3|O$(#hX|e*ksBzkvS$e|fF6Rs~|Qv`o5=(%*y1Nv+v&uj#<S`YJ)5S|ndNh)wBOT)7iYh~@P@Ii-W4ijYwo*#*+!F`jWHhOwrpJc&5)PQ*o#CMZhG&m`9}o26_<o$fRttWr~XWYmeSfaNk!qKu28DmA6-x;Fh#jw?;pN8$GLk=pgp*A^42m;%bwR>vn6m+Ku0UrQnrk#BMiO5{Pr=XsSCzgV7x*ea$xZ<<t}AaKs|$=5e5PQw(H)?H{zE{H_`O_I8d&*ZYS=C(mBpX4`0{(K^9dZfF2!K2gPbL3o`ISt71j~T?|n(NHTsFM@#9UC3(4oyKaRkGTP0^{{cT?=FC*%*+uuJc$=RSk`%3nD)1d~AWI0Tuvy01E;0GKy0uychdibxi*IDF4948GRJ$LRT96ACK35aR')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_rotate_right(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
