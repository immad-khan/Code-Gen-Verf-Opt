
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import frequency_lists as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EBOJd_T4AoecWjl77$+xSn+g;W@KrfLKOqbsJsB;3Jp_`7Z1kZp#njk64&di39Edm5V5O@G(<@>)?RsB_e|MKI{TirGDAI+irc$jrf_uURRj!n}w3x1>Rnq}9lx*Ofy{jTHCH%B&eYL4GEbVa;&Eq%A7s})_XKdxT?8OSWhY3Rm+7%xBA^*1_phhuZoH5*OlnOEkSLFV0tuC{b_>zUEvv1|V5nm@bdE8V#7n!B#)=nq?((Q%0G#;)tUyFbq8jwbV!uI}mTfn<54t0%g8rmL6XJe;e*oBl>UY~ElHyxE^9yQV8zRxvJg%~xMr_~UYvpxB>Sjxc@@!#wB2W=_23#E`7@c;%eFFx}cQc2D8$(u+sU+v;qWej3yarjNO;iKJ!I7t_MN@oW4lm$o^(v?&X9dB#w)S@vG9q3@th#Tc5R#t=DBQL?=ZnlQ74V+BsO+LF{xfx7>=sC3s-!u}$x$>~tM)-?aT)^sLlN_|3MjlvL{lLy?gyYVJ!pdR5(M4NSUf;Hcq3(G2iNs3L5XZ%9GQUmQzz`JlL*cB~j({hI3+A`L5cT;E4_$aDVL>qXTmJ<hf8UUbFPm@P=$lP*wPEv7-8(9!TZ;Zbp#FK)!TVm)!+_N~#iA^6gRD`gNHOB^nnbgD(z`CxkBz;()?PAO!P*?GyK5cGdf_YLS`xp_KHDp7r04i~1*0Ay18Q)3>DY%M|3O$jHPwM$c>73;G=lphN&)*RQqg;-gdb3TTy}0y26SC-N`;+pqSo1Bh!O|`{LvUTu$MpxTSaUJ0E89`Y(vLwgfNG&j1~ynSEIfDIiz+I*1jJh5O5pED4t%9V8^p^Eb$q0b&uo>af>A~4W*UM*-OL3XLMslRGaECFF(@pEoFt&I0E~pf0yoS{LhIT#ElTD-Y&!f#bgx9hOEgV2YRIw|r`iOvh-B1MT|nG&VN5IqRQ#oi^H-vyE4xefO`w=5WO>SR_AyKpNx24YW0CT?sya?<DZnt;N&CGZH#k{QnsbFI6{WJ-PPx(*DpU=p6I&VPBhaw7@C$pfW3Jp)4HZFYCy(%d+ywkydHO>dyJ(Y+apo{bOQ3PwU`d;uai&D@|AYV|^l%MHuq&{@1z}}Y%8bO4E79-xF_!F-$|7ZFUX*OGv0sUp`W&9Pm52hH$SEwx1G$qabHuSrHGp)^eBY&rPw0I@VG1}j#D>EZExkEv%~|~&C2U9HgE+Dv)W<V&iTc3Mh5DR(FyQ#CMBQ=CnL0Q7nz0HxtOG6vsGL=4$m26@;>dxDAP;}C;_^F_JSK_lC#soBAP^BdK;yKn(#b|ndCE?!lzgY2=1BKK#HiB2s71=N;#^;tyyEeJQVW&gIT_eJpio`qDmM6cBecGVq8L0vA&LzUnu3&As5xnzH*e6KP+DENqCNRP5tKlyEogFx8JYbhC&AtT1duvG8GMyMF<#+Zs{sT~KWiDByXC7mL5-BEz!-y-fm^q)4Bt%JS!$@Qr4&N#W0)vn^(-6|j`I8mf(zp1IuM-T%(_6CCHlEdtuP~MTBKcPc6^a#f=m9{QfP*e?B>e(#1w@AZn_jULA08xw4qHQ)5>6r=ZjWa4mMia;(3LGm=PA8vN3T!v!zLf+6Hupd^!)85;<(fN!!Q08cFy4XS`<uh1M71fLaCuB(fr;OD{|!fjl-A(Zo3OEDY?9vHXypAD*o^v8X8dk>HB0hvs7uom}oU>G)9~X%th&!}p<Mm?+9>tti>xtoMnCHy<|+&%|a!95%!TE`tLgtuj^*8_x@A6r|;c=i}k*QUmEgGXP$aa~JRu#ari(y#mv(a+zU@XqnQ(2d+tPdT7^1iCo-5@xIk=>9*@-G0tQKrIOI&;7Bsd`tD%p0oqtIR%OWsCrNmJ7;xAN%?p8xFG}3%N7y9bU+8))<3x)aXz;TeRD0;<ZzuQ)m<#@tdrV=rp>AoGKvuxf4xW^N!p=Xp6ndDGr&`fY)Gu;^f$RrAqQUM)%?S8@$=L|_fRp8A<tYJ+bTebvS$exTtG}TFS=gV#s3qsBIR&Vg$M`x<5t={shqj2VE9?dFM4VbGTUX#elVx98Wj5ElUc@nsh9=C1FQElpk(Z5f9+0eilaOPK7WDF{6=x$Vz2Mq1)}tV(%sakd9<Zg`8g6oVl{QWhH&#X9yChl-sE@MJ<%JyJIwW>~Q^!Xd?zS4lJQ0)gY-eY1I6sE|GOC8I5C`ED#Hkz4nE<r4_dS@Lpz|s8)=S%#A1zr@TT$ETq_yL?TjHP{$6@rQ@+2X&sK2TZ@nmL|yl+l&GKb%(BjU&T;zdeAdBZ7Y3Yn;q;t*~sT6+?lGFlQ$MhXS%Hz%lv2gkzCUGjxy7@_)$93zfw5V8=hpgM4XV{CXArKX?!ilRtJQVbjyl`rUJMNe$01zPHQ94f~w`zOD@dGA8fmVMm!bTyGcNS^AayjsPcjfHyZEI1<Vmq>^>{<IzyG*?=$!H<NXc||xP77ze-KTyXF@!#;}Apr#-Fq!f%ySM3Je-iTpf;v4B;H)}pn<O$uZHC{4#(<tdi9l6eNKdr7qmHg<6<UzgAoeFI{HDEDE;O43FD;uL?LmUMi$R@0VKMLY_Z{AF(VQD`F%<1OLTbtc6KG|U-d6%q9fScRI=f=>1wYl<Iv7MyOdw?Hkj8f!!!7wEJAbFKn44yQTBwZlaF*>H9Zlf{HO~b_bANSok&(r3VH=H$EP=xF4;)10$Xq>lK3tF++g>5rwf(2CaS#9u3E{8hV=6l;GQsjYc-Lx03^XfB7MTSmjP`E38=?!%48=YW@nc;L;>V>OFqVE?8)<>Sh_v;@W*5-UwCz)90~`Q6)dDI3>n(kR4#c4zIm_g%2#iCW*0SV41MdiwaZ3ylHDE7XIijQ@3_T+RTY9@_=*uLKiM^$B(DQ$&?sF*Z)N?4hiTqcFv!9UmeW8Sp02U3XuxyE|tHP3umd3DW4^Ue0;V`-anINeNR{RtXtr*XM@M~OT#{l5GZdl^qd#Uz<-rD}~CTACysoSNpP`tYql<83W!ec4tRhJSk{W<{TM6>daHcKG0h&DJE(tZry^3h3z<N`_Ld6}6a`afI(R%ithu7gNJDzHCdcWs2z0_GC0-4W*jai>*RRt=aet%nubK^EVg$lsE&vgyd))LAQ-qH{eB#ecG3AkM4;mco6a_&<7-4Ve')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_frequency_lists(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
