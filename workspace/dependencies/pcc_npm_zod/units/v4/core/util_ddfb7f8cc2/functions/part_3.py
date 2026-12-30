# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_80b56cf969 = False
def fn____npm_cache_packages_e149b34141797f1bdf_80b56cf969(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80b56cf969"
    if not _by_value:
        local_t2p_l83_8862fa430a_3 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80b56cf969, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80b56cf969:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80b56cf969 = True
    try:
        value_5 = local_t2p_l83_8862fa430a_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        local_t2p_l84_b80febd6a6_9 = value_9
        value_11 = local_t2p_l84_b80febd6a6_9
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = local_t2p_l84_b80febd6a6_9
            value_13 = value_14
        else:
            value_15 = local_t2p_l83_8862fa430a_3
            value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_15, value_16, True)
            value_18 = value_17
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
            value_13 = value_19
        value_20 = value_13
        return value_20
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14f098bb7c = False
def fn____npm_cache_packages_e149b34141797f1bdf_14f098bb7c(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, local_t2p_l88_53a4f681e3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14f098bb7c"
    if not _by_value:
        local_t2p_l88_53a4f681e3_3 = local_t2p_l88_53a4f681e3_3._value if not local_t2p_l88_53a4f681e3_3._state else local_t2p_l88_53a4f681e3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14f098bb7c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14f098bb7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14f098bb7c = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "start", False, True)
        local_t2p_l89_8ab40717a2_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "end", False, True)
        local_t2p_l90_7eadb0def4_7 = value_7
        value_9 = local_t2p_l89_8ab40717a2_5
        value_10 = local_t2p_l88_53a4f681e3_3
        local_t2p_l91_73f9084c56_10 = value_10
        value_12 = local_t2p_l91_73f9084c56_10
        value_13 = "startsWith"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l92_887e886a3b_15 = value_15
        value_17 = local_t2p_l91_73f9084c56_10
        value_18 = local_t2p_l92_887e886a3b_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l93_bae8f70828_19 = value_19
        value_21 = local_t2p_l93_bae8f70828_19
        value_22 = local_t2p_l91_73f9084c56_10
        value_23 = local_t2p_l92_887e886a3b_15
        value_24 = "^"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l94_457d2acd90_27 = _Cell(value_27)
        value_29 = local_t2p_l94_457d2acd90_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_30, True)
        value_32 = value_31
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_35 = 1.0
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
            value_34 = value_36
        else:
            value_37 = 0.0
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
            value_34 = value_38
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_34, True)
        value_40 = local_t2p_l90_7eadb0def4_7
        value_41 = local_t2p_l88_53a4f681e3_3
        local_t2p_l95_83189293b8_41 = value_41
        value_43 = local_t2p_l95_83189293b8_41
        value_44 = "endsWith"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l96_15cb31a92e_46 = value_46
        value_48 = local_t2p_l95_83189293b8_41
        value_49 = local_t2p_l96_15cb31a92e_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l97_710aa6b62f_50 = value_50
        value_52 = local_t2p_l97_710aa6b62f_50
        value_53 = local_t2p_l95_83189293b8_41
        value_54 = local_t2p_l96_15cb31a92e_46
        value_55 = "$"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l98_fb80d8a83a_58 = _Cell(value_58)
        value_60 = local_t2p_l98_fb80d8a83a_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_61, True)
        value_63 = value_62
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_66 = local_t2p_l88_53a4f681e3_3
            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "length", True)
            value_68 = 1.0
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_67, value_69, True)
            value_65 = value_70
        else:
            value_71 = local_t2p_l88_53a4f681e3_3
            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "length", True)
            value_65 = value_72
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_65, True)
        value_74 = local_t2p_l88_53a4f681e3_3
        local_t2p_l99_92f082e013_74 = value_74
        value_76 = local_t2p_l99_92f082e013_74
        value_77 = "slice"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_78, True)
        local_t2p_l100_b145b592de_79 = value_79
        value_81 = local_t2p_l99_92f082e013_74
        value_82 = local_t2p_l100_b145b592de_79
        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_82, True)
        local_t2p_l101_11840e347f_83 = value_83
        value_85 = local_t2p_l101_11840e347f_83
        value_86 = local_t2p_l99_92f082e013_74
        value_87 = local_t2p_l100_b145b592de_79
        value_88 = local_t2p_l89_8ab40717a2_5
        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88, True)
        value_90 = _Cell(value_89)
        value_91 = local_t2p_l90_7eadb0def4_7
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
        value_93 = _Cell(value_92)
        value_94 = _Vector([value_90, value_93], 2)
        local_t2p_l102_cfdbf1cea5_94 = _Cell(value_94)
        value_96 = local_t2p_l102_cfdbf1cea5_94
        value_97 = value_96
        value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_85, value_86, value_87, value_97, True)
        value_99 = value_98
        return value_99
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_100
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_673534484a = False
def fn____npm_cache_packages_e149b34141797f1bdf_673534484a(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, local_t2p_l159_6525af1b89_4, local_t2p_l160_dba3228c45_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_673534484a"
    if not _by_value:
        local_t2p_l158_d72a5b5a82_3 = local_t2p_l158_d72a5b5a82_3._value if not local_t2p_l158_d72a5b5a82_3._state else local_t2p_l158_d72a5b5a82_3.get()
        local_t2p_l159_6525af1b89_4 = local_t2p_l159_6525af1b89_4._value if not local_t2p_l159_6525af1b89_4._state else local_t2p_l159_6525af1b89_4.get()
        local_t2p_l160_dba3228c45_5 = local_t2p_l160_dba3228c45_5._value if not local_t2p_l160_dba3228c45_5._state else local_t2p_l160_dba3228c45_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_673534484a, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_673534484a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_673534484a = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l161_56399994a4_7 = value_7
        value_9 = local_t2p_l161_56399994a4_7
        value_10 = "defineProperty"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l162_8080691cd2_12 = value_12
        value_14 = local_t2p_l161_56399994a4_7
        value_15 = local_t2p_l162_8080691cd2_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l163_2b47db7f96_16 = value_16
        value_18 = local_t2p_l163_2b47db7f96_16
        value_19 = local_t2p_l161_56399994a4_7
        value_20 = local_t2p_l162_8080691cd2_12
        value_21 = local_t2p_l158_d72a5b5a82_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l159_6525af1b89_4
        value_24 = _Cell(value_23)
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l164_eedf7b2887_25 = value_25
        value_27 = local_t2p_l164_eedf7b2887_25
        value_28 = local_t2p_l160_dba3228c45_5
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "value", value_28, True)
        value_30 = local_t2p_l164_eedf7b2887_25
        value_31 = True
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "writable", value_32, True)
        value_34 = local_t2p_l164_eedf7b2887_25
        value_35 = True
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "enumerable", value_36, True)
        value_38 = local_t2p_l164_eedf7b2887_25
        value_39 = True
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_38, "configurable", value_40, True)
        value_42 = local_t2p_l164_eedf7b2887_25
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_22, value_24, value_44], 3)
        local_t2p_l165_e9f40e69ab_45 = _Cell(value_45)
        value_47 = local_t2p_l165_e9f40e69ab_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_48, True)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_645f9c97a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_645f9c97a5(state, local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1, local_t2p_l168_b0cb593167_2, local_t2p_l169_cfb1510321_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_645f9c97a5"
    if not _by_value:
        local_t2p_l169_cfb1510321_3 = local_t2p_l169_cfb1510321_3._value if not local_t2p_l169_cfb1510321_3._state else local_t2p_l169_cfb1510321_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_645f9c97a5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_645f9c97a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_645f9c97a5 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
        local_t2p_l170_ee05324780_5 = value_5
        value_7 = local_t2p_l170_ee05324780_5
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l171_a234491217_8 = value_8
        value_10 = local_t2p_l171_a234491217_8
        value_11 = "getOwnPropertyDescriptor"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l172_329f1406cf_13 = value_13
        value_15 = local_t2p_l171_a234491217_8
        value_16 = local_t2p_l172_329f1406cf_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l173_06567c6827_17 = value_17
        value_19 = local_t2p_l173_06567c6827_17
        value_20 = local_t2p_l171_a234491217_8
        value_21 = local_t2p_l172_329f1406cf_13
        value_22 = local_t2p_l169_cfb1510321_3
        value_23 = _Cell(value_22)
        value_24 = "shape"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_23, value_26], 2)
        local_t2p_l174_40543aba3e_27 = _Cell(value_27)
        value_29 = local_t2p_l174_40543aba3e_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_30, True)
        value_32 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_32, True)
        value_34 = local_t2p_l170_ee05324780_5
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        local_t2p_l175_9a4619eb6b_35 = value_35
        value_37 = local_t2p_l175_9a4619eb6b_35
        value_38 = value_37.tag
        value_39 = value_38 == 0
        value_40 = value_39
        if not value_39:
            value_41 = local_t2p_l175_9a4619eb6b_35
            value_42 = value_41.tag
            value_43 = value_42 == 1
            value_40 = value_43
        if value_40:
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_44 = value_45
        else:
            value_46 = local_t2p_l175_9a4619eb6b_35
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "get", True)
            value_44 = value_47
        value_48 = value_44
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
        if value_49:
            value_51 = local_t2p_l170_ee05324780_5
            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "get", True)
            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "raw", True)
            value_50 = value_54
        else:
            value_55 = local_t2p_l170_ee05324780_5
            value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
            local_t2p_l176_e12fe5541c_56 = value_56
            value_58 = local_t2p_l176_e12fe5541c_56
            value_59 = value_58.tag
            value_60 = value_59 == 0
            value_61 = value_60
            if not value_60:
                value_62 = local_t2p_l176_e12fe5541c_56
                value_63 = value_62.tag
                value_64 = value_63 == 1
                value_61 = value_64
            if value_61:
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_65 = value_66
            else:
                value_67 = local_t2p_l176_e12fe5541c_56
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "value", True)
                value_65 = value_68
            value_69 = value_65
            value_50 = value_69
        return value_50
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_70ad18c86f = False
def fn____npm_cache_packages_e149b34141797f1bdf_70ad18c86f(state, local_t2p_l272_de3e04135b_0, local_t2p_l273_599ca134c8_1, local_t2p_l274_814c01004e_2, local_t2p_l275_13f950b6f8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_70ad18c86f"
    if not _by_value:
        local_t2p_l275_13f950b6f8_3 = local_t2p_l275_13f950b6f8_3._value if not local_t2p_l275_13f950b6f8_3._state else local_t2p_l275_13f950b6f8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_70ad18c86f, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_70ad18c86f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_70ad18c86f = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6525", "mergeDefs", 0.0, "function mergeDefs(...defs) {\n    const mergedDescriptors = {};\n    for (const def of defs) {\n        const descriptors = Object.getOwnPropertyDescriptors(def);\n        Object.assign(mergedDescriptors, descriptors);\n    }\n    return Object.defineProperties({}, mergedDescriptors);\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l275_13f950b6f8_3
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "_zod", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "def", True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l276_55f02fefb6_13 = _Cell(value_13)
        value_15 = local_t2p_l276_55f02fefb6_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_16, "mergeDefs", True, True)
        return value_17
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_47daa492c9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_47daa492c9(state, local_t2p_l453_89415d9cf4_0, local_t2p_l454_5c168e2a85_1, local_t2p_l455_0676711305_2, local_t2p_l456_b9221b7e47_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_47daa492c9"
    if not _by_value:
        local_t2p_l456_b9221b7e47_3 = local_t2p_l456_b9221b7e47_3._value if not local_t2p_l456_b9221b7e47_3._state else local_t2p_l456_b9221b7e47_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_47daa492c9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_47daa492c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_47daa492c9 = True
    try:
        value_5 = local_t2p_l456_b9221b7e47_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "bigint"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = local_t2p_l456_b9221b7e47_3
            local_t2p_l457_5c93c63624_15 = value_15
            value_17 = local_t2p_l457_5c93c63624_15
            value_18 = "toString"
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
            local_t2p_l458_738c2d6f83_20 = value_20
            value_22 = local_t2p_l457_5c93c63624_15
            value_23 = local_t2p_l458_738c2d6f83_20
            value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
            local_t2p_l459_f025a8fe43_24 = value_24
            value_26 = local_t2p_l459_f025a8fe43_24
            value_27 = local_t2p_l457_5c93c63624_15
            value_28 = local_t2p_l458_738c2d6f83_20
            value_29 = _Vector([], 0)
            local_t2p_l460_9b507ad7c4_29 = _Cell(value_29)
            value_31 = local_t2p_l460_9b507ad7c4_29
            value_32 = value_31
            value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_32, True)
            value_34 = value_33
            value_35 = "n"
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_34, value_36, True)
            return value_37
        else:
            pass
        value_38 = local_t2p_l456_b9221b7e47_3
        value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_38, True)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = "string"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_41, value_43, True)
        value_45 = value_44
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_48 = "\""
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
            value_50 = local_t2p_l456_b9221b7e47_3
            value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_50, True)
            value_52 = "\""
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_51, value_53, True)
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_49, value_54, True)
            return value_55
        else:
            pass
        value_56 = ""
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = local_t2p_l456_b9221b7e47_3
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_58, True)
        value_60 = ""
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_59, value_61, True)
        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_57, value_62, True)
        return value_63
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d6b1b963e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d6b1b963e1(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d6b1b963e1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6b1b963e1, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6b1b963e1:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6b1b963e1 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c107755e69 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c107755e69(state, local_t2p_l1212_1a9f128058_0, local_t2p_l1213_2ffbcadcdd_1, local_t2p_l1214_d0c12f42cc_2, local_t2p_l1215_3a5ab4ce02_3, local_t2p_l1216_857f50a0c3_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c107755e69"
    if not _by_value:
        local_t2p_l1212_1a9f128058_0 = local_t2p_l1212_1a9f128058_0._value if not local_t2p_l1212_1a9f128058_0._state else local_t2p_l1212_1a9f128058_0.get()
        local_t2p_l1216_857f50a0c3_4 = local_t2p_l1216_857f50a0c3_4._value if not local_t2p_l1216_857f50a0c3_4._state else local_t2p_l1216_857f50a0c3_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c107755e69, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c107755e69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c107755e69 = True
    try:
        value_6 = local_t2p_l1216_857f50a0c3_4
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_6, True)
        local_t2p_l1217_1b81d688bf_7 = value_7
        local_t2p_l1218_4fbac1cb27_8 = _Cell(None, False)
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l1217_1b81d688bf_7
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_12, 0.0, True)
                local_t2p_l1218_4fbac1cb27_8._value = value_13
                local_t2p_l1218_4fbac1cb27_8._state = 0
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1219_c8cb06d6da_13 = _Cell(value_11.value)
                    value_15 = None
                    try:
                        try:
                            def value_17():
                                nonlocal local_t2p_l1212_1a9f128058_0, local_t2p_l1216_857f50a0c3_4
                                value_18 = None
                                try:
                                    try:
                                        value_20 = local_t2p_l1217_1b81d688bf_7
                                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_20, True)
                                    except _Thrown as value_19:
                                        if value_19.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1220_2a7be5cfb2_21 = _Cell(value_19.value)
                                        else:
                                            raise
                                except BaseException as value_19:
                                    value_18 = value_19
                                if not isinstance(value_18, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_18):
                                            pass
                                    except BaseException as value_19:
                                        value_18 = value_19
                                if value_18 is not None:
                                    raise value_18
                            value_17()
                        except _Thrown as value_16:
                            if value_16.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1221_e72ebc42ad_22 = _Cell(value_16.value)
                            else:
                                raise
                    except BaseException as value_16:
                        value_15 = value_16
                    if not isinstance(value_15, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_15):
                                pass
                        except BaseException as value_16:
                            value_15 = value_16
                    if value_15 is not None:
                        raise value_15
                    value_24 = local_t2p_l1219_c8cb06d6da_13._value if not local_t2p_l1219_c8cb06d6da_13._state else local_t2p_l1219_c8cb06d6da_13.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_24, True)
                else:
                    raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    pass
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        value_25 = local_t2p_l1218_4fbac1cb27_8._value if not local_t2p_l1218_4fbac1cb27_8._state else local_t2p_l1218_4fbac1cb27_8.get()
        value_26 = value_25
        local_t2p_l1222_94c6521933_26 = value_26
        local_t2p_l1223_4ef665522d_27 = _Cell(None, False)
        value_29 = None
        try:
            try:
                value_31 = local_t2p_l1217_1b81d688bf_7
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_31, 1.0, True)
                local_t2p_l1223_4ef665522d_27._value = value_32
                local_t2p_l1223_4ef665522d_27._state = 0
            except _Thrown as value_30:
                if value_30.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1224_64b0c2da61_32 = _Cell(value_30.value)
                    value_34 = None
                    try:
                        try:
                            def value_36():
                                nonlocal local_t2p_l1212_1a9f128058_0, local_t2p_l1216_857f50a0c3_4
                                value_37 = None
                                try:
                                    try:
                                        value_39 = local_t2p_l1217_1b81d688bf_7
                                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_39, True)
                                    except _Thrown as value_38:
                                        if value_38.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1225_5f46dc2204_40 = _Cell(value_38.value)
                                        else:
                                            raise
                                except BaseException as value_38:
                                    value_37 = value_38
                                if not isinstance(value_37, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_37):
                                            pass
                                    except BaseException as value_38:
                                        value_37 = value_38
                                if value_37 is not None:
                                    raise value_37
                            value_36()
                        except _Thrown as value_35:
                            if value_35.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1226_e7e65226d2_41 = _Cell(value_35.value)
                            else:
                                raise
                    except BaseException as value_35:
                        value_34 = value_35
                    if not isinstance(value_34, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_34):
                                pass
                        except BaseException as value_35:
                            value_34 = value_35
                    if value_34 is not None:
                        raise value_34
                    value_43 = local_t2p_l1224_64b0c2da61_32._value if not local_t2p_l1224_64b0c2da61_32._state else local_t2p_l1224_64b0c2da61_32.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_43, True)
                else:
                    raise
        except BaseException as value_30:
            value_29 = value_30
        if not isinstance(value_29, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_29):
                    pass
            except BaseException as value_30:
                value_29 = value_30
        if value_29 is not None:
            raise value_29
        value_44 = local_t2p_l1223_4ef665522d_27._value if not local_t2p_l1223_4ef665522d_27._state else local_t2p_l1223_4ef665522d_27.get()
        value_45 = value_44
        local_t2p_l1227_ef2c531b43_45 = value_45
        value_47 = local_t2p_l1217_1b81d688bf_7
        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_47, 2.0, True)
        value_49 = local_t2p_l1212_1a9f128058_0
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        local_t2p_l1228_8a8582b8d4_50 = value_50
        value_52 = local_t2p_l1228_8a8582b8d4_50
        value_53 = "indexOf"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_52, value_54, True)
        local_t2p_l1229_d26f282504_55 = value_55
        value_57 = local_t2p_l1228_8a8582b8d4_50
        value_58 = local_t2p_l1229_d26f282504_55
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_57, value_58, True)
        local_t2p_l1230_61b738fa33_59 = value_59
        value_61 = local_t2p_l1230_61b738fa33_59
        value_62 = local_t2p_l1228_8a8582b8d4_50
        value_63 = local_t2p_l1229_d26f282504_55
        value_64 = local_t2p_l1222_94c6521933_26
        value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_64, True)
        value_66 = value_65
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_66,))
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_68], 1)
        local_t2p_l1231_ab187d4a51_69 = _Cell(value_69)
        value_71 = local_t2p_l1231_ab187d4a51_69
        value_72 = value_71
        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_61, value_62, value_63, value_72, True)
        value_74 = value_73
        value_75 = 1.0
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
        value_77 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_76, True)
        value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_74, value_77, True)
        value_79 = value_78
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
        raise _Return(value_80)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, local_t2p_l1352_e7558644dc_0, local_t2p_l1353_bd557e7b70_1, local_t2p_l1354_a2d2b0bb8e_2, local_t2p_l1355_cc238665f7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295"
    if not _by_value:
        local_t2p_l1352_e7558644dc_0 = local_t2p_l1352_e7558644dc_0._value if not local_t2p_l1352_e7558644dc_0._state else local_t2p_l1352_e7558644dc_0.get()
        local_t2p_l1353_bd557e7b70_1 = local_t2p_l1353_bd557e7b70_1._value if not local_t2p_l1353_bd557e7b70_1._state else local_t2p_l1353_bd557e7b70_1.get()
        local_t2p_l1355_cc238665f7_3 = local_t2p_l1355_cc238665f7_3._value if not local_t2p_l1355_cc238665f7_3._state else local_t2p_l1355_cc238665f7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, unit_51fda80c043a, unit_71a4a3d5067f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295 = True
    try:
        value_5 = local_t2p_l1353_bd557e7b70_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1355_cc238665f7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1352_e7558644dc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1355_cc238665f7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_5be0dda41a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, local_t2p_l1390_68d6b882e2_0, local_t2p_l1391_81777cf70c_1, local_t2p_l1392_2607ed0ebc_2, local_t2p_l1393_f40d76a80a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007"
    if not _by_value:
        local_t2p_l1390_68d6b882e2_0 = local_t2p_l1390_68d6b882e2_0._value if not local_t2p_l1390_68d6b882e2_0._state else local_t2p_l1390_68d6b882e2_0.get()
        local_t2p_l1391_81777cf70c_1 = local_t2p_l1391_81777cf70c_1._value if not local_t2p_l1391_81777cf70c_1._state else local_t2p_l1391_81777cf70c_1.get()
        local_t2p_l1393_f40d76a80a_3 = local_t2p_l1393_f40d76a80a_3._value if not local_t2p_l1393_f40d76a80a_3._state else local_t2p_l1393_f40d76a80a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, unit_51fda80c043a, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007 = True
    try:
        value_5 = local_t2p_l1391_81777cf70c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1393_f40d76a80a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1390_68d6b882e2_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1393_f40d76a80a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_11, 0.0, True)
        value_13 = unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_7ae77a790b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a = False
def fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a(state, local_t2p_l1440_c582685831_0, local_t2p_l1441_1104785d51_1, local_t2p_l1442_929abd217e_2, local_t2p_l1443_15e02f24ea_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a"
    if not _by_value:
        local_t2p_l1440_c582685831_0 = local_t2p_l1440_c582685831_0._value if not local_t2p_l1440_c582685831_0._state else local_t2p_l1440_c582685831_0.get()
        local_t2p_l1441_1104785d51_1 = local_t2p_l1441_1104785d51_1._value if not local_t2p_l1441_1104785d51_1._state else local_t2p_l1441_1104785d51_1.get()
        local_t2p_l1443_15e02f24ea_3 = local_t2p_l1443_15e02f24ea_3._value if not local_t2p_l1443_15e02f24ea_3._state else local_t2p_l1443_15e02f24ea_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a, unit_51fda80c043a, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a = True
    try:
        value_5 = local_t2p_l1441_1104785d51_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1443_15e02f24ea_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1440_c582685831_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1443_15e02f24ea_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_6e74cca7c8(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552(state, local_t2p_l1691_5103abea50_0, local_t2p_l1692_eda90cdc6e_1, local_t2p_l1693_155f42afa1_2, local_t2p_l1694_652d4f0a7a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552"
    if not _by_value:
        local_t2p_l1691_5103abea50_0 = local_t2p_l1691_5103abea50_0._value if not local_t2p_l1691_5103abea50_0._state else local_t2p_l1691_5103abea50_0.get()
        local_t2p_l1692_eda90cdc6e_1 = local_t2p_l1692_eda90cdc6e_1._value if not local_t2p_l1692_eda90cdc6e_1._state else local_t2p_l1692_eda90cdc6e_1.get()
        local_t2p_l1694_652d4f0a7a_3 = local_t2p_l1694_652d4f0a7a_3._value if not local_t2p_l1694_652d4f0a7a_3._state else local_t2p_l1694_652d4f0a7a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552, unit_46f88973b4bb, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552 = True
    try:
        value_5 = local_t2p_l1692_eda90cdc6e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1694_652d4f0a7a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1691_5103abea50_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1694_652d4f0a7a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1694_652d4f0a7a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_857b062dc1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_857b062dc1(state, local_t2p_l1731_c24e0893ea_0, local_t2p_l1732_87c7f8248c_1, local_t2p_l1733_9f592727ef_2, local_t2p_l1734_7752b93034_3, local_t2p_l1735_548abfbf50_4, local_t2p_l1736_d5257b47c1_5, local_t2p_l1737_c8d83a8490_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_857b062dc1"
    if not _by_value:
        local_t2p_l1731_c24e0893ea_0 = local_t2p_l1731_c24e0893ea_0._value if not local_t2p_l1731_c24e0893ea_0._state else local_t2p_l1731_c24e0893ea_0.get()
        local_t2p_l1732_87c7f8248c_1 = local_t2p_l1732_87c7f8248c_1._value if not local_t2p_l1732_87c7f8248c_1._state else local_t2p_l1732_87c7f8248c_1.get()
        local_t2p_l1736_d5257b47c1_5 = local_t2p_l1736_d5257b47c1_5._value if not local_t2p_l1736_d5257b47c1_5._state else local_t2p_l1736_d5257b47c1_5.get()
        local_t2p_l1737_c8d83a8490_6 = local_t2p_l1737_c8d83a8490_6._value if not local_t2p_l1737_c8d83a8490_6._state else local_t2p_l1737_c8d83a8490_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_857b062dc1, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_857b062dc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_857b062dc1 = True
    try:
        value_8 = local_t2p_l1732_87c7f8248c_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        local_t2p_l1738_b927b68822_9 = value_9
        value_11 = local_t2p_l1738_b927b68822_9
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = local_t2p_l1732_87c7f8248c_1
            value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
            local_t2p_l1739_18e2cbe73b_15 = value_15
            value_17 = local_t2p_l1739_18e2cbe73b_15
            value_18 = "has"
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
            local_t2p_l1740_c799d710c8_20 = value_20
            value_22 = local_t2p_l1739_18e2cbe73b_15
            value_23 = local_t2p_l1740_c799d710c8_20
            value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
            local_t2p_l1741_52cb2ec999_24 = value_24
            value_26 = local_t2p_l1741_52cb2ec999_24
            value_27 = local_t2p_l1739_18e2cbe73b_15
            value_28 = local_t2p_l1740_c799d710c8_20
            value_29 = local_t2p_l1737_c8d83a8490_6
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_30], 1)
            local_t2p_l1742_86d2310fff_31 = _Cell(value_31)
            value_33 = local_t2p_l1742_86d2310fff_31
            value_34 = value_33
            value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
            value_36 = value_35
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
            value_38 = not (value_37)
            value_39 = value_38
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
            value_13 = value_40
        else:
            value_41 = local_t2p_l1738_b927b68822_9
            value_13 = value_41
        value_42 = value_13
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        if value_43:
            value_45 = local_t2p_l1736_d5257b47c1_5
            value_44 = value_45
        else:
            value_46 = local_t2p_l1731_c24e0893ea_0
            value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1743_be3afb5a83_47 = value_47
            value_49 = local_t2p_l1743_be3afb5a83_47
            value_50 = "optional"
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
            value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_49, "type", value_51, True)
            value_53 = local_t2p_l1743_be3afb5a83_47
            value_54 = local_t2p_l1736_d5257b47c1_5
            value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, "innerType", value_54, True)
            value_56 = local_t2p_l1743_be3afb5a83_47
            value_57 = value_56
            value_58 = _Cell(value_57)
            value_59 = _Vector([value_58], 1)
            local_t2p_l1744_8831f91762_59 = _Cell(value_59)
            value_61 = local_t2p_l1744_8831f91762_59
            value_62 = value_61
            value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_46, value_62, True)
            value_44 = value_63
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_214b210b10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_214b210b10(state, local_t2p_l1765_66a86edfd2_0, local_t2p_l1766_b803a03842_1, local_t2p_l1767_da81caf929_2, local_t2p_l1768_42c9df9c34_3, local_t2p_l1769_49d1eccc2f_4, local_t2p_l1770_1bbe12fe52_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_214b210b10"
    if not _by_value:
        local_t2p_l1765_66a86edfd2_0 = local_t2p_l1765_66a86edfd2_0._value if not local_t2p_l1765_66a86edfd2_0._state else local_t2p_l1765_66a86edfd2_0.get()
        local_t2p_l1766_b803a03842_1 = local_t2p_l1766_b803a03842_1._value if not local_t2p_l1766_b803a03842_1._state else local_t2p_l1766_b803a03842_1.get()
        local_t2p_l1767_da81caf929_2 = local_t2p_l1767_da81caf929_2._value if not local_t2p_l1767_da81caf929_2._state else local_t2p_l1767_da81caf929_2.get()
        local_t2p_l1768_42c9df9c34_3 = local_t2p_l1768_42c9df9c34_3._value if not local_t2p_l1768_42c9df9c34_3._state else local_t2p_l1768_42c9df9c34_3.get()
        local_t2p_l1770_1bbe12fe52_5 = local_t2p_l1770_1bbe12fe52_5._value if not local_t2p_l1770_1bbe12fe52_5._state else local_t2p_l1770_1bbe12fe52_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_214b210b10, unit_46f88973b4bb, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_214b210b10:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_214b210b10 = True
    try:
        value_7 = local_t2p_l1765_66a86edfd2_0
        value_8 = local_t2p_l1766_b803a03842_1
        value_9 = local_t2p_l1770_1bbe12fe52_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1767_da81caf929_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1768_42c9df9c34_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1770_1bbe12fe52_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1770_1bbe12fe52_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83a026f2af = False
def fn____npm_cache_packages_e149b34141797f1bdf_83a026f2af(state, local_t2p_l1823_5641d3b67c_0, local_t2p_l1824_952d32cf88_1, local_t2p_l1825_e924b29b3d_2, local_t2p_l1826_6cd1953177_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83a026f2af"
    if not _by_value:
        local_t2p_l1826_6cd1953177_3 = local_t2p_l1826_6cd1953177_3._value if not local_t2p_l1826_6cd1953177_3._state else local_t2p_l1826_6cd1953177_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83a026f2af, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83a026f2af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83a026f2af = True
    try:
        value_5 = local_t2p_l1826_6cd1953177_3
        value_6 = 1.0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5cc875ea86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5cc875ea86(state, local_t2p_l1885_76ecdb8310_0, local_t2p_l1886_7ac3c057ab_1, local_t2p_l1887_e8d24eeff2_2, local_t2p_l1888_4a70e2bfc5_3, local_t2p_l1889_15e4a43fb1_4, local_t2p_l1890_ed09ee3299_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5cc875ea86"
    if not _by_value:
        local_t2p_l1885_76ecdb8310_0 = local_t2p_l1885_76ecdb8310_0._value if not local_t2p_l1885_76ecdb8310_0._state else local_t2p_l1885_76ecdb8310_0.get()
        local_t2p_l1889_15e4a43fb1_4 = local_t2p_l1889_15e4a43fb1_4._value if not local_t2p_l1889_15e4a43fb1_4._state else local_t2p_l1889_15e4a43fb1_4.get()
        local_t2p_l1890_ed09ee3299_5 = local_t2p_l1890_ed09ee3299_5._value if not local_t2p_l1890_ed09ee3299_5._state else local_t2p_l1890_ed09ee3299_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cc875ea86, unit_72f18560c671, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cc875ea86:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cc875ea86 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:28206", "own", 3.0, "function own(inst, key, value, enumerable = true) {\n    Object.defineProperty(inst, key, { configurable: true, writable: true, enumerable, value });\n    return value;\n}", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1889_15e4a43fb1_4
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1885_76ecdb8310_0
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1890_ed09ee3299_5
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_12, value_15, value_17], 3)
        local_t2p_l1891_a5f4bf42ff_18 = _Cell(value_18)
        value_20 = local_t2p_l1891_a5f4bf42ff_18
        value_21 = value_20
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_21, "own", True, True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4(state, local_t2p_l2025_8c86e5e9eb_0, local_t2p_l2026_c3ce8ca4e1_1, local_t2p_l2027_7b6740b37e_2, local_t2p_l2028_c3e23506d4_3, local_t2p_l2029_00806345f5_4, local_t2p_l2030_58e210c312_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4"
    if not _by_value:
        local_t2p_l2025_8c86e5e9eb_0 = local_t2p_l2025_8c86e5e9eb_0._value if not local_t2p_l2025_8c86e5e9eb_0._state else local_t2p_l2025_8c86e5e9eb_0.get()
        local_t2p_l2026_c3ce8ca4e1_1 = local_t2p_l2026_c3ce8ca4e1_1._value if not local_t2p_l2026_c3ce8ca4e1_1._state else local_t2p_l2026_c3ce8ca4e1_1.get()
        local_t2p_l2027_7b6740b37e_2 = local_t2p_l2027_7b6740b37e_2._value if not local_t2p_l2027_7b6740b37e_2._state else local_t2p_l2027_7b6740b37e_2.get()
        local_t2p_l2028_c3e23506d4_3 = local_t2p_l2028_c3e23506d4_3._value if not local_t2p_l2028_c3e23506d4_3._state else local_t2p_l2028_c3e23506d4_3.get()
        local_t2p_l2029_00806345f5_4 = local_t2p_l2029_00806345f5_4._value if not local_t2p_l2029_00806345f5_4._state else local_t2p_l2029_00806345f5_4.get()
        local_t2p_l2030_58e210c312_5 = local_t2p_l2030_58e210c312_5._value if not local_t2p_l2030_58e210c312_5._state else local_t2p_l2030_58e210c312_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4, unit_51fda80c043a, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4 = True
    try:
        value_7 = local_t2p_l2025_8c86e5e9eb_0
        value_8 = local_t2p_l2026_c3ce8ca4e1_1
        value_9 = local_t2p_l2030_58e210c312_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2027_7b6740b37e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2028_c3e23506d4_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2029_00806345f5_4
        value_16 = local_t2p_l2030_58e210c312_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_fa9003aa66(state, value_7, value_8, value_10, value_12, value_14, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62(state, local_t2p_l2072_1a51a01082_0, local_t2p_l2073_d9ae32f1cd_1, local_t2p_l2074_aa09c032c7_2, local_t2p_l2075_a1551d4a7a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62"
    if not _by_value:
        local_t2p_l2072_1a51a01082_0 = local_t2p_l2072_1a51a01082_0._value if not local_t2p_l2072_1a51a01082_0._state else local_t2p_l2072_1a51a01082_0.get()
        local_t2p_l2073_d9ae32f1cd_1 = local_t2p_l2073_d9ae32f1cd_1._value if not local_t2p_l2073_d9ae32f1cd_1._state else local_t2p_l2073_d9ae32f1cd_1.get()
        local_t2p_l2075_a1551d4a7a_3 = local_t2p_l2075_a1551d4a7a_3._value if not local_t2p_l2075_a1551d4a7a_3._state else local_t2p_l2075_a1551d4a7a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62, unit_46f88973b4bb, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62 = True
    try:
        value_5 = local_t2p_l2073_d9ae32f1cd_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2075_a1551d4a7a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2072_1a51a01082_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2075_a1551d4a7a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2075_a1551d4a7a_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_5029be4469(state, value_6, value_8, value_10, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a0b623e98 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a0b623e98(state, local_t2p_l2096_4af9f99203_0, local_t2p_l2097_bcef4ff140_1, local_t2p_l2098_c450038df6_2, local_t2p_l2099_6c4d28240f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a0b623e98"
    if not _by_value:
        local_t2p_l2096_4af9f99203_0 = local_t2p_l2096_4af9f99203_0._value if not local_t2p_l2096_4af9f99203_0._state else local_t2p_l2096_4af9f99203_0.get()
        local_t2p_l2097_bcef4ff140_1 = local_t2p_l2097_bcef4ff140_1._value if not local_t2p_l2097_bcef4ff140_1._state else local_t2p_l2097_bcef4ff140_1.get()
        local_t2p_l2099_6c4d28240f_3 = local_t2p_l2099_6c4d28240f_3._value if not local_t2p_l2099_6c4d28240f_3._state else local_t2p_l2099_6c4d28240f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a0b623e98, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a0b623e98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a0b623e98 = True
    try:
        value_5 = local_t2p_l2097_bcef4ff140_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2099_6c4d28240f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2096_4af9f99203_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2099_6c4d28240f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_70ad18c86f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c8f9c9bbeb = False
def fn____npm_cache_packages_e149b34141797f1bdf_c8f9c9bbeb(state, local_t2p_l2128_b9cd7f34da_0, local_t2p_l2129_037c0c526d_1, local_t2p_l2130_58ab0aff0d_2, local_t2p_l2131_81d0144348_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8f9c9bbeb"
    if not _by_value:
        local_t2p_l2128_b9cd7f34da_0 = local_t2p_l2128_b9cd7f34da_0._value if not local_t2p_l2128_b9cd7f34da_0._state else local_t2p_l2128_b9cd7f34da_0.get()
        local_t2p_l2129_037c0c526d_1 = local_t2p_l2129_037c0c526d_1._value if not local_t2p_l2129_037c0c526d_1._state else local_t2p_l2129_037c0c526d_1.get()
        local_t2p_l2131_81d0144348_3 = local_t2p_l2131_81d0144348_3._value if not local_t2p_l2131_81d0144348_3._state else local_t2p_l2131_81d0144348_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8f9c9bbeb, unit_51fda80c043a, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8f9c9bbeb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8f9c9bbeb = True
    try:
        value_5 = local_t2p_l2129_037c0c526d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2131_81d0144348_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2128_b9cd7f34da_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2131_81d0144348_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_3f0d3d0dd4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b078848d4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b078848d4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b078848d4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b078848d4, unit_377699ecef4b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b078848d4:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b078848d4 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_74ea996169(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_74ea996169, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_74ea996169), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:15945", "extend", 2.0, "function extend(schema, shape) {\n    if (!isPlainObject(shape)) {\n        throw new Error(\"Invalid input to extend: expected a plain object\");\n    }\n    const checks = schema._zod.def.checks;\n    const hasChecks = checks && checks.length > 0;\n    if (hasChecks) {\n        // Only throw if new shape overlaps with existing shape. Use getOwnPropertyDescriptor to check key existence without accessing values\n        const existingShape = sourceShape(schema);\n        for (const key of Reflect.ownKeys(shape)) {\n            if (Object.getOwnPropertyDescriptor(existingShape, key) !== undefined) {\n                throw new Error(\"Cannot overwrite keys on object schemas containing refinements. Use `.safeExtend()` instead.\");\n            }\n        }\n    }\n    return clone(schema, mergeDefs(schema._zod.def, { shape: extended(schema, shape) }));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7(state, local_t2p_l2168_ed4a0afd03_0, local_t2p_l2169_c902aa9eac_1, local_t2p_l2170_7df8a7419c_2, local_t2p_l2171_ce8cce2c40_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7"
    if not _by_value:
        local_t2p_l2168_ed4a0afd03_0 = local_t2p_l2168_ed4a0afd03_0._value if not local_t2p_l2168_ed4a0afd03_0._state else local_t2p_l2168_ed4a0afd03_0.get()
        local_t2p_l2169_c902aa9eac_1 = local_t2p_l2169_c902aa9eac_1._value if not local_t2p_l2169_c902aa9eac_1._state else local_t2p_l2169_c902aa9eac_1.get()
        local_t2p_l2171_ce8cce2c40_3 = local_t2p_l2171_ce8cce2c40_3._value if not local_t2p_l2171_ce8cce2c40_3._state else local_t2p_l2171_ce8cce2c40_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7, unit_51fda80c043a, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7 = True
    try:
        value_5 = local_t2p_l2169_c902aa9eac_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2171_ce8cce2c40_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2168_ed4a0afd03_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2171_ce8cce2c40_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2171_ce8cce2c40_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2171_ce8cce2c40_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_41fc799e58(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c2aa49f7ca = False
def fn____npm_cache_packages_e149b34141797f1bdf_c2aa49f7ca(state, local_t2p_l2196_3c6419624f_0, local_t2p_l2197_874d0bf6f4_1, local_t2p_l2198_0cc618c779_2, local_t2p_l2199_cf8cf7ed6a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c2aa49f7ca"
    if not _by_value:
        local_t2p_l2196_3c6419624f_0 = local_t2p_l2196_3c6419624f_0._value if not local_t2p_l2196_3c6419624f_0._state else local_t2p_l2196_3c6419624f_0.get()
        local_t2p_l2197_874d0bf6f4_1 = local_t2p_l2197_874d0bf6f4_1._value if not local_t2p_l2197_874d0bf6f4_1._state else local_t2p_l2197_874d0bf6f4_1.get()
        local_t2p_l2199_cf8cf7ed6a_3 = local_t2p_l2199_cf8cf7ed6a_3._value if not local_t2p_l2199_cf8cf7ed6a_3._state else local_t2p_l2199_cf8cf7ed6a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2aa49f7ca, unit_4412a4f85fff, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2aa49f7ca:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2aa49f7ca = True
    try:
        value_5 = local_t2p_l2197_874d0bf6f4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2199_cf8cf7ed6a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2196_3c6419624f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2199_cf8cf7ed6a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_0746544806(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_193fa7e7e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_193fa7e7e1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_193fa7e7e1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_193fa7e7e1, unit_377699ecef4b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_193fa7e7e1:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_193fa7e7e1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_5db1d70c66(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_5db1d70c66, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_5db1d70c66), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:26205", "hexToUint8Array", 1.0, "function hexToUint8Array(hex) {\n    const cleanHex = hex.replace(/^0x/, \"\");\n    if (cleanHex.length % 2 !== 0) {\n        throw new Error(\"Invalid hex string length\");\n    }\n    const bytes = new Uint8Array(cleanHex.length / 2);\n    for (let i = 0; i < cleanHex.length; i += 2) {\n        bytes[i / 2] = Number.parseInt(cleanHex.slice(i, i + 2), 16);\n    }\n    return bytes;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dbe25241af = False
def fn____npm_cache_packages_e149b34141797f1bdf_dbe25241af(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dbe25241af"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dbe25241af, unit_4412a4f85fff, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dbe25241af:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dbe25241af = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_519cff0aa2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_519cff0aa2, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_519cff0aa2), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:30893", "defineLazyInternal", 3.0, "function defineLazyInternal(inst, key, compute) {\n    const proto = Object.getPrototypeOf(inst._zod);\n    if (key in proto && installing !== inst._zod) {\n        // A repeat construction: everything is installed already. Cleared here so the reference is not held past the first construction of every type.\n        installing = undefined;\n        return;\n    }\n    installing = inst._zod;\n    Object.defineProperty(proto, key, {\n        configurable: true,\n        get() {\n            // Shadowed before computing so a re-entrant read from a recursive schema resolves to undefined instead of running the getter again.\n            Object.defineProperty(this, key, breaker);\n            const outer = broke;\n            broke = false;\n            try {\n                const value = compute(this);\n                // A result that resolved through a recursion break is recomputed once the graph is complete; everything else memoizes, undefined included.\n                if (broke)\n                    delete this[key];\n                else\n                    Object.defineProperty(this, key, { configurable: true, writable: true, value });\n                broke = broke || outer;\n                return value;\n            }\n            catch (err) {\n                // A compute that threw memoizes nothing, so a later read runs it again and fails the same way. The shadow goes with it, since leaving it installed would answer undefined for every later read.\n                delete this[key];\n                broke = broke || outer;\n                throw err;\n            }\n        },\n        set(value) {\n            Object.defineProperty(this, key, { configurable: true, writable: true, value });\n        },\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4be1e5653e = False
def fn____npm_cache_packages_e149b34141797f1bdf_4be1e5653e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4be1e5653e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4be1e5653e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4be1e5653e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4be1e5653e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "primitiveTypes", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c8c6d8e843 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c8c6d8e843(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8c6d8e843"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8c6d8e843, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8c6d8e843:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8c6d8e843 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "broke", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
