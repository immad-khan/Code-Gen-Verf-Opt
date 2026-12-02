
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_Product as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?Sdx%y=6u;j-blvq+*Ui+_ZEY*Hc0=>g<^xwLBj`mBP%|^qV(4Wz=|NEjn~D@EiIG_>JqV@9ibzUhCGizKBof20vIkCyEoCJtZu2{H?|gIbx%Yna?dl)n+564;-81K$-<dOW4=nLKZ%p}tociz9Dm6$*vJ68xh6)V5F?bj-#jk`;ncoXC9?S{>FwdvSUFx4ajo}oAO7p`B^{3M9iwFH|UA)c5dwr5B^gE1f=H>CE219iS8dD?te9V(%qOnu<!BDM{2jXd+ja(f*5l3KiJ*54RE`_um(kuXMf;1P>dcBw-P&|h@qF_)yG(*C0Nv73mGe+R2dRrG>ktY?h_!loCTMntgVZCI%JPXnw4L=g{c{V&WMC;7{o><ye@5zoG%__8greX30n0#S8C}O&rETJK1s6ovejd^3@u9FKf?1Dy<dMH+5IEG=ivR7=u(4YWi8-~N>WM4C&F0r91DSdXYn<880pPV3`&%d!(Y+SZwlo;{rp@T|eEHuW&UoL<r#vWH*+pK&n7IZ3UMIFpItfbk)6llkfN*dj$q|W^mxAB0Qz@YG}Xt+*EU$0bB>v|<^nyRD)zXR{+=`OjnCFhC7?MiB2mcu$G0qQaviV}|e+_AN@OTvj_o03G!s=Oz5J@8kT7<aJ76JL!y23sx%z~s0igtuqi6ydFz_{hBog*U%_QJHsy#L@fal?S3<b8`iZm<o9sOX+fxBefwDbfSQSlG1Ge24X~`&YPK`Y@om$|6&YHCd8|Gh-HHn-77HtN*kqb7JEroCvt6sxCOE*(5o16djdL8gI*oVk@#uX&4}`NItD{q!czb<7>_Gch$aHIT?374ZH@kT(g3yYF`oiP%%>^p9oIv?!9Bx~+?3`#!*2xCO*T|FJzk|vyM=i?GmP=|CLk-&Dh688c7YO;l63?zo0;3a<@-VLpUccmO`29+dgnpoHfDz5rQGeg*IyCPbOE&Q@RBwOp0;;l^1^sZS(TyLx%l4&ox54I5_~G6K9xw;EXNXra6xvB7HKHtdsxV*twD{~8)Zg~zYn_iCkL<5_|G+XZQ6;8q4;2O@F<7u^mz!AmpJpop&*C#@8R%46xp;>RF<fn^3TQ(!_BW~to*@V&{+9Hy`ZrQnfEAWKE{w^TTyX`=|rN*4cc{&1L6rUeUqaI7Te^W#Pp|Zlzv%0)#awd!t=B{eDOM|p9M_e6_YytSOXUHUTv8C3`<~Ri$uE;PoKeQW&|~RIph^*l&ifp@=CV0>M*qa?OB<_OXRcAd5%G)wN|=6XvIK{foZ1_TdP8=QEwuc(Q4F(Pu()YmBe8@R)<g13Vh6KbE2#;O}B!20Xl2Ec+Zdo)nxFJsN1AXTMNY(*~(KFolOH)+h1b&l9Y*MrDS4o*nF8G_X)k6R2^eAF+69!0-aZ#1Mga7!j6n^+KVmU9Bos5AdwM~Uhg%?uQTM-j2-E`?Yzm7H51wDBch-Zt*+n8LMDi}7!67ZSy;k1Kyf28($FBg7{&K}I?x7X>1}Ag6DL@#zo%n+(lJ)BCjVXFZL;x9LrTpA*&JyH--pHr&H<pDv`($ro0P);kTHi+ta!gghiwJ$5dbz9agoCzpCpC%G4MW#=S7mY_5N7^HFzTM_EtcB%2KS*%rCEt<i(t5O4yaQ13KHh^j4<$R;N%t!}RTOXA_EBFSG;GcNWWrGt;M}ZY7z!68)<1_CWD-8?V0`C-nh6lbAG5z2ghueCb}CsF*mFJ$`vvV;pPR5s8zSTTik#l#8BjT~A`+A?%xYPP*QS5xW)2w?NrvqZH0Js6kYh!fLc1lfPqRFYp}Xlysfw#Lxr4`=0rwcmqS{X7ZI_UCcpf|KK@vF(n;)!(M}MeoFU&>+<QD!uuI`znpn<^Om{4F(US~>nLcbcN~T+*%C@2d!fv6p8o-eBaDr-SME$ePOVLIG~S=k?sQ^fPfA8ocUMtLEC*T<{F`~VQ0A&5Hh1d){7*6mkCy7)@aX>^w2!+GTQ2f4Hcg#A0kKa)KINqrJbkg3R`6s{@J<7z%ZqnB<|~W^5G|Hr#mu4Xm*sl0wMl#?5gA)s1>RAaa|ufEc+js3v^VWnxzcG$0JODbHOtk2ugS$}TJm*3=z~1)`Z@W)B&L7D%kYK*9RSeUT)e$ZJ8_U{bnFo3_DlrF#X3L@WxVWh;kNHs2eIX6-+SfF5Q7h{Y<QcOWV5MK5}(FmTY|_aRYS-nECmX*N3?W|oESe0(}y#vxo%!n;gGd?)#DxKI%ULr_-dS%7Wf*>G9u~hGCiR+AY{8UY6R5z%##jx5w2fu9P_@A@-$gNjbf`br<lZRU3Q8Y1AvR{wWZzhYo6P8{NTLb%={8P{Pbws&SqIYI=Hedb}-4@v5Rij<D82E`7|{xB3CivZBV+S#%4&l5&6V15doOQHj&gj!iEH2l^F}z9bro@?z+spPh`BQNE^!h$p-I#C=e=t')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_Product(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
