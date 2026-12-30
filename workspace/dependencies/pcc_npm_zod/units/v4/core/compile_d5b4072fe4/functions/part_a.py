# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_1570ee10e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1570ee10e1(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l58_6c79e4146d_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1570ee10e1"
    if not _by_value:
        local_t2p_l56_3eec12e389_3 = local_t2p_l56_3eec12e389_3._value if not local_t2p_l56_3eec12e389_3._state else local_t2p_l56_3eec12e389_3.get()
        local_t2p_l57_b6d032597d_4 = local_t2p_l57_b6d032597d_4._value if not local_t2p_l57_b6d032597d_4._state else local_t2p_l57_b6d032597d_4.get()
        local_t2p_l58_6c79e4146d_5 = local_t2p_l58_6c79e4146d_5._value if not local_t2p_l58_6c79e4146d_5._state else local_t2p_l58_6c79e4146d_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1570ee10e1, unit_116b1926e7a0, unit_4d89f1d7a209, unit_8fa2f7a08b7e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1570ee10e1:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1570ee10e1 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "targetAny", False, True)
        local_t2p_l59_1390630493_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sourceAny", False, True)
        local_t2p_l60_9f8a8b22eb_9 = value_9
        value_11 = local_t2p_l59_1390630493_7
        value_12 = local_t2p_l56_3eec12e389_3
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = local_t2p_l60_9f8a8b22eb_9
        value_15 = local_t2p_l57_b6d032597d_4
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_15, True)
        value_17 = local_t2p_l60_9f8a8b22eb_9
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "safeParse", True)
        value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_19, True)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = "function"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_22, value_24, True)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "originalSafeParse", False, True)
            local_t2p_l61_2f58a2b6a6_29 = value_29
            value_31 = local_t2p_l61_2f58a2b6a6_29
            value_32 = local_t2p_l60_9f8a8b22eb_9
            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "safeParse", True)
            value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_34, True)
            value_36 = local_t2p_l59_1390630493_7
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
            local_t2p_l62_b3013a9588_37 = value_37
            value_39 = "safeParse"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            local_t2p_l63_db453540ac_40 = value_40
            value_42 = local_t2p_l58_6c79e4146d_5
            value_43 = _Cell(value_42)
            value_44 = local_t2p_l61_2f58a2b6a6_29
            value_45 = _Cell(value_44)
            def value_46(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_47 = capture0._value if not capture0._state else capture0.get()
                    value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                    value_49 = _Cell(value_48)
                    value_50 = capture1._value if not capture1._state else capture1.get()
                    value_51 = _Cell(value_50)
                    return value_46(value_49, value_51)
                return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee), (state, capture0, capture1,))
            value_52 = value_46(value_43, value_45)
            value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(data, params) => {\n            const out = parser(data);\n            if (out !== INVALID) {\n                return { success: true, data: out };\n            }\n            return originalSafeParse(data, params);\n        }", False, True, value_52, True)
            local_t2p_l64_adcd6ff785_53 = value_53
            value_55 = local_t2p_l62_b3013a9588_37
            value_56 = local_t2p_l63_db453540ac_40
            value_57 = local_t2p_l64_adcd6ff785_53
            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_55, value_56, value_57, True, True)
            value_59 = local_t2p_l64_adcd6ff785_53
            value_60 = value_59
            value_61 = value_60
        else:
            pass
        value_62 = local_t2p_l60_9f8a8b22eb_9
        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "parse", True)
        value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_64, True)
        value_66 = value_65
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = "function"
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
        value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_67, value_69, True)
        value_71 = value_70
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
        if value_73:
            value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "originalParse", False, True)
            local_t2p_l65_f9c133897b_74 = value_74
            value_76 = local_t2p_l65_f9c133897b_74
            value_77 = local_t2p_l60_9f8a8b22eb_9
            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "parse", True)
            value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_79, True)
            value_81 = local_t2p_l59_1390630493_7
            value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
            local_t2p_l66_5e235f308e_82 = value_82
            value_84 = "parse"
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
            local_t2p_l67_c324e1f797_85 = value_85
            value_87 = local_t2p_l58_6c79e4146d_5
            value_88 = _Cell(value_87)
            value_89 = local_t2p_l65_f9c133897b_74
            value_90 = _Cell(value_89)
            def value_91(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6d2cc66d67(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_92 = capture0._value if not capture0._state else capture0.get()
                    value_93 = _storage._copy_e18b50ad06c684(value_92, True)
                    value_94 = _Cell(value_93)
                    value_95 = capture1._value if not capture1._state else capture1.get()
                    value_96 = _Cell(value_95)
                    return value_91(value_94, value_96)
                return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6d2cc66d67, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6d2cc66d67), (state, capture0, capture1,))
            value_97 = value_91(value_88, value_90)
            value_98 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(data, params) => {\n            const out = parser(data);\n            if (out !== INVALID) {\n                return out;\n            }\n            return originalParse(data, params);\n        }", False, True, value_97, True)
            local_t2p_l68_7c1e8a52bd_98 = value_98
            value_100 = local_t2p_l66_5e235f308e_82
            value_101 = local_t2p_l67_c324e1f797_85
            value_102 = local_t2p_l68_7c1e8a52bd_98
            value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_100, value_101, value_102, True, True)
            value_104 = local_t2p_l68_7c1e8a52bd_98
            value_105 = value_104
            value_106 = value_105
        else:
            pass
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_107
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_341b42f281 = False
def fn____npm_cache_packages_e149b34141797f1bdf_341b42f281(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_341b42f281"
    if not _by_value:
        local_t2p_l172_329f1406cf_3 = local_t2p_l172_329f1406cf_3._value if not local_t2p_l172_329f1406cf_3._state else local_t2p_l172_329f1406cf_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_341b42f281, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_341b42f281:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_341b42f281 = True
    try:
        value_5 = "v"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = local_t2p_l172_329f1406cf_3
        local_t2p_l173_06567c6827_7 = value_7
        value_9 = "varCounter"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        local_t2p_l174_40543aba3e_10 = value_10
        value_12 = local_t2p_l173_06567c6827_7
        value_13 = local_t2p_l174_40543aba3e_10
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_12, value_13, True)
        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_14, True)
        local_t2p_l175_9a4619eb6b_15 = value_15
        value_17 = local_t2p_l175_9a4619eb6b_15
        value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_17, 1.0, True)
        local_t2p_l176_e12fe5541c_18 = value_18
        value_20 = local_t2p_l173_06567c6827_7
        value_21 = local_t2p_l174_40543aba3e_10
        value_22 = local_t2p_l176_e12fe5541c_18
        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_20, value_21, value_22, True, True)
        value_24 = local_t2p_l175_9a4619eb6b_15
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_25, True)
        value_27 = ""
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_26, value_28, True)
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_6, value_29, True)
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069 = False
def fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069(state, local_t2p_l2404_3c43f612dd_0, local_t2p_l2405_4b627aeded_1, local_t2p_l2406_fa14c38769_2, local_t2p_l2407_7f7a6a023f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069"
    if not _by_value:
        local_t2p_l2404_3c43f612dd_0 = local_t2p_l2404_3c43f612dd_0._value if not local_t2p_l2404_3c43f612dd_0._state else local_t2p_l2404_3c43f612dd_0.get()
        local_t2p_l2405_4b627aeded_1 = local_t2p_l2405_4b627aeded_1._value if not local_t2p_l2405_4b627aeded_1._state else local_t2p_l2405_4b627aeded_1.get()
        local_t2p_l2407_7f7a6a023f_3 = local_t2p_l2407_7f7a6a023f_3._value if not local_t2p_l2407_7f7a6a023f_3._state else local_t2p_l2407_7f7a6a023f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069, unit_20d5a04e0279, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069 = True
    try:
        value_5 = local_t2p_l2405_4b627aeded_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2407_7f7a6a023f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2404_3c43f612dd_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2407_7f7a6a023f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2407_7f7a6a023f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_99ffa7072a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cedc2e0c71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cedc2e0c71(state, local_t2p_l2512_7a89aa214d_0, local_t2p_l2513_fb6ed2aafc_1, local_t2p_l2514_d404c8bb22_2, local_t2p_l2515_c880718888_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cedc2e0c71"
    if not _by_value:
        local_t2p_l2512_7a89aa214d_0 = local_t2p_l2512_7a89aa214d_0._value if not local_t2p_l2512_7a89aa214d_0._state else local_t2p_l2512_7a89aa214d_0.get()
        local_t2p_l2513_fb6ed2aafc_1 = local_t2p_l2513_fb6ed2aafc_1._value if not local_t2p_l2513_fb6ed2aafc_1._state else local_t2p_l2513_fb6ed2aafc_1.get()
        local_t2p_l2515_c880718888_3 = local_t2p_l2515_c880718888_3._value if not local_t2p_l2515_c880718888_3._state else local_t2p_l2515_c880718888_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cedc2e0c71, unit_116b1926e7a0, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cedc2e0c71:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cedc2e0c71 = True
    try:
        value_5 = local_t2p_l2513_fb6ed2aafc_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2515_c880718888_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2512_7a89aa214d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2515_c880718888_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2515_c880718888_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2515_c880718888_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_cd0f4e714e(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_586256fd78 = False
def fn____npm_cache_packages_e149b34141797f1bdf_586256fd78(state, local_t2p_l2592_7f88551ed6_0, local_t2p_l2593_ab8eb839e7_1, local_t2p_l2594_ea5c1a321f_2, local_t2p_l2595_59b0245e7d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_586256fd78"
    if not _by_value:
        local_t2p_l2592_7f88551ed6_0 = local_t2p_l2592_7f88551ed6_0._value if not local_t2p_l2592_7f88551ed6_0._state else local_t2p_l2592_7f88551ed6_0.get()
        local_t2p_l2593_ab8eb839e7_1 = local_t2p_l2593_ab8eb839e7_1._value if not local_t2p_l2593_ab8eb839e7_1._state else local_t2p_l2593_ab8eb839e7_1.get()
        local_t2p_l2595_59b0245e7d_3 = local_t2p_l2595_59b0245e7d_3._value if not local_t2p_l2595_59b0245e7d_3._state else local_t2p_l2595_59b0245e7d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_586256fd78, unit_51fda80c043a, unit_d8c8de904049
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_586256fd78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_586256fd78 = True
    try:
        value_5 = local_t2p_l2593_ab8eb839e7_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2595_59b0245e7d_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2592_7f88551ed6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2595_59b0245e7d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2595_59b0245e7d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2595_59b0245e7d_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2595_59b0245e7d_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_777ba71f7a(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc = False
def fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc(state, local_t2p_l2620_8127273fb5_0, local_t2p_l2621_c967de8961_1, local_t2p_l2622_3b5bba7ef5_2, local_t2p_l2623_4d66d539eb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc"
    if not _by_value:
        local_t2p_l2620_8127273fb5_0 = local_t2p_l2620_8127273fb5_0._value if not local_t2p_l2620_8127273fb5_0._state else local_t2p_l2620_8127273fb5_0.get()
        local_t2p_l2621_c967de8961_1 = local_t2p_l2621_c967de8961_1._value if not local_t2p_l2621_c967de8961_1._state else local_t2p_l2621_c967de8961_1.get()
        local_t2p_l2623_4d66d539eb_3 = local_t2p_l2623_4d66d539eb_3._value if not local_t2p_l2623_4d66d539eb_3._state else local_t2p_l2623_4d66d539eb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc, unit_444b26dc5b65, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc = True
    try:
        value_5 = local_t2p_l2621_c967de8961_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2623_4d66d539eb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2620_8127273fb5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2623_4d66d539eb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2623_4d66d539eb_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2623_4d66d539eb_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2623_4d66d539eb_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d = False
def fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d(state, local_t2p_l2692_e1e290e3f5_0, local_t2p_l2693_d067ca8720_1, local_t2p_l2694_94d6806fe5_2, local_t2p_l2695_12184df097_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d"
    if not _by_value:
        local_t2p_l2692_e1e290e3f5_0 = local_t2p_l2692_e1e290e3f5_0._value if not local_t2p_l2692_e1e290e3f5_0._state else local_t2p_l2692_e1e290e3f5_0.get()
        local_t2p_l2693_d067ca8720_1 = local_t2p_l2693_d067ca8720_1._value if not local_t2p_l2693_d067ca8720_1._state else local_t2p_l2693_d067ca8720_1.get()
        local_t2p_l2695_12184df097_3 = local_t2p_l2695_12184df097_3._value if not local_t2p_l2695_12184df097_3._state else local_t2p_l2695_12184df097_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d, unit_51fda80c043a, unit_71e806ae5b9b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d = True
    try:
        value_5 = local_t2p_l2693_d067ca8720_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2695_12184df097_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2692_e1e290e3f5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2695_12184df097_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2695_12184df097_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_4dd6ad0916(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388(state, local_t2p_l2716_054f26c0c1_0, local_t2p_l2717_54581630c9_1, local_t2p_l2718_f163cd2b53_2, local_t2p_l2719_2e5d3ec7e6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388"
    if not _by_value:
        local_t2p_l2716_054f26c0c1_0 = local_t2p_l2716_054f26c0c1_0._value if not local_t2p_l2716_054f26c0c1_0._state else local_t2p_l2716_054f26c0c1_0.get()
        local_t2p_l2717_54581630c9_1 = local_t2p_l2717_54581630c9_1._value if not local_t2p_l2717_54581630c9_1._state else local_t2p_l2717_54581630c9_1.get()
        local_t2p_l2719_2e5d3ec7e6_3 = local_t2p_l2719_2e5d3ec7e6_3._value if not local_t2p_l2719_2e5d3ec7e6_3._state else local_t2p_l2719_2e5d3ec7e6_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388, unit_51fda80c043a, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388 = True
    try:
        value_5 = local_t2p_l2717_54581630c9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2719_2e5d3ec7e6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2716_054f26c0c1_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2719_2e5d3ec7e6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2719_2e5d3ec7e6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2719_2e5d3ec7e6_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2719_2e5d3ec7e6_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_1659f099e0(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_77489fb947 = False
def fn____npm_cache_packages_e149b34141797f1bdf_77489fb947(state, local_t2p_l3356_34d34071fc_0, local_t2p_l3357_685f156751_1, local_t2p_l3358_55690b623f_2, local_t2p_l3359_d84bfcad38_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_77489fb947"
    if not _by_value:
        local_t2p_l3356_34d34071fc_0 = local_t2p_l3356_34d34071fc_0._value if not local_t2p_l3356_34d34071fc_0._state else local_t2p_l3356_34d34071fc_0.get()
        local_t2p_l3357_685f156751_1 = local_t2p_l3357_685f156751_1._value if not local_t2p_l3357_685f156751_1._state else local_t2p_l3357_685f156751_1.get()
        local_t2p_l3359_d84bfcad38_3 = local_t2p_l3359_d84bfcad38_3._value if not local_t2p_l3359_d84bfcad38_3._state else local_t2p_l3359_d84bfcad38_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_77489fb947, unit_51fda80c043a, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_77489fb947:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_77489fb947 = True
    try:
        value_5 = local_t2p_l3357_685f156751_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3359_d84bfcad38_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3356_34d34071fc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3359_d84bfcad38_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l3359_d84bfcad38_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l3359_d84bfcad38_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l3359_d84bfcad38_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0fd466eed1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0fd466eed1(state, local_t2p_l3784_56de542c2e_0, local_t2p_l3785_abce7e9b55_1, local_t2p_l3786_8e961de0fb_2, local_t2p_l3787_c7d69650d6_3, local_t2p_l3788_5e914b8f23_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0fd466eed1"
    if not _by_value:
        local_t2p_l3784_56de542c2e_0 = local_t2p_l3784_56de542c2e_0._value if not local_t2p_l3784_56de542c2e_0._state else local_t2p_l3784_56de542c2e_0.get()
        local_t2p_l3788_5e914b8f23_4 = local_t2p_l3788_5e914b8f23_4._value if not local_t2p_l3788_5e914b8f23_4._state else local_t2p_l3788_5e914b8f23_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fd466eed1, unit_116b1926e7a0, unit_232313f05355, unit_2fd2b32da27f, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fd466eed1:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fd466eed1 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fakePayload", False, True)
        local_t2p_l3789_f969c2b7ad_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l3790_1a03352664_8 = value_8
        value_10 = local_t2p_l3789_f969c2b7ad_6
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3791_6fcf2a2e7b_11 = value_11
        value_13 = local_t2p_l3791_6fcf2a2e7b_11
        value_14 = local_t2p_l3788_5e914b8f23_4
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "value", value_14, True)
        value_16 = local_t2p_l3791_6fcf2a2e7b_11
        value_17 = _Vector([], 0)
        local_t2p_l3792_c3f9b5b158_17 = _Cell(value_17)
        value_19 = local_t2p_l3792_c3f9b5b158_17
        value_20 = value_19
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_20, True)
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_16, "issues", value_21, True)
        value_23 = local_t2p_l3791_6fcf2a2e7b_11
        def value_24():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_24()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912), (state, ))
        value_25 = value_24()
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:25132", "pushIssue", 1.0, "function pushIssue(issue) {\n    this.issues.push(issue);\n}", True, True, value_25, True)
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "addIssue", value_26, True)
        value_28 = local_t2p_l3791_6fcf2a2e7b_11
        value_29 = value_28
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_29, True)
        value_31 = local_t2p_l3790_1a03352664_8
        value_32 = local_t2p_l3784_56de542c2e_0
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = local_t2p_l3788_5e914b8f23_4
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l3789_f969c2b7ad_6
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_36, value_39], 2)
        local_t2p_l3793_cb784304fb_40 = _Cell(value_40)
        value_42 = local_t2p_l3793_cb784304fb_40
        value_43 = value_42
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_43, "transformFn", True, True)
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_44, True)
        value_46 = local_t2p_l3790_1a03352664_8
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_47, value_48, True)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        if value_52:
            value_53 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
            value_53 = value_53._value if not value_53._state else value_53.get()
            value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_53, "INVALID", True)
            return value_54
        else:
            pass
        value_55 = local_t2p_l3789_f969c2b7ad_6
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "issues", True)
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "length", True)
        value_59 = 0.0
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
        value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_58, value_60, True)
        value_62 = value_61
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_66 = local_t2p_l3790_1a03352664_8
            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
            value_65 = value_67
        else:
            value_68 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
            value_68 = value_68._value if not value_68._state else value_68.get()
            value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_68, "INVALID", True)
            value_65 = value_69
        return value_65
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value
