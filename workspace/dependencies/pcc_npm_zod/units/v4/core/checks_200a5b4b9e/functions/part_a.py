# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_91079174da = False
def fn____npm_cache_packages_e149b34141797f1bdf_91079174da(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3, local_t2p_l167_539316a31d_4, local_t2p_l168_b0cb593167_5, local_t2p_l169_cfb1510321_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91079174da"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        local_t2p_l165_e9f40e69ab_2 = local_t2p_l165_e9f40e69ab_2._value if not local_t2p_l165_e9f40e69ab_2._state else local_t2p_l165_e9f40e69ab_2.get()
        local_t2p_l169_cfb1510321_6 = local_t2p_l169_cfb1510321_6._value if not local_t2p_l169_cfb1510321_6._state else local_t2p_l169_cfb1510321_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91079174da, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91079174da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91079174da = True
    try:
        value_8 = local_t2p_l164_eedf7b2887_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "inclusive", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_12 = local_t2p_l169_cfb1510321_6
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "value", True)
            value_14 = local_t2p_l164_eedf7b2887_1
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "value", True)
            value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_13, value_15, "Le", True)
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
            value_11 = value_18
        else:
            value_19 = local_t2p_l169_cfb1510321_6
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "value", True)
            value_21 = local_t2p_l164_eedf7b2887_1
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "value", True)
            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_20, value_22, "Lt", True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_11 = value_25
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_26:
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_27
        else:
            pass
        value_28 = local_t2p_l169_cfb1510321_6
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "issues", True)
        local_t2p_l170_ee05324780_29 = value_29
        value_31 = local_t2p_l170_ee05324780_29
        value_32 = "push"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l171_a234491217_34 = value_34
        value_36 = local_t2p_l170_ee05324780_29
        value_37 = local_t2p_l171_a234491217_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l172_329f1406cf_38 = value_38
        value_40 = local_t2p_l172_329f1406cf_38
        value_41 = local_t2p_l170_ee05324780_29
        value_42 = local_t2p_l171_a234491217_34
        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l173_06567c6827_43 = value_43
        value_45 = local_t2p_l173_06567c6827_43
        value_46 = state.global____npm_cache_packages_e149b34141797f1bdf_bef6bccabc
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_46, "numericOriginMap", True)
        value_48 = local_t2p_l169_cfb1510321_6
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "value", True)
        value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_49, True)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_47, value_52, True)
        local_t2p_l174_40543aba3e_53 = value_53
        value_55 = local_t2p_l174_40543aba3e_53
        value_56 = value_55.tag
        value_57 = value_56 == 0
        value_58 = value_57
        if not value_57:
            value_59 = local_t2p_l174_40543aba3e_53
            value_60 = value_59.tag
            value_61 = value_60 == 1
            value_58 = value_61
        if value_58:
            value_63 = local_t2p_l165_e9f40e69ab_2
            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
            value_62 = value_64
        else:
            value_65 = local_t2p_l174_40543aba3e_53
            value_62 = value_65
        value_66 = value_62
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_45, "origin", value_66, True)
        value_68 = local_t2p_l173_06567c6827_43
        value_69 = "too_big"
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_68, "code", value_70, True)
        value_72 = local_t2p_l173_06567c6827_43
        value_73 = local_t2p_l164_eedf7b2887_1
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "value", True)
        value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_74, True)
        value_76 = value_75
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
        value_78 = "object"
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_77, value_79, True)
        value_81 = value_80
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
        if value_83:
            value_85 = local_t2p_l164_eedf7b2887_1
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "value", True)
            local_t2p_l175_9a4619eb6b_86 = value_86
            value_88 = local_t2p_l175_9a4619eb6b_86
            value_89 = "getTime"
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
            value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_88, value_90, True)
            local_t2p_l176_e12fe5541c_91 = value_91
            value_93 = local_t2p_l175_9a4619eb6b_86
            value_94 = local_t2p_l176_e12fe5541c_91
            value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_93, value_94, True)
            local_t2p_l177_6943ff4e80_95 = value_95
            value_97 = local_t2p_l177_6943ff4e80_95
            value_98 = local_t2p_l175_9a4619eb6b_86
            value_99 = local_t2p_l176_e12fe5541c_91
            value_100 = _Vector([], 0)
            local_t2p_l178_3fae759af4_100 = _Cell(value_100)
            value_102 = local_t2p_l178_3fae759af4_100
            value_103 = value_102
            value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_97, value_98, value_99, value_103, True)
            value_105 = value_104
            value_84 = value_105
        else:
            value_106 = local_t2p_l164_eedf7b2887_1
            value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "value", True)
            value_84 = value_107
        value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "maximum", value_84, True)
        value_109 = local_t2p_l173_06567c6827_43
        value_110 = local_t2p_l169_cfb1510321_6
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "value", True)
        value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_109, "input", value_111, True)
        value_113 = local_t2p_l173_06567c6827_43
        value_114 = local_t2p_l164_eedf7b2887_1
        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "inclusive", True)
        value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_113, "inclusive", value_115, True)
        value_117 = local_t2p_l173_06567c6827_43
        value_118 = local_t2p_l163_2b47db7f96_0
        value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_117, "inst", value_118, True)
        value_120 = local_t2p_l173_06567c6827_43
        value_121 = local_t2p_l164_eedf7b2887_1
        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, "abort", True)
        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_122, True)
        value_124 = not (value_123)
        value_125 = value_124
        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_125,))
        value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_120, "continue", value_126, True)
        value_128 = local_t2p_l173_06567c6827_43
        value_129 = value_128
        value_130 = _Cell(value_129)
        value_131 = _Vector([value_130], 1)
        local_t2p_l179_3f91bb9e57_131 = _Cell(value_131)
        value_133 = local_t2p_l179_3f91bb9e57_131
        value_134 = value_133
        value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_134, True)
        value_136 = value_135
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_137
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1071efc9b3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1071efc9b3(state, local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1, local_t2p_l343_a5205c3b57_2, local_t2p_l344_14dfc5db96_3, local_t2p_l345_3f7dd99a61_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1071efc9b3"
    if not _by_value:
        local_t2p_l344_14dfc5db96_3 = local_t2p_l344_14dfc5db96_3._value if not local_t2p_l344_14dfc5db96_3._state else local_t2p_l344_14dfc5db96_3.get()
        local_t2p_l345_3f7dd99a61_4 = local_t2p_l345_3f7dd99a61_4._value if not local_t2p_l345_3f7dd99a61_4._state else local_t2p_l345_3f7dd99a61_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1071efc9b3, unit_001fbc40a058, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1071efc9b3:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_1 as unit_001fbc40a058
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1071efc9b3 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isInt", False, True)
        local_t2p_l346_6915abd1f2_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "origin", False, True)
        local_t2p_l347_8684e3be51_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "minimum", False, True)
        local_t2p_l348_5ae7dcd2e8_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "maximum", False, True)
        local_t2p_l349_5e2d6d5316_12 = value_12
        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_14, "$ZodCheck", True)
        local_t2p_l350_8dda48208b_15 = value_15
        value_17 = local_t2p_l350_8dda48208b_15
        value_18 = "init"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l351_b2d5fd1391_20 = value_20
        value_22 = local_t2p_l350_8dda48208b_15
        value_23 = local_t2p_l351_b2d5fd1391_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l352_a99d0414e6_24 = value_24
        value_26 = local_t2p_l352_a99d0414e6_24
        value_27 = local_t2p_l350_8dda48208b_15
        value_28 = local_t2p_l351_b2d5fd1391_20
        value_29 = local_t2p_l344_14dfc5db96_3
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l345_3f7dd99a61_4
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_30, value_32], 2)
        local_t2p_l353_e7ab0aad91_33 = _Cell(value_33)
        value_35 = local_t2p_l353_e7ab0aad91_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_36, True)
        value_38 = value_37
        value_39 = local_t2p_l345_3f7dd99a61_4
        local_t2p_l354_3cc7795cc5_39 = value_39
        value_41 = "format"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        local_t2p_l355_f589554cb5_42 = value_42
        value_44 = local_t2p_l345_3f7dd99a61_4
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "format", True)
        local_t2p_l356_bd67c8ae33_45 = value_45
        value_47 = local_t2p_l356_bd67c8ae33_45
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_50 = local_t2p_l356_bd67c8ae33_45
            value_49 = value_50
        else:
            value_51 = "float64"
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
            value_49 = value_52
        value_53 = value_49
        local_t2p_l357_942e417ea2_53 = value_53
        value_55 = local_t2p_l354_3cc7795cc5_39
        value_56 = local_t2p_l355_f589554cb5_42
        value_57 = local_t2p_l357_942e417ea2_53
        value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_55, value_56, value_57, True, True)
        value_59 = local_t2p_l357_942e417ea2_53
        value_60 = value_59
        value_61 = value_60
        value_62 = local_t2p_l346_6915abd1f2_6
        value_63 = local_t2p_l345_3f7dd99a61_4
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "format", True)
        local_t2p_l358_0a0b7adb78_64 = value_64
        value_66 = local_t2p_l358_0a0b7adb78_64
        value_67 = value_66.tag
        value_68 = value_67 == 0
        value_69 = value_68
        if not value_68:
            value_70 = local_t2p_l358_0a0b7adb78_64
            value_71 = value_70.tag
            value_72 = value_71 == 1
            value_69 = value_72
        if value_69:
            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_73 = value_74
        else:
            value_75 = local_t2p_l358_0a0b7adb78_64
            local_t2p_l359_4d42653e51_75 = value_75
            value_77 = local_t2p_l359_4d42653e51_75
            value_78 = "includes"
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
            value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_77, value_79, True)
            local_t2p_l360_0fb3d2e78f_80 = value_80
            value_82 = local_t2p_l359_4d42653e51_75
            value_83 = local_t2p_l360_0fb3d2e78f_80
            value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_82, value_83, True)
            local_t2p_l361_5f6d7b4964_84 = value_84
            value_86 = local_t2p_l361_5f6d7b4964_84
            value_87 = local_t2p_l359_4d42653e51_75
            value_88 = local_t2p_l360_0fb3d2e78f_80
            value_89 = "int"
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
            value_91 = _Cell(value_90)
            value_92 = _Vector([value_91], 1)
            local_t2p_l362_879b73cb89_92 = _Cell(value_92)
            value_94 = local_t2p_l362_879b73cb89_92
            value_95 = value_94
            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_86, value_87, value_88, value_95, True)
            value_97 = value_96
            value_73 = value_97
        value_98 = value_73
        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_98, True)
        value_100 = local_t2p_l347_8684e3be51_8
        value_101 = local_t2p_l346_6915abd1f2_6
        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101, True)
        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_102, True)
        if value_103:
            value_105 = "int"
            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
            value_104 = value_106
        else:
            value_107 = "number"
            value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
            value_104 = value_108
        value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_104, True)
        value_110 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_110 = value_110._value if not value_110._state else value_110.get()
        value_111 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_110, True)
        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_111, "NUMBER_FORMAT_RANGES", True)
        value_113 = local_t2p_l345_3f7dd99a61_4
        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_113, "format", True)
        value_115 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_112, value_114, True)
        value_116 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_115, True)
        local_t2p_l363_609a962c3d_116 = value_116
        value_118 = local_t2p_l348_5ae7dcd2e8_10
        local_t2p_l364_986e6144f4_118 = _Cell(None, False)
        value_120 = None
        try:
            try:
                value_122 = local_t2p_l363_609a962c3d_116
                value_123 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_122, 0.0, True)
                local_t2p_l364_986e6144f4_118._value = value_123
                local_t2p_l364_986e6144f4_118._state = 0
            except _Thrown as value_121:
                if value_121.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l365_dc11485d25_123 = _Cell(value_121.value)
                    value_125 = None
                    try:
                        try:
                            def value_127():
                                nonlocal local_t2p_l344_14dfc5db96_3, local_t2p_l345_3f7dd99a61_4
                                value_128 = None
                                try:
                                    try:
                                        value_130 = local_t2p_l363_609a962c3d_116
                                        value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_130, True)
                                    except _Thrown as value_129:
                                        if value_129.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l366_a68c10f84e_131 = _Cell(value_129.value)
                                        else:
                                            raise
                                except BaseException as value_129:
                                    value_128 = value_129
                                if not isinstance(value_128, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_128):
                                            pass
                                    except BaseException as value_129:
                                        value_128 = value_129
                                if value_128 is not None:
                                    raise value_128
                            value_127()
                        except _Thrown as value_126:
                            if value_126.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l367_14d9630820_132 = _Cell(value_126.value)
                            else:
                                raise
                    except BaseException as value_126:
                        value_125 = value_126
                    if not isinstance(value_125, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_125):
                                pass
                        except BaseException as value_126:
                            value_125 = value_126
                    if value_125 is not None:
                        raise value_125
                    value_134 = local_t2p_l365_dc11485d25_123._value if not local_t2p_l365_dc11485d25_123._state else local_t2p_l365_dc11485d25_123.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_134, True)
                else:
                    raise
        except BaseException as value_121:
            value_120 = value_121
        if not isinstance(value_120, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_120):
                    pass
            except BaseException as value_121:
                value_120 = value_121
        if value_120 is not None:
            raise value_120
        value_135 = local_t2p_l364_986e6144f4_118._value if not local_t2p_l364_986e6144f4_118._state else local_t2p_l364_986e6144f4_118.get()
        value_136 = value_135
        value_137 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_136, True)
        value_138 = local_t2p_l349_5e2d6d5316_12
        local_t2p_l368_362cc58a57_138 = _Cell(None, False)
        value_140 = None
        try:
            try:
                value_142 = local_t2p_l363_609a962c3d_116
                value_143 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_142, 1.0, True)
                local_t2p_l368_362cc58a57_138._value = value_143
                local_t2p_l368_362cc58a57_138._state = 0
            except _Thrown as value_141:
                if value_141.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l369_94f30f14f9_143 = _Cell(value_141.value)
                    value_145 = None
                    try:
                        try:
                            def value_147():
                                nonlocal local_t2p_l344_14dfc5db96_3, local_t2p_l345_3f7dd99a61_4
                                value_148 = None
                                try:
                                    try:
                                        value_150 = local_t2p_l363_609a962c3d_116
                                        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_150, True)
                                    except _Thrown as value_149:
                                        if value_149.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l370_2b87c65c33_151 = _Cell(value_149.value)
                                        else:
                                            raise
                                except BaseException as value_149:
                                    value_148 = value_149
                                if not isinstance(value_148, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_148):
                                            pass
                                    except BaseException as value_149:
                                        value_148 = value_149
                                if value_148 is not None:
                                    raise value_148
                            value_147()
                        except _Thrown as value_146:
                            if value_146.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l371_6ecd3c440e_152 = _Cell(value_146.value)
                            else:
                                raise
                    except BaseException as value_146:
                        value_145 = value_146
                    if not isinstance(value_145, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_145):
                                pass
                        except BaseException as value_146:
                            value_145 = value_146
                    if value_145 is not None:
                        raise value_145
                    value_154 = local_t2p_l369_94f30f14f9_143._value if not local_t2p_l369_94f30f14f9_143._state else local_t2p_l369_94f30f14f9_143.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_154, True)
                else:
                    raise
        except BaseException as value_141:
            value_140 = value_141
        if not isinstance(value_140, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_140):
                    pass
            except BaseException as value_141:
                value_140 = value_141
        if value_140 is not None:
            raise value_140
        value_155 = local_t2p_l368_362cc58a57_138._value if not local_t2p_l368_362cc58a57_138._state else local_t2p_l368_362cc58a57_138.get()
        value_156 = value_155
        value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_138, value_156, True)
        value_158 = local_t2p_l363_609a962c3d_116
        value_159 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_158, 2.0, True)
        value_160 = local_t2p_l344_14dfc5db96_3
        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_160, "_zod", True)
        local_t2p_l372_e9c71ca793_161 = value_161
        value_163 = "check"
        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
        local_t2p_l373_fd1ef3ff75_164 = value_164
        value_166 = local_t2p_l344_14dfc5db96_3
        value_167 = _Cell(value_166)
        value_168 = local_t2p_l345_3f7dd99a61_4
        value_169 = _Cell(value_168)
        value_170 = local_t2p_l346_6915abd1f2_6
        value_171 = _Cell(value_170)
        value_172 = local_t2p_l347_8684e3be51_8
        value_173 = _Cell(value_172)
        value_174 = local_t2p_l348_5ae7dcd2e8_10
        value_175 = _Cell(value_174)
        value_176 = local_t2p_l349_5e2d6d5316_12
        value_177 = _Cell(value_176)
        def value_178(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_63f5637195(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_179 = capture0._value if not capture0._state else capture0.get()
                value_180 = _storage._copy_e18b50ad06c684(value_179, True)
                value_181 = _Cell(value_180)
                value_182 = capture1._value if not capture1._state else capture1.get()
                value_183 = _storage._copy_e18b50ad06c684(value_182, True)
                value_184 = _Cell(value_183)
                value_185 = capture2._value if not capture2._state else capture2.get()
                value_186 = _Cell(value_185)
                value_187 = capture3._value if not capture3._state else capture3.get()
                value_188 = _Cell(value_187)
                value_189 = capture4._value if not capture4._state else capture4.get()
                value_190 = _Cell(value_189)
                value_191 = capture5._value if not capture5._state else capture5.get()
                value_192 = _Cell(value_191)
                return value_178(value_181, value_184, value_186, value_188, value_190, value_192)
            return _Function(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_63f5637195, invoke, clone, state._function_code(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_63f5637195), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_193 = value_178(value_167, value_169, value_171, value_173, value_175, value_177)
        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        const input = payload.value;\n        if (isInt) {\n            if (!Number.isInteger(input)) {\n                // invalid_format issue\n                // payload.issues.push({\n                //   expected: def.format,\n                //   format: def.format,\n                //   code: \"invalid_format\",\n                //   input,\n                //   inst,\n                // });\n                // invalid_type issue\n                payload.issues.push({\n                    expected: origin,\n                    format: def.format,\n                    code: \"invalid_type\",\n                    continue: false,\n                    input,\n                    inst,\n                });\n                return;\n                // not_multiple_of issue\n                // payload.issues.push({\n                //   code: \"not_multiple_of\",\n                //   origin: \"number\",\n                //   input,\n                //   inst,\n                //   divisor: 1,\n                // });\n            }\n            if (!Number.isSafeInteger(input)) {\n                if (input > 0) {\n                    // too_big\n                    payload.issues.push({\n                        input,\n                        code: \"too_big\",\n                        maximum: Number.MAX_SAFE_INTEGER,\n                        note: \"Integers must be within the safe integer range.\",\n                        inst,\n                        origin,\n                        inclusive: true,\n                        continue: !def.abort,\n                    });\n                }\n                else {\n                    // too_small\n                    payload.issues.push({\n                        input,\n                        code: \"too_small\",\n                        minimum: Number.MIN_SAFE_INTEGER,\n                        note: \"Integers must be within the safe integer range.\",\n                        inst,\n                        origin,\n                        inclusive: true,\n                        continue: !def.abort,\n                    });\n                }\n                return;\n            }\n        }\n        if (input < minimum) {\n            payload.issues.push({\n                origin: \"number\",\n                input,\n                code: \"too_small\",\n                minimum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n        if (input > maximum) {\n            payload.issues.push({\n                origin: \"number\",\n                input,\n                code: \"too_big\",\n                maximum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    }", False, True, value_193, True)
        local_t2p_l374_9ec5c4477e_194 = value_194
        value_196 = local_t2p_l372_e9c71ca793_161
        value_197 = local_t2p_l373_fd1ef3ff75_164
        value_198 = local_t2p_l374_9ec5c4477e_194
        value_199 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_196, value_197, value_198, True, True)
        value_200 = local_t2p_l374_9ec5c4477e_194
        value_201 = value_200
        value_202 = value_201
        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_203)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_be7bed3652 = False
def fn____npm_cache_packages_e149b34141797f1bdf_be7bed3652(state, local_t2p_l767_4e0b331f2b_0, local_t2p_l768_78a200b398_1, local_t2p_l769_9461ad846f_2, local_t2p_l770_844ab64cac_3, local_t2p_l771_ef86241590_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_be7bed3652"
    if not _by_value:
        local_t2p_l770_844ab64cac_3 = local_t2p_l770_844ab64cac_3._value if not local_t2p_l770_844ab64cac_3._state else local_t2p_l770_844ab64cac_3.get()
        local_t2p_l771_ef86241590_4 = local_t2p_l771_ef86241590_4._value if not local_t2p_l771_ef86241590_4._state else local_t2p_l771_ef86241590_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_be7bed3652, unit_1ecf3afdf6fe, unit_3b63b15b2615, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_be7bed3652:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_0 as unit_1ecf3afdf6fe
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_be7bed3652 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l772_01e028b4d2_6 = value_6
        value_8 = local_t2p_l772_01e028b4d2_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_b", True, True)
        local_t2p_l773_25a2d54c13_11 = value_11
        value_13 = local_t2p_l773_25a2d54c13_11
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_14, True)
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, "$ZodCheck", True)
        local_t2p_l774_f1bfee5ad1_17 = value_17
        value_19 = local_t2p_l774_f1bfee5ad1_17
        value_20 = "init"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l775_706758f197_22 = value_22
        value_24 = local_t2p_l774_f1bfee5ad1_17
        value_25 = local_t2p_l775_706758f197_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l776_8a3d472d54_26 = value_26
        value_28 = local_t2p_l776_8a3d472d54_26
        value_29 = local_t2p_l774_f1bfee5ad1_17
        value_30 = local_t2p_l775_706758f197_22
        value_31 = local_t2p_l770_844ab64cac_3
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l771_ef86241590_4
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_32, value_34], 2)
        local_t2p_l777_73013fae5a_35 = _Cell(value_35)
        value_37 = local_t2p_l777_73013fae5a_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_38, True)
        value_40 = value_39
        value_41 = local_t2p_l771_ef86241590_4
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "pattern", True)
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        if value_43:
            value_44 = local_t2p_l770_844ab64cac_3
            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "_zod", True)
            local_t2p_l778_53aa33fb10_45 = value_45
            value_47 = local_t2p_l772_01e028b4d2_6
            value_48 = local_t2p_l778_53aa33fb10_45
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_47, value_48, True)
            value_50 = local_t2p_l778_53aa33fb10_45
            value_51 = value_50
            value_52 = value_51
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "check", True)
            local_t2p_l779_c8c1da2317_53 = value_53
            value_55 = local_t2p_l779_c8c1da2317_53
            value_56 = value_55.tag
            value_57 = value_56 == 0
            value_58 = value_57
            if not value_57:
                value_59 = local_t2p_l779_c8c1da2317_53
                value_60 = value_59.tag
                value_61 = value_60 == 1
                value_58 = value_61
            if value_58:
                value_63 = local_t2p_l772_01e028b4d2_6
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
                local_t2p_l780_fbfd6948bc_64 = value_64
                value_66 = "check"
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                local_t2p_l781_c47e86511d_67 = value_67
                value_69 = local_t2p_l770_844ab64cac_3
                value_70 = _Cell(value_69)
                value_71 = local_t2p_l771_ef86241590_4
                value_72 = _Cell(value_71)
                def value_73(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_00c9c5e098(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_74 = capture0._value if not capture0._state else capture0.get()
                        value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                        value_76 = _Cell(value_75)
                        value_77 = capture1._value if not capture1._state else capture1.get()
                        value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                        value_79 = _Cell(value_78)
                        return value_73(value_76, value_79)
                    return _Function(unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_00c9c5e098, invoke, clone, state._function_code(unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_00c9c5e098), (state, capture0, capture1,))
                value_80 = value_73(value_70, value_72)
                value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n            def.pattern.lastIndex = 0;\n            if (def.pattern.test(payload.value))\n                return;\n            payload.issues.push({\n                origin: \"string\",\n                code: \"invalid_format\",\n                format: def.format,\n                input: payload.value,\n                ...(def.pattern ? { pattern: def.pattern.toString() } : {}),\n                inst,\n                continue: !def.abort,\n            });\n        }", False, True, value_80, True)
                local_t2p_l782_9fb05ece17_81 = value_81
                value_83 = local_t2p_l780_fbfd6948bc_64
                value_84 = local_t2p_l781_c47e86511d_67
                value_85 = local_t2p_l782_9fb05ece17_81
                value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_83, value_84, value_85, True, True)
                value_87 = local_t2p_l782_9fb05ece17_81
                value_88 = value_87
                value_89 = value_88
                value_62 = value_89
            else:
                value_90 = local_t2p_l779_c8c1da2317_53
                value_62 = value_90
            value_91 = value_62
        else:
            value_92 = local_t2p_l770_844ab64cac_3
            value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_92, "_zod", True)
            local_t2p_l783_2669cbf378_93 = value_93
            value_95 = local_t2p_l773_25a2d54c13_11
            value_96 = local_t2p_l783_2669cbf378_93
            value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_95, value_96, True)
            value_98 = local_t2p_l783_2669cbf378_93
            value_99 = value_98
            value_100 = value_99
            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, "check", True)
            local_t2p_l784_c1f4f6aa18_101 = value_101
            value_103 = local_t2p_l784_c1f4f6aa18_101
            value_104 = value_103.tag
            value_105 = value_104 == 0
            value_106 = value_105
            if not value_105:
                value_107 = local_t2p_l784_c1f4f6aa18_101
                value_108 = value_107.tag
                value_109 = value_108 == 1
                value_106 = value_109
            if value_106:
                value_111 = local_t2p_l773_25a2d54c13_11
                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111, True)
                local_t2p_l785_e1d90031cb_112 = value_112
                value_114 = "check"
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                local_t2p_l786_6ad99cade3_115 = value_115
                def value_117():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_117()
                    return _Function(unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965, invoke, clone, state._function_code(unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965), (state, ))
                value_118 = value_117()
                value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => { }", False, True, value_118, True)
                local_t2p_l787_046bc2e8f1_119 = value_119
                value_121 = local_t2p_l785_e1d90031cb_112
                value_122 = local_t2p_l786_6ad99cade3_115
                value_123 = local_t2p_l787_046bc2e8f1_119
                value_124 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_121, value_122, value_123, True, True)
                value_125 = local_t2p_l787_046bc2e8f1_119
                value_126 = value_125
                value_127 = value_126
                value_110 = value_127
            else:
                value_128 = local_t2p_l784_c1f4f6aa18_101
                value_110 = value_128
            value_129 = value_110
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_130
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3(state, local_t2p_l1071_f0f9021633_0, local_t2p_l1072_381d99d455_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3"
    if not _by_value:
        local_t2p_l1071_f0f9021633_0 = local_t2p_l1071_f0f9021633_0._value if not local_t2p_l1071_f0f9021633_0._state else local_t2p_l1071_f0f9021633_0.get()
        local_t2p_l1072_381d99d455_1 = local_t2p_l1072_381d99d455_1._value if not local_t2p_l1072_381d99d455_1._state else local_t2p_l1072_381d99d455_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3, unit_a28d0c353178, unit_ac97b36f10d7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3 = True
    try:
        value_3 = local_t2p_l1072_381d99d455_1
        value_4 = local_t2p_l1071_f0f9021633_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_4, True)
        value_6 = local_t2p_l1072_381d99d455_1
        value_7 = local_t2p_l1071_f0f9021633_0
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1):
                return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_1f814fd3b5(state, capture0, _Cell(argument1))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                return value_9(value_12)
            return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_1f814fd3b5, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_1f814fd3b5), (state, capture0,))
        value_13 = value_9(value_8)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_991b27426f = False
def fn____npm_cache_packages_e149b34141797f1bdf_991b27426f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_991b27426f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_991b27426f, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_991b27426f:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_991b27426f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e68d8ed3c0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e68d8ed3c0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e68d8ed3c0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e68d8ed3c0, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e68d8ed3c0:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e68d8ed3c0 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ddd22a67ca
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dff2cfb74e = False
def fn____npm_cache_packages_e149b34141797f1bdf_dff2cfb74e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dff2cfb74e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dff2cfb74e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dff2cfb74e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dff2cfb74e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheck", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
