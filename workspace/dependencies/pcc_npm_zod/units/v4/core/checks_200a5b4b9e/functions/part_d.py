# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53(state, local_t2p_l788_cc7389185a_0, local_t2p_l789_b9b5eeef75_1, local_t2p_l790_c854a6275b_2, local_t2p_l791_77a3dcc44d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53"
    if not _by_value:
        local_t2p_l788_cc7389185a_0 = local_t2p_l788_cc7389185a_0._value if not local_t2p_l788_cc7389185a_0._state else local_t2p_l788_cc7389185a_0.get()
        local_t2p_l789_b9b5eeef75_1 = local_t2p_l789_b9b5eeef75_1._value if not local_t2p_l789_b9b5eeef75_1._state else local_t2p_l789_b9b5eeef75_1.get()
        local_t2p_l791_77a3dcc44d_3 = local_t2p_l791_77a3dcc44d_3._value if not local_t2p_l791_77a3dcc44d_3._state else local_t2p_l791_77a3dcc44d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53, unit_51fda80c043a, unit_700acde97527
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_a as unit_700acde97527
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53 = True
    try:
        value_5 = local_t2p_l791_77a3dcc44d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l788_cc7389185a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l789_b9b5eeef75_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l791_77a3dcc44d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l791_77a3dcc44d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_700acde97527.fn____npm_cache_packages_e149b34141797f1bdf_be7bed3652(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b66799513 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b66799513(state, local_t2p_l866_cb98f1d38d_0, local_t2p_l867_d5f4830ac0_1, local_t2p_l868_2819ecb2dc_2, local_t2p_l869_068c6b426f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b66799513"
    if not _by_value:
        local_t2p_l866_cb98f1d38d_0 = local_t2p_l866_cb98f1d38d_0._value if not local_t2p_l866_cb98f1d38d_0._state else local_t2p_l866_cb98f1d38d_0.get()
        local_t2p_l867_d5f4830ac0_1 = local_t2p_l867_d5f4830ac0_1._value if not local_t2p_l867_d5f4830ac0_1._state else local_t2p_l867_d5f4830ac0_1.get()
        local_t2p_l869_068c6b426f_3 = local_t2p_l869_068c6b426f_3._value if not local_t2p_l869_068c6b426f_3._state else local_t2p_l869_068c6b426f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b66799513, unit_51fda80c043a, unit_c145ccf070f2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b66799513:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_b as unit_c145ccf070f2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b66799513 = True
    try:
        value_5 = local_t2p_l869_068c6b426f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l866_cb98f1d38d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l867_d5f4830ac0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l869_068c6b426f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l869_068c6b426f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_60150d5124(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c6ef20a51 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c6ef20a51(state, local_t2p_l891_d1382abcb2_0, local_t2p_l892_9fa616feda_1, local_t2p_l893_e4f1de5e53_2, local_t2p_l894_2801a66eb1_3, local_t2p_l895_a5e669fba9_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c6ef20a51"
    if not _by_value:
        local_t2p_l894_2801a66eb1_3 = local_t2p_l894_2801a66eb1_3._value if not local_t2p_l894_2801a66eb1_3._state else local_t2p_l894_2801a66eb1_3.get()
        local_t2p_l895_a5e669fba9_4 = local_t2p_l895_a5e669fba9_4._value if not local_t2p_l895_a5e669fba9_4._state else local_t2p_l895_a5e669fba9_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c6ef20a51, unit_27fa1200fdb8, unit_34334cf39871, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c6ef20a51:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_f as unit_34334cf39871
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c6ef20a51 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "escapedRegex", False, True)
        local_t2p_l896_cb333022e9_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "pattern", False, True)
        local_t2p_l897_3dd52b6d85_8 = value_8
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "$ZodCheck", True)
        local_t2p_l898_3a443874b5_11 = value_11
        value_13 = local_t2p_l898_3a443874b5_11
        value_14 = "init"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l899_4fde799f57_16 = value_16
        value_18 = local_t2p_l898_3a443874b5_11
        value_19 = local_t2p_l899_4fde799f57_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l900_89fe1ccc52_20 = value_20
        value_22 = local_t2p_l900_89fe1ccc52_20
        value_23 = local_t2p_l898_3a443874b5_11
        value_24 = local_t2p_l899_4fde799f57_16
        value_25 = local_t2p_l894_2801a66eb1_3
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l895_a5e669fba9_4
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_26, value_28], 2)
        local_t2p_l901_5009d65922_29 = _Cell(value_29)
        value_31 = local_t2p_l901_5009d65922_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_32, True)
        value_34 = value_33
        value_35 = local_t2p_l896_cb333022e9_6
        value_36 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_36, True)
        local_t2p_l902_a41dcfb6d4_37 = value_37
        value_39 = local_t2p_l902_a41dcfb6d4_37
        value_40 = "escapeRegex"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l903_d57d2019b6_42 = value_42
        value_44 = local_t2p_l902_a41dcfb6d4_37
        value_45 = local_t2p_l903_d57d2019b6_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l904_e7b9d7ae21_46 = value_46
        value_48 = local_t2p_l904_e7b9d7ae21_46
        value_49 = local_t2p_l902_a41dcfb6d4_37
        value_50 = local_t2p_l903_d57d2019b6_42
        value_51 = local_t2p_l895_a5e669fba9_4
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "includes", True)
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l905_9650a0a178_54 = _Cell(value_54)
        value_56 = local_t2p_l905_9650a0a178_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_57, True)
        value_59 = value_58
        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_59, True)
        value_61 = local_t2p_l897_3dd52b6d85_8
        value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_63 = local_t2p_l895_a5e669fba9_4
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "position", True)
        value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_64, True)
        value_66 = value_65
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = "number"
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
        value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_67, value_69, True)
        value_71 = value_70
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
        if value_73:
            value_75 = "^.{"
            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
            value_77 = local_t2p_l895_a5e669fba9_4
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "position", True)
            value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_78, True)
            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_76, value_79, True)
            value_81 = ",}"
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
            value_83 = local_t2p_l896_cb333022e9_6
            value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
            value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_84, True)
            value_86 = ""
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
            value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_85, value_87, True)
            value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_88, True)
            value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_80, value_89, True)
            value_74 = value_90
        else:
            value_91 = local_t2p_l896_cb333022e9_6
            value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
            value_74 = value_92
        value_93 = _Cell(value_74)
        value_94 = _Vector([value_93], 1)
        local_t2p_l906_90092b2cc7_94 = _Cell(value_94)
        value_96 = local_t2p_l906_90092b2cc7_94
        value_97 = value_96
        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_62, value_97, True)
        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_98, True)
        value_100 = local_t2p_l895_a5e669fba9_4
        local_t2p_l907_a3437a993c_100 = value_100
        value_102 = "pattern"
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
        local_t2p_l908_7db36b2428_103 = value_103
        value_105 = local_t2p_l897_3dd52b6d85_8
        value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
        local_t2p_l909_909fbe256a_106 = value_106
        value_108 = local_t2p_l907_a3437a993c_100
        value_109 = local_t2p_l908_7db36b2428_103
        value_110 = local_t2p_l909_909fbe256a_106
        value_111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_108, value_109, value_110, True, True)
        value_112 = local_t2p_l909_909fbe256a_106
        value_113 = value_112
        value_114 = value_113
        value_115 = local_t2p_l894_2801a66eb1_3
        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_115, "_zod", True)
        local_t2p_l910_a5cac83124_116 = value_116
        value_118 = "check"
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
        local_t2p_l911_219720eed0_119 = value_119
        value_121 = local_t2p_l894_2801a66eb1_3
        value_122 = _Cell(value_121)
        value_123 = local_t2p_l895_a5e669fba9_4
        value_124 = _Cell(value_123)
        def value_125(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_126 = capture0._value if not capture0._state else capture0.get()
                value_127 = _storage._copy_e18b50ad06c684(value_126, True)
                value_128 = _Cell(value_127)
                value_129 = capture1._value if not capture1._state else capture1.get()
                value_130 = _storage._copy_e18b50ad06c684(value_129, True)
                value_131 = _Cell(value_130)
                return value_125(value_128, value_131)
            return _Function(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f, invoke, clone, state._function_code(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f), (state, capture0, capture1,))
        value_132 = value_125(value_122, value_124)
        value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        if (payload.value.includes(def.includes, def.position))\n            return;\n        payload.issues.push({\n            origin: \"string\",\n            code: \"invalid_format\",\n            format: \"includes\",\n            includes: def.includes,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    }", False, True, value_132, True)
        local_t2p_l912_0f23a44815_133 = value_133
        value_135 = local_t2p_l910_a5cac83124_116
        value_136 = local_t2p_l911_219720eed0_119
        value_137 = local_t2p_l912_0f23a44815_133
        value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_135, value_136, value_137, True, True)
        value_139 = local_t2p_l912_0f23a44815_133
        value_140 = value_139
        value_141 = value_140
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_142
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946(state, local_t2p_l1011_0b8148a55f_0, local_t2p_l1012_d9641f60b9_1, local_t2p_l1013_78f7c393d1_2, local_t2p_l1014_c613cca9a6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946"
    if not _by_value:
        local_t2p_l1011_0b8148a55f_0 = local_t2p_l1011_0b8148a55f_0._value if not local_t2p_l1011_0b8148a55f_0._state else local_t2p_l1011_0b8148a55f_0.get()
        local_t2p_l1012_d9641f60b9_1 = local_t2p_l1012_d9641f60b9_1._value if not local_t2p_l1012_d9641f60b9_1._state else local_t2p_l1012_d9641f60b9_1.get()
        local_t2p_l1014_c613cca9a6_3 = local_t2p_l1014_c613cca9a6_3._value if not local_t2p_l1014_c613cca9a6_3._state else local_t2p_l1014_c613cca9a6_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946, unit_3b63b15b2615, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946 = True
    try:
        value_5 = local_t2p_l1012_d9641f60b9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1014_c613cca9a6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1011_0b8148a55f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1014_c613cca9a6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1014_c613cca9a6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1014_c613cca9a6_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_76777c745c(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e6d78c40e4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e6d78c40e4(state, local_t2p_l1184_b10d0301a2_0, local_t2p_l1185_7b73861719_1, local_t2p_l1186_950a6d2e5f_2, local_t2p_l1187_2a81d63ded_3, local_t2p_l1188_6e0034f751_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e6d78c40e4"
    if not _by_value:
        local_t2p_l1187_2a81d63ded_3 = local_t2p_l1187_2a81d63ded_3._value if not local_t2p_l1187_2a81d63ded_3._state else local_t2p_l1187_2a81d63ded_3.get()
        local_t2p_l1188_6e0034f751_4 = local_t2p_l1188_6e0034f751_4._value if not local_t2p_l1188_6e0034f751_4._state else local_t2p_l1188_6e0034f751_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6d78c40e4, unit_001fbc40a058, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9c1b629d12e9, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bb69ec3ff107, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6d78c40e4:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_1 as unit_001fbc40a058
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_e as unit_bb69ec3ff107
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6d78c40e4 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entries", True, True)
        local_t2p_l1189_3bb59b895a_6 = value_6
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "$ZodCheck", True)
        local_t2p_l1190_7168b3a1f4_9 = value_9
        value_11 = local_t2p_l1190_7168b3a1f4_9
        value_12 = "init"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l1191_f17017950f_14 = value_14
        value_16 = local_t2p_l1190_7168b3a1f4_9
        value_17 = local_t2p_l1191_f17017950f_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l1192_c7aab0fa79_18 = value_18
        value_20 = local_t2p_l1192_c7aab0fa79_18
        value_21 = local_t2p_l1190_7168b3a1f4_9
        value_22 = local_t2p_l1191_f17017950f_14
        value_23 = local_t2p_l1187_2a81d63ded_3
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l1188_6e0034f751_4
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_24, value_26], 2)
        local_t2p_l1193_dbd913d0dd_27 = _Cell(value_27)
        value_29 = local_t2p_l1193_dbd913d0dd_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_30, True)
        value_32 = value_31
        value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_33, True)
        local_t2p_l1194_eb8a6869ea_34 = value_34
        value_36 = local_t2p_l1194_eb8a6869ea_34
        value_37 = "hide"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l1195_3eea0226e0_39 = value_39
        value_41 = local_t2p_l1194_eb8a6869ea_34
        value_42 = local_t2p_l1195_3eea0226e0_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l1196_a0afc2fcaa_43 = value_43
        value_45 = local_t2p_l1196_a0afc2fcaa_43
        value_46 = local_t2p_l1194_eb8a6869ea_34
        value_47 = local_t2p_l1195_3eea0226e0_39
        value_48 = local_t2p_l1187_2a81d63ded_3
        value_49 = _Cell(value_48)
        value_50 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "iterator", True)
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l1187_2a81d63ded_3
        value_54 = _Cell(value_53)
        def value_55(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_965c6b7658(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                value_58 = _Cell(value_57)
                return value_55(value_58)
            return _Function(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_965c6b7658, invoke, clone, state._function_code(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_965c6b7658), (state, capture0,))
        value_59 = value_55(value_54)
        value_60 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, "", "function* () {\n        yield inst;\n    }", value_59, True)
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_49, value_52, value_61], 3)
        local_t2p_l1197_7d28133d04_62 = _Cell(value_62)
        value_64 = local_t2p_l1197_7d28133d04_62
        value_65 = value_64
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_65, True)
        value_67 = value_66
        value_68 = local_t2p_l1189_3bb59b895a_6
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_69, True)
        value_71 = local_t2p_l1187_2a81d63ded_3
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "_zod", True)
        local_t2p_l1198_5d4ea10ee2_72 = value_72
        value_74 = "check"
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        local_t2p_l1199_490996e109_75 = value_75
        value_77 = local_t2p_l1187_2a81d63ded_3
        value_78 = _Cell(value_77)
        value_79 = local_t2p_l1188_6e0034f751_4
        value_80 = _Cell(value_79)
        value_81 = local_t2p_l1189_3bb59b895a_6
        value_82 = _Cell(value_81)
        def value_83(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_bc39e1dcd2(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_84 = capture0._value if not capture0._state else capture0.get()
                value_85 = _storage._copy_e18b50ad06c684(value_84, True)
                value_86 = _Cell(value_85)
                value_87 = capture1._value if not capture1._state else capture1.get()
                value_88 = _storage._copy_e18b50ad06c684(value_87, True)
                value_89 = _Cell(value_88)
                value_90 = capture2._value if not capture2._state else capture2.get()
                value_91 = _Cell(value_90)
                return value_83(value_86, value_89, value_91)
            return _Function(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_bc39e1dcd2, invoke, clone, state._function_code(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_bc39e1dcd2), (state, capture0, capture1, capture2,))
        value_92 = value_83(value_78, value_80, value_82)
        value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        // the base schema already typed the value, so only a nullish one is rejected here: the properties read on a primitive too, matching z.property() on a string's length\n        if (payload.value == null) {\n            payload.issues.push({ expected: \"object\", code: \"invalid_type\", input: payload.value, inst });\n            return undefined;\n        }\n        entries ?? (entries = Reflect.ownKeys(def.shape).map((key) => [key, def.shape[key]]));\n        const input = payload.value;\n        let proms;\n        for (const [key, schema] of entries) {\n            const result = schema._zod.run({ value: input[key], issues: [] }, {});\n            if (result instanceof Promise) {\n                proms ?? (proms = []);\n                proms.push(result.then((result) => handleCheckPropertyResult(result, payload, key)));\n            }\n            else {\n                handleCheckPropertyResult(result, payload, key);\n            }\n        }\n        if (proms)\n            return Promise.all(proms).then(() => undefined);\n        return undefined;\n    }", False, True, value_92, True)
        local_t2p_l1200_450631a926_93 = value_93
        value_95 = local_t2p_l1198_5d4ea10ee2_72
        value_96 = local_t2p_l1199_490996e109_75
        value_97 = local_t2p_l1200_450631a926_93
        value_98 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_95, value_96, value_97, True, True)
        value_99 = local_t2p_l1200_450631a926_93
        value_100 = value_99
        value_101 = value_100
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_102
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88(state, local_t2p_l1242_d079ed5c2a_0, local_t2p_l1243_5b54c06045_1, local_t2p_l1244_e0127f2446_2, local_t2p_l1245_da2743213b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88"
    if not _by_value:
        local_t2p_l1242_d079ed5c2a_0 = local_t2p_l1242_d079ed5c2a_0._value if not local_t2p_l1242_d079ed5c2a_0._state else local_t2p_l1242_d079ed5c2a_0.get()
        local_t2p_l1243_5b54c06045_1 = local_t2p_l1243_5b54c06045_1._value if not local_t2p_l1243_5b54c06045_1._state else local_t2p_l1243_5b54c06045_1.get()
        local_t2p_l1245_da2743213b_3 = local_t2p_l1245_da2743213b_3._value if not local_t2p_l1245_da2743213b_3._state else local_t2p_l1245_da2743213b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88, unit_51fda80c043a, unit_bb69ec3ff107
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_e as unit_bb69ec3ff107
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88 = True
    try:
        value_5 = local_t2p_l1245_da2743213b_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1242_d079ed5c2a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1243_5b54c06045_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1245_da2743213b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1245_da2743213b_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_ca3227bbc4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5b46793f05 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5b46793f05(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5b46793f05"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b46793f05, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b46793f05:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b46793f05 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_10e5903ed0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_274eb5e958 = False
def fn____npm_cache_packages_e149b34141797f1bdf_274eb5e958(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_274eb5e958"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_274eb5e958, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_274eb5e958:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_274eb5e958 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_whenHasSize", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02430a8b9c = False
def fn____npm_cache_packages_e149b34141797f1bdf_02430a8b9c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02430a8b9c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02430a8b9c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02430a8b9c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02430a8b9c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckMultipleOf", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
