
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import flatten_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DVO>1OD@Fg?(*v;q0nPige&a$AJ#E*+#ERsXKL_8=8o_2OYL~t*P3=8g65PyLOKUUYhcosnf4-)V!cocILh5=6=J(+rs*Y&EWs$cc%elwexg{|~Qb#--hcU5(Dzd62_B*|Xmc<SU&Z|(#P695+>I}NE8fG&Vt0M9~215*0{4gtIYWlc!k1n@3^4*&q|-qH!^1F1eV>jPeY2EZ%;=(0Z#-~s^Xx4!^j5kT5@`2-y1EY9YPA+_FAPAz3DB|f|XU{gRIUZc$}QtoCAi>m-G(b}~f#qiWLGD(T2Vr!VPR4^$|$YNRn!yGOeyj1ugi6Ka$myREV-){q02e1L417Oqev;|-rz-0he0CbDoB{?u9(*$5AS=RJaKrwx0S<_Q*zMM;gZ2C8{$)=!XQf-r3rzjgH)iJ3}igMYcu9y_ap?AT9MJhQ%904+0C~GriW&l>#3~>glP(fKOR8Xb^hB-Y7g4TpZ3i?WyYL+$Y6;Xz;&4<e-y8-~VUT@WRQ1+g90>E_uI{<cz<CZ{SLAEsbF<O>4*G`Z@E=<sDsTiv*2Cgq`Mpr~(9bBw5t90iy1;(<}#wbsjf|wrV2@OOh`YltoZOUL7Wri$tF;b(E7%5_k%a$r~Mv)Zs5YCC=H$$dO7qqD*7`k)o5Jw$A+D}a?lMr3k7#$o=NVb3)`B+g8^;TlY4(ZXYL05%sUa`U$8f&zyp~VWz&|1y9Ce@%7TU06v_r@uKC_|n~N{8$}GKF??jVGQ0uFzI7D>^emXQiNatgPq&DcUa3{xK!8Xi|nx@XIS|VV6%`LG)OLhEm~O3+8cB3n--RTKQ;WEKPF?jO2KWE&NrS%O}J0f+$M2c!LQn(ot~Zan^b(hv|H}Y$>*#6$;9$lsi#%w52kaPC?HujwRL_p0rC*Ww>n4tZ8ob;Kgyop~Pk*F+e;~Iwj?9Avl(&NcD!ab(`E!wOy}LPn@-ikcvygA#qH(PIEKmV`vI2Xlg~<B{owS<PE9JY1!zmiRZ9n8@3^2OHh`}M{AJXDLSJVq80<4SmuQsCqC-cCATCLMv`-Om=@IINz8l;8^+uPup7op5mcn2bp^!=PI-FiLn~Xp?HFx^=HLGiButHU913xNw1J39R}twB1wH@P$-hJRKQYhkQjrU97p|FuF$YEcsVJ<9BK9Sr&_#WwbgvgOrySxbYNztHyx?){eQSGZ_no_iKO4bI8_QfuD`Nb*$#9|#VuxJLc}B9M$LJTT^G>fU8Uz$bwxu#_03mHTXLxP2nVrSaYVic00X3XLPu8qT<M6UZ2j6D0?q%X^E8OUoY|qlC6xy?sqC<;R`Q1J4-z;mc*<+GYgc!V^0eC+bm^1R$o)e_9AOhl1A|mDBW6cgTVG*-lN1_-fq?&JxxiUpKLR|BL!9rz$`>>M(JF9SaLVUb99ITNR1z^cXl%um5BRE{~V|!=eg&gN_Rr*?EhK_bp9;kwYR)9c6yTH(6BGH_87O`TUj>4H@CQfS=CKVauj+yl<dJAA2(f}&T;A09G#THS{dpn)I?UO!OCFD;1&)U*cCS!AhuJ!yY6wmd1vdkNB)UwxU*Id~+TC9zhMa))ntT8fB(WiDlS@m_NL++eY;QK7QA#_;51NHV)$JgansZ<IxC02wIpvQjtSleEqT%5i>WGhmJC!!85^SXXe(DUMSn~I+ch`Gz~5drQ^&ZDzX7*f(_6kcam?y;HU>5r_)a8@`)h81zb1Sql2Xj@6I;XyYZKtV?*it=uajKYdRR(w@rg)Y55WI-8^zSOnW45~#dE83Wlw#$@ROo`)>Py*g#_#<<Vl{(G}?87>fa%JP_W0#R~NcgiOm09}IeITwzWel&XEmHoks)f~x94k(6lfqkNCL}ba{P;mpmgHcpDoug1LRW>Ca${0aJ~pC3<cYme5FLi<?-4Mln9%ug$4pKca*K+gwiGp|Mz)zk<6L>mske~P;lzb{-K5qjisAxZq!P?&Fo7<~W+^lSSkcP4mv0lXRza^Eh56}&kl-VCs4hogo!LoU>ElEw%(!UUYq;je8Nx#W4SR^T+zP2pmVk8=$f=xwT5p4ojy3aiFz8z@1xkyqF3}y}?ws0ETbG}JQqfM~BZ6$b>2t3JWtkLM;1)4gVLgHp=;AUEFUJ)q^LeeUEnK(Z^JdDEd<^Fy!nnh_YL?Z+<B84~BQCMvm-TZDi>_4|{P7`{bqR}{v9H>P;>|D<G4sA8nW5aRSIgp1V$%~X{%K_VY0{!3h4bg%!m={s>dof^&5AKDZ43Y3jd9jGgXM8<^J*b#`E%Mk!RnWQwVc>QDqbN@*QJzJQ!7x!uj@+tPY7T>k#-@Vqb9j*g-4PR@m6vauGYW8=c_a;RUfiD?1SDP&X3zcRCH+_un=g=a2sHNr7Iwh{yyg^Khg&iu+F@ZV*<*Efu)qFX5`#V8D*Z-7W_q~to&C!6Q+W3iRjCa#E_h()aaq6Kn-`Cy8>$`|Enn}sP(5)=#ax-8=+dldsuU*u=KvWHt1n}my+Vjh<(5*MEle+1GTbKdDn$0^!h{tEr2!imb~Ne@)&7R0E(wu>$<kii#jczkJ3e*HuCNJ;czVvH2e=b+^+J<I!`;JzZlC}Pi|^D)hf<PADp8gg2;H)0$Pfbm*rJNxd@Y~oaNpy;^Sou{V(b!)K>bD<|!tNWd<<65WxAH+A>tN21p;0i`%30{VKI>n!`kW$cuC-d8ep{&iIqIx#Eo88F*+|v5zO2wc_6F9jR;#FA%j<l+FOU#2qOW2j!fDq<4)jEw}qn(d&rPO!)AbbvP`gr$jj?Rf@7pvZp)6yup>gsEPKwTTU$ly<0|K(2vwo-lD{_+jikGKRXC^I{oFl!^4t@1y;lfnW3mxkO$V<x!gp?dCL0OHRRnDNdSRnp0$ARp}HMa+n_1MIV$8A8?<b+2ud~s+7pK2XB!MX>MFwbJcGMe-}!AOIXD=6`0~&H+<N@^qrqR_KX`ce<5v#`zc2kg_v^#GgTell@AhV&d*x{G$L*JH+<E=AgTbdy{qn<L{mrAn{XcKM{o^Mu91QMlzIf;TYdc4Sf8YD))@MH*9+72EpBb`u?c52M+Y???Ce?4~{ycsL%03711%NLBd<Eb>fUg031K<IGZvi|+aoczM;`Jqm64I8_8vg+r^Ap4')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_flatten_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
