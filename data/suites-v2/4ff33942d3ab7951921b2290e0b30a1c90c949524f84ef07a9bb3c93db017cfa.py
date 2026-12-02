
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import add_lists as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DVTc{;Rac0h($KJ$y<L2T9)&~*;86x3ed<Mkp;vS5zY?31@IS@3_M9oUHHILl`BIHB-5<&daFHvt4{qaW)W_=(&^71RV2i=fl_j+QI%~w8dz_qJ;rlz~6yJx!Rac(XyY~7ij>gww5>guZM>a(~n2!f=yi0Ge1kAh_%zyQDyK1Is|@Vo}keFEhK$_e0-7ywk5h$Qmj<%p4BHI|of60G(m5*k@6kicTrBqaegmX~r8toC{l4N1`d!FF#MLLDerGMcY1v~rMw8N8Cq0c=t*KNEgt37n0S9_u7S&v||IOn5tMahwd;_nG{CP7Y^0jkWa2A$Yt3zRUau<jq<J^STUyvL%;FHFg5_@97WlW)YKi>j8#MyOrV`+~QrsDWhFG$@&0Yy9!yy?{ji>*2^)u62Iqdkhf(#<y`|Xll#J7H?v{jBf`f`X>mNB$<jc(aR>eXS&lcr8YoobaS|><EC(T3zK)IBOfDtYHp>{fhQYTZu9i7zu4aL53=d%;GGY=%fivKN^^mn|l}&Ah>byuZ%coqaH|B!EO6g>s;>|FzNV^kp>BiyY7{DT%yL654RTj@oxHA>EoE!2kq#*Dk&q{<S;_A7M7cqQ=BgPD!qBWeN0g@Q9c{+p=KqqER77;|73usy<$n{ugWJ4oh2<RvHlY?ZSU?@OCEX1csr7agM5L5X;8<h);H0@s{=63s^|J;ca_vBMw(7H@AdfC{qQR9NaWg=bGu+sWCjq(~vr;)AZ!{UVYu|2uMTw8(MfarA?l@)9x(d5cZUbg~DzLeN2>M*)2b0pm9`73U@0t#r*<$CtI+yHPH(1~Z|bY?OgatvQ@0&sI<y($irky<(c!j33tKzWu^H5(VUNP7i)`-Z*WWm}@VpV!8esae;0eq3Tl`&mUn*IgmKR?>QQ5?XZ~8P#<%G^*&8uxb@xY^;0P#irf13C+f2+bcBaO>7v==$4k0s!kau{k^1AUG;9>R$7|cqm^`wpGNc4gZ-H+dwz<uuDZqHg|AcgZ;}krwcCl0{g8YtnQWm$m_K~uk9U6Zwzup)k|U3focs89|M1bRWSx8k8Xy3^3gBx1?gapW0&;)en6E37>ZwXzOgb4YIWQs0WYnpM^*WUpNmz0pxQ5Zw^V&G{Rt{Gr9*zz*)PcBe16Ta5d|2A_x9pp9&vA?u^lTwG4!NS5ZCf|8Up5F;$GzX&xEBS+Xm#@aOH<}9<$go%%$Tf=V4F_jF11m|n`?)fuTw31Q_xyOqR+WOu+VIOhS<bNsjAyK4N;2k2jW`uW!}X#h@D)6{6jKya}vU8c-B3$u0Hqky%c?3+)>$ZL@6`5ARjAI%*4}*G_FF4{Ja!}8h!JIC^bb#iDEZsa8%p)e1o}_Oza*b;b3PE1gUDt*oGS0k#KbN>p&IU-XhNG2?N2pV){_QRy9>MekfauR&zw|er;2`t`TBo$9h%}@nZsL1f0DoWrcmj0@GQ6=#P$U{^(PO&;Is1zxjvFA4TM3gZvfP{u_Wt0XzoaaR5&McoM+hgQ9mD%LC#Nq-3?c<EfseP7PLVC&x(yGdP*rj*itTF`eXTG6ZO<rt>W-+P%#f>4R>JbgSVG61p8vsLYYGVmY+G^NT-y@5I;N|EbeEqem{h_~6fupWgZJg?Ie;#`E+6#r};CJ^H)F#__F0P>;z_81rWUJPY7C0OtUl7n_0(E{_6u_~ONj%ku#4$U41z1z!IG;Db=cj%~Ksa0~5SDzvu*@H~M30C*vzL|z2&5`YUCCGxT=N3i(Va8TI+MKPI}LV@uDC#oxNrS-Nlk?b;n*m_%<up?XgK@k)WnTPg6W_kC>H3~4c+n?Tk>TcrR1X3VDXl@L~0%Tp2VlxP}3Xi!6{-<+(qfhssyxnzd{8~d<8lS6*zPcQk`Vo)FwZdy5*x}l#{SxPh9itoED;v57HdvPrhN9u(%W_KtG4Kxf7{WjYyu(0-F+9}l@a20+giqzK4k<@Nm6H7g*@X+Y2v-p3-K~Y5>mVCQ?Z&BNy;?NOU*#9FEBTfaHJn|k*>Jm2aM@m~^hD`yy2DzLy5w3jyKNg8k%y7t-K`+#{E#+U$^3CuSv8HQ)f7~3Hn1~;4590cDSM4<n0m$j^9Zl$1Kmg0utm*x`-i<X2+n(N5a@PX2Ff;D6S)d4u3nak2jG^>!O`Bz95kP#*Y#uNt2^`Y9P)ZJCV<vhh_%K-vj&8QLsPiBU{&huvqm!%H6P?1JZFB84R5c4UD6DSl)i1WZkj<Uc2wt6F|T1azV#z_eYo1`W~GBm>Y-OTO{{d}I3~A1z=(M_(@;^bLS&WIXVLXO#MP(C0rp3SQ66cFg)kV1&CXB$_2*Z9fBeXn{FaOq!6dhZ+0&<s(XpaeBXB2%ZMoOD=i)A&_TF&j+Nsw-R*F1v(h(h-X0{S{2VcJN=$G!lN4Yu(vV10-?)GlD_he>XDuS@46y!9?7hpMj5yJ#*VcZR6C&EB;xb1s$OJC3Fep!EJ!kwwO&2p(T`e6X8+xy%SQL+!#a;8N)-ifk&w$*26IOM)inKa{F)BGOjZXcBP16f{z@#d*;vy{3gbCeszknWzI3=5+vv`J2Zh-vJd2!&O>h-<rFnTbi+WnT;VX7e~q=^EZC&@2Ss--jW1XXa9CZhyt>otcw^{2)}@qx}3DPqgv;`a>@r`RBKux@BwU%5Q$+t%K3g(|IDt8y@@7)ek;&d<$!lZ-*;CPUE|STj)wIt4$!iZdZpyGXz$0@P{gjWhHbR*z>&TSjPhUf$9->9CpNt<0*KgnkQ=WE964!lQTaW2S<}}G{`cJENMsWB}zM;k*TTDPUm4iZT39O6ax^i64r6>D;;0d^WLEgt61IL-mUtjY7#R#%U5Z?d2$q_P6>;+JgJiL@vAT$VWoa+d3T{=j~DVz8*HqR+dN_U?dC4->*y9~+{_|vXsL_0hFgy1)l(Sd5$?8r2_O}IC6qsyX-ZeZpnMAYe?M)%=2kf~SIoL)iSNUyl6Bj9mbNAjyOm7q++FM_8KfzLtEm%}4*TB3Z_z}H*xWQ`p0RkHaJh&d^ps(Zs}Un-!*V36+Nw#Ksw$sBs7Aa=S~fAMNxEhZ7)T{mXY9PJu|QO^L7oLO`#AvT0GtP~1K{5P;MXI`^C32EwOfN?S?xQbes^1pCcB13+4u?!py;&>Rj<WVRev$n)B}ER)7Zaywebq7XZ?D$%MWu4gFL7($fjFv?6u<6vCXXN3a`3(@ms+Y%Wds-!&7G{=_uKex<e@m-SA=0FRu3aNf8h(Rbz;$d!k~E&!q|tF||)Ji-!1W*-2PIX}kW=>aevRTD2+bVqy$`<i(99$qXAzk~v5Vc*yf|eA<lsFS^H$7v1^BI&{44PTWMQ+vqmid<xNRrPLJNR?zgN<V}&-bKeeB{TV~&pVDajw~#{Y(55uAdr}K(_>`@#eR;Re_YlvuQ!DYf@fQ>(4gP|{_6E5QbnZKu;sx+-0Pg|tUI6a{aD9YLPyPplq2S&')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_add_lists(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
