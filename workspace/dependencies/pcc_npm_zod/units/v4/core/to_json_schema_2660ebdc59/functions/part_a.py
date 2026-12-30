# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_3d51562845 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3d51562845(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, local_t2p_l57_b6d032597d_3, local_t2p_l58_6c79e4146d_4, local_t2p_l59_1390630493_5, local_t2p_l60_9f8a8b22eb_6, local_t2p_l61_2f58a2b6a6_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3d51562845"
    if not _by_value:
        local_t2p_l57_b6d032597d_3 = local_t2p_l57_b6d032597d_3._value if not local_t2p_l57_b6d032597d_3._state else local_t2p_l57_b6d032597d_3.get()
        local_t2p_l58_6c79e4146d_4 = local_t2p_l58_6c79e4146d_4._value if not local_t2p_l58_6c79e4146d_4._state else local_t2p_l58_6c79e4146d_4.get()
        local_t2p_l59_1390630493_5 = local_t2p_l59_1390630493_5._value if not local_t2p_l59_1390630493_5._state else local_t2p_l59_1390630493_5.get()
        local_t2p_l60_9f8a8b22eb_6 = local_t2p_l60_9f8a8b22eb_6._value if not local_t2p_l60_9f8a8b22eb_6._state else local_t2p_l60_9f8a8b22eb_6.get()
        local_t2p_l61_2f58a2b6a6_7 = local_t2p_l61_2f58a2b6a6_7._value if not local_t2p_l61_2f58a2b6a6_7._state else local_t2p_l61_2f58a2b6a6_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d51562845, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d51562845:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d51562845 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l62_b3013a9588_9 = value_9
        value_11 = local_t2p_l62_b3013a9588_9
        value_12 = local_t2p_l58_6c79e4146d_4
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "unrepresentable", True)
        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_13, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = "function"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_16, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_24 = local_t2p_l58_6c79e4146d_4
            local_t2p_l63_db453540ac_24 = value_24
            value_26 = local_t2p_l63_db453540ac_24
            value_27 = "unrepresentable"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
            local_t2p_l64_adcd6ff785_29 = value_29
            value_31 = local_t2p_l63_db453540ac_24
            value_32 = local_t2p_l64_adcd6ff785_29
            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
            local_t2p_l65_f9c133897b_33 = value_33
            value_35 = local_t2p_l65_f9c133897b_33
            value_36 = local_t2p_l63_db453540ac_24
            value_37 = local_t2p_l64_adcd6ff785_29
            value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l66_5e235f308e_38 = value_38
            value_40 = local_t2p_l66_5e235f308e_38
            value_41 = local_t2p_l57_b6d032597d_3
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "zodSchema", value_41, True)
            value_43 = local_t2p_l66_5e235f308e_38
            value_44 = local_t2p_l60_9f8a8b22eb_6
            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "path", True)
            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_43, "path", value_45, True)
            value_47 = local_t2p_l66_5e235f308e_38
            value_48 = local_t2p_l61_2f58a2b6a6_7
            value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_47, "message", value_48, True)
            value_50 = local_t2p_l66_5e235f308e_38
            value_51 = value_50
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_52], 1)
            local_t2p_l67_c324e1f797_53 = _Cell(value_53)
            value_55 = local_t2p_l67_c324e1f797_53
            value_56 = value_55
            value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_56, True)
            value_58 = value_57
            value_23 = value_58
        else:
            value_59 = local_t2p_l58_6c79e4146d_4
            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "unrepresentable", True)
            value_23 = value_60
        value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_23, True)
        value_62 = local_t2p_l62_b3013a9588_9
        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
        value_64 = "any"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_63, value_65, True)
        value_67 = value_66
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68, True)
        if value_69:
            value_70 = False
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
            raise _Return(value_71)
        else:
            pass
        value_72 = local_t2p_l62_b3013a9588_9
        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
        value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_73, value_74, True)
        value_76 = value_75
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
        local_t2p_l68_7c1e8a52bd_77 = value_77
        value_79 = local_t2p_l68_7c1e8a52bd_77
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
        if value_80:
            value_82 = local_t2p_l68_7c1e8a52bd_77
            value_81 = value_82
        else:
            value_83 = local_t2p_l62_b3013a9588_9
            value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
            value_85 = "throw"
            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
            value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_84, value_86, True)
            value_88 = value_87
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
            value_81 = value_89
        value_90 = value_81
        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_90, True)
        if value_91:
            value_92 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_93 = local_t2p_l61_2f58a2b6a6_7
            value_94 = _Cell(value_93)
            value_95 = _Vector([value_94], 1)
            local_t2p_l69_b7c6e616fa_95 = _Cell(value_95)
            value_97 = local_t2p_l69_b7c6e616fa_95
            value_98 = value_97
            value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_92, value_98, True)
            raise _Thrown("_exception_e18b50ad06c684", value_99, True)
        else:
            pass
        value_100 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l70_df915044d4_100 = value_100
        value_102 = local_t2p_l70_df915044d4_100
        value_103 = "assign"
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
        value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_102, value_104, True)
        local_t2p_l71_410ee583b3_105 = value_105
        value_107 = local_t2p_l70_df915044d4_100
        value_108 = local_t2p_l71_410ee583b3_105
        value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_107, value_108, True)
        local_t2p_l72_8a8b358134_109 = value_109
        value_111 = local_t2p_l72_8a8b358134_109
        value_112 = local_t2p_l70_df915044d4_100
        value_113 = local_t2p_l71_410ee583b3_105
        value_114 = local_t2p_l59_1390630493_5
        value_115 = _Cell(value_114)
        value_116 = local_t2p_l62_b3013a9588_9
        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
        value_118 = _Cell(value_117)
        value_119 = _Vector([value_115, value_118], 2)
        local_t2p_l73_0c46b7f83c_119 = _Cell(value_119)
        value_121 = local_t2p_l73_0c46b7f83c_119
        value_122 = value_121
        value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_111, value_112, value_113, value_122, True)
        value_124 = value_123
        value_125 = True
        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_125,))
        raise _Return(value_126)
        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_127)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_be95e406d0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_be95e406d0(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_be95e406d0"
    if not _by_value:
        local_t2p_l170_ee05324780_3 = local_t2p_l170_ee05324780_3._value if not local_t2p_l170_ee05324780_3._state else local_t2p_l170_ee05324780_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_be95e406d0, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_be95e406d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_be95e406d0 = True
    try:
        value_5 = local_t2p_l170_ee05324780_3
        local_t2p_l171_a234491217_5 = value_5
        value_7 = local_t2p_l171_a234491217_5
        value_8 = "replace"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l172_329f1406cf_10 = value_10
        value_12 = local_t2p_l171_a234491217_5
        value_13 = local_t2p_l172_329f1406cf_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l173_06567c6827_14 = value_14
        value_16 = local_t2p_l173_06567c6827_14
        value_17 = local_t2p_l171_a234491217_5
        value_18 = local_t2p_l172_329f1406cf_10
        value_19 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/~/g", True)
        value_20 = _Cell(value_19)
        value_21 = "~0"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_20, value_23], 2)
        local_t2p_l174_40543aba3e_24 = _Cell(value_24)
        value_26 = local_t2p_l174_40543aba3e_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_27, True)
        value_29 = value_28
        local_t2p_l175_9a4619eb6b_29 = value_29
        value_31 = local_t2p_l175_9a4619eb6b_29
        value_32 = "replace"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l176_e12fe5541c_34 = value_34
        value_36 = local_t2p_l175_9a4619eb6b_29
        value_37 = local_t2p_l176_e12fe5541c_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l177_6943ff4e80_38 = value_38
        value_40 = local_t2p_l177_6943ff4e80_38
        value_41 = local_t2p_l175_9a4619eb6b_29
        value_42 = local_t2p_l176_e12fe5541c_34
        value_43 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/\\//g", True)
        value_44 = _Cell(value_43)
        value_45 = "~1"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_44, value_47], 2)
        local_t2p_l178_3fae759af4_48 = _Cell(value_48)
        value_50 = local_t2p_l178_3fae759af4_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_51, True)
        value_53 = value_52
        return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a = False
def fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a(state, local_t2p_l761_f1fa3d661f_0, local_t2p_l762_958dc011ef_1, local_t2p_l763_8a8c0ae1d2_2, local_t2p_l764_cc48d4c60a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a"
    if not _by_value:
        local_t2p_l761_f1fa3d661f_0 = local_t2p_l761_f1fa3d661f_0._value if not local_t2p_l761_f1fa3d661f_0._state else local_t2p_l761_f1fa3d661f_0.get()
        local_t2p_l762_958dc011ef_1 = local_t2p_l762_958dc011ef_1._value if not local_t2p_l762_958dc011ef_1._state else local_t2p_l762_958dc011ef_1.get()
        local_t2p_l764_cc48d4c60a_3 = local_t2p_l764_cc48d4c60a_3._value if not local_t2p_l764_cc48d4c60a_3._state else local_t2p_l764_cc48d4c60a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a, unit_51fda80c043a, unit_e5ce1b0e2243
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_5 as unit_e5ce1b0e2243
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a = True
    try:
        value_5 = local_t2p_l764_cc48d4c60a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l761_f1fa3d661f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l762_958dc011ef_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l764_cc48d4c60a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_4ce3bebd88(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b = False
def fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b, unit_73e301235121, unit_e5ce1b0e2243
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_5 as unit_e5ce1b0e2243
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3378339f9b = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_e1ff46ecb4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_e1ff46ecb4, invoke, clone, state._function_code(unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_e1ff46ecb4), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:1969", "handleUnrepresentable", 5.0, "function handleUnrepresentable(schema, ctx, json, params, message) {\n    const result = typeof ctx.unrepresentable === \"function\"\n        ? ctx.unrepresentable({ zodSchema: schema, path: params.path, message })\n        : ctx.unrepresentable;\n    if (result === \"any\")\n        return false;\n    if (result === undefined || result === \"throw\")\n        throw new Error(message);\n    Object.assign(json, result);\n    return true;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
