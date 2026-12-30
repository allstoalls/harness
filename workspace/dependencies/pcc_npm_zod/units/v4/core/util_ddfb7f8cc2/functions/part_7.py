# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976"
    if not _by_value:
        local_t2p_l464_06b95a23fa_3 = local_t2p_l464_06b95a23fa_3._value if not local_t2p_l464_06b95a23fa_3._state else local_t2p_l464_06b95a23fa_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l465_674f3ec0aa_5 = value_5
        value_7 = local_t2p_l465_674f3ec0aa_5
        value_8 = "keys"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l466_b2a921a891_10 = value_10
        value_12 = local_t2p_l465_674f3ec0aa_5
        value_13 = local_t2p_l466_b2a921a891_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l467_77efe3b9a4_14 = value_14
        value_16 = local_t2p_l467_77efe3b9a4_14
        value_17 = local_t2p_l465_674f3ec0aa_5
        value_18 = local_t2p_l466_b2a921a891_10
        value_19 = local_t2p_l464_06b95a23fa_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l468_2160f67ed6_21 = _Cell(value_21)
        value_23 = local_t2p_l468_2160f67ed6_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        local_t2p_l469_aa49a37ac2_26 = value_26
        value_28 = local_t2p_l469_aa49a37ac2_26
        value_29 = "filter"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l470_0dc2b312c2_31 = value_31
        value_33 = local_t2p_l469_aa49a37ac2_26
        value_34 = local_t2p_l470_0dc2b312c2_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l471_c83676c4ec_35 = value_35
        value_37 = local_t2p_l471_c83676c4ec_35
        value_38 = local_t2p_l469_aa49a37ac2_26
        value_39 = local_t2p_l470_0dc2b312c2_31
        value_40 = local_t2p_l464_06b95a23fa_3
        value_41 = _Cell(value_40)
        def value_42(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                return value_42(value_45)
            return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57), (state, capture0,))
        value_46 = value_42(value_41)
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(k) => {\n        return shape[k]._zod.optin !== undefined && shape[k]._zod.optout === \"optional\";\n    }", False, True, value_46, True)
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l472_0e053d156a_49 = _Cell(value_49)
        value_51 = local_t2p_l472_0e053d156a_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_52, True)
        value_54 = value_53
        return value_54
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_55
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67 = False
def fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67(state, local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67"
    if not _by_value:
        local_t2p_l852_424eb2d74c_3 = local_t2p_l852_424eb2d74c_3._value if not local_t2p_l852_424eb2d74c_3._state else local_t2p_l852_424eb2d74c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67, unit_27fa1200fdb8, unit_51fda80c043a, unit_58f9b655bc45, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "units", False, True)
        local_t2p_l853_a16b08583d_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "count", True, True)
        local_t2p_l854_15d1a88b43_7 = value_7
        value_9 = local_t2p_l853_a16b08583d_5
        value_10 = local_t2p_l852_424eb2d74c_3
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "length", True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11, True)
        value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_f4f8b55836
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_13, "highSurrogate", True)
        local_t2p_l855_9448e4b991_14 = value_14
        value_16 = local_t2p_l855_9448e4b991_14
        value_17 = "test"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
        local_t2p_l856_5b0935ece8_19 = value_19
        value_21 = local_t2p_l855_9448e4b991_14
        value_22 = local_t2p_l856_5b0935ece8_19
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
        local_t2p_l857_d26d744a14_23 = value_23
        value_25 = local_t2p_l857_d26d744a14_23
        value_26 = local_t2p_l855_9448e4b991_14
        value_27 = local_t2p_l856_5b0935ece8_19
        value_28 = local_t2p_l852_424eb2d74c_3
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l858_b94bc366e1_30 = _Cell(value_30)
        value_32 = local_t2p_l858_b94bc366e1_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_33, True)
        value_35 = value_34
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        value_37 = not (value_36)
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
        if value_40:
            value_41 = local_t2p_l853_a16b08583d_5
            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
            return value_42
        else:
            pass
        value_43 = local_t2p_l854_15d1a88b43_7
        value_44 = local_t2p_l853_a16b08583d_5
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_45, True)
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l859_766004e18a_47 = _Cell(value_47)
        value_49 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
        value_50 = 0.0
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_51, True)
        value_53 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_53, True)
        local_t2p_l859_766004e18a_47._value = value_54
        local_t2p_l859_766004e18a_47._state = 0
        while True:
            value_55 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
            value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
            value_57 = local_t2p_l853_a16b08583d_5
            value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
            value_59 = 1.0
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_58, value_60, True)
            value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_56, value_61, "Lt", True)
            value_63 = value_62
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
            value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64, True)
            value_66 = value_65
            if not value_66:
                break
            try:
                value_67 = local_t2p_l852_424eb2d74c_3
                local_t2p_l860_be2c5d7a16_67 = value_67
                value_69 = local_t2p_l860_be2c5d7a16_67
                value_70 = "charCodeAt"
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_69, value_71, True)
                local_t2p_l861_4b34706d3a_72 = value_72
                value_74 = local_t2p_l860_be2c5d7a16_67
                value_75 = local_t2p_l861_4b34706d3a_72
                value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_74, value_75, True)
                local_t2p_l862_a313879781_76 = value_76
                value_78 = local_t2p_l862_a313879781_76
                value_79 = local_t2p_l860_be2c5d7a16_67
                value_80 = local_t2p_l861_4b34706d3a_72
                value_81 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
                value_83 = _Cell(value_82)
                value_84 = _Vector([value_83], 1)
                local_t2p_l863_185c50f04b_84 = _Cell(value_84)
                value_86 = local_t2p_l863_185c50f04b_84
                value_87 = value_86
                value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_78, value_79, value_80, value_87, True)
                value_89 = value_88
                value_90 = 64512.0
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_90,))
                value_92 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_89, value_91, True)
                value_93 = 55296.0
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_93,))
                value_95 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_92, value_94, True)
                value_96 = value_95
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
                local_t2p_l864_9b48ecaf9c_97 = value_97
                value_99 = local_t2p_l864_9b48ecaf9c_97
                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
                if value_100:
                    value_102 = local_t2p_l852_424eb2d74c_3
                    local_t2p_l865_9958778c42_102 = value_102
                    value_104 = local_t2p_l865_9958778c42_102
                    value_105 = "charCodeAt"
                    value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                    value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_104, value_106, True)
                    local_t2p_l866_cb98f1d38d_107 = value_107
                    value_109 = local_t2p_l865_9958778c42_102
                    value_110 = local_t2p_l866_cb98f1d38d_107
                    value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_109, value_110, True)
                    local_t2p_l867_d5f4830ac0_111 = value_111
                    value_113 = local_t2p_l867_d5f4830ac0_111
                    value_114 = local_t2p_l865_9958778c42_102
                    value_115 = local_t2p_l866_cb98f1d38d_107
                    value_116 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
                    value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
                    value_118 = 1.0
                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_118,))
                    value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_117, value_119, True)
                    value_121 = _Cell(value_120)
                    value_122 = _Vector([value_121], 1)
                    local_t2p_l868_2819ecb2dc_122 = _Cell(value_122)
                    value_124 = local_t2p_l868_2819ecb2dc_122
                    value_125 = value_124
                    value_126 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_113, value_114, value_115, value_125, True)
                    value_127 = value_126
                    value_128 = 64512.0
                    value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_128,))
                    value_130 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_127, value_129, True)
                    value_131 = 56320.0
                    value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_131,))
                    value_133 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_130, value_132, True)
                    value_134 = value_133
                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_134,))
                    value_101 = value_135
                else:
                    value_136 = local_t2p_l864_9b48ecaf9c_97
                    value_101 = value_136
                value_137 = value_101
                value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_137, True)
                if value_138:
                    value_139 = local_t2p_l854_15d1a88b43_7
                    value_140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_139, "count", True)
                    value_141 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_140, True)
                    local_t2p_l869_068c6b426f_141 = value_141
                    value_143 = local_t2p_l869_068c6b426f_141
                    value_144 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_143, -1.0, True)
                    local_t2p_l870_1c97df3b8c_144 = value_144
                    value_146 = local_t2p_l854_15d1a88b43_7
                    value_147 = local_t2p_l870_1c97df3b8c_144
                    value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_146, value_147, True)
                    value_149 = local_t2p_l869_068c6b426f_141
                    value_150 = value_149
                    value_151 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
                    value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_151, "i", True)
                    value_153 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_152, True)
                    local_t2p_l871_93477ab4a2_153 = value_153
                    value_155 = local_t2p_l871_93477ab4a2_153
                    value_156 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_155, 1.0, True)
                    local_t2p_l872_b37558516d_156 = value_156
                    value_158 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
                    value_159 = local_t2p_l872_b37558516d_156
                    value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_158, value_159, True)
                    value_161 = local_t2p_l871_93477ab4a2_153
                    value_162 = value_161
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_163 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
                value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_163, True)
                local_t2p_l859_766004e18a_47._value = value_164
                local_t2p_l859_766004e18a_47._state = 0
                value_165 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
                value_166 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_165, "i", True)
                value_167 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_166, True)
                local_t2p_l873_0f0d041dcc_167 = value_167
                value_169 = local_t2p_l873_0f0d041dcc_167
                value_170 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_169, 1.0, True)
                local_t2p_l874_6b05b47c9c_170 = value_170
                value_172 = local_t2p_l859_766004e18a_47._value if not local_t2p_l859_766004e18a_47._state else local_t2p_l859_766004e18a_47.get()
                value_173 = local_t2p_l874_6b05b47c9c_170
                value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_172, value_173, True)
                value_175 = local_t2p_l873_0f0d041dcc_167
                value_176 = value_175
            except _Continue:
                continue
            except _Break:
                break
        value_177 = local_t2p_l854_15d1a88b43_7
        value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
        return value_178
        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_179
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2(state, local_t2p_l1129_24b8944fa4_0, local_t2p_l1130_1245eab668_1, local_t2p_l1131_ecf8788dfa_2, local_t2p_l1132_4570ac54ee_3, local_t2p_l1133_0ef4a9882e_4, local_t2p_l1134_0760a10d62_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2"
    if not _by_value:
        local_t2p_l1132_4570ac54ee_3 = local_t2p_l1132_4570ac54ee_3._value if not local_t2p_l1132_4570ac54ee_3._state else local_t2p_l1132_4570ac54ee_3.get()
        local_t2p_l1133_0ef4a9882e_4 = local_t2p_l1133_0ef4a9882e_4._value if not local_t2p_l1133_0ef4a9882e_4._state else local_t2p_l1133_0ef4a9882e_4.get()
        local_t2p_l1134_0760a10d62_5 = local_t2p_l1134_0760a10d62_5._value if not local_t2p_l1134_0760a10d62_5._state else local_t2p_l1134_0760a10d62_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2, unit_232313f05355, unit_27fa1200fdb8, unit_46f88973b4bb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8fb20d2375d2, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proto", False, True)
        local_t2p_l1135_2adecf0759_7 = value_7
        value_9 = local_t2p_l1135_2adecf0759_7
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1136_47c7ec5d96_10 = value_10
        value_12 = local_t2p_l1136_47c7ec5d96_10
        value_13 = "getPrototypeOf"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l1137_12b0df9f81_15 = value_15
        value_17 = local_t2p_l1136_47c7ec5d96_10
        value_18 = local_t2p_l1137_12b0df9f81_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l1138_803c20f5a9_19 = value_19
        value_21 = local_t2p_l1138_803c20f5a9_19
        value_22 = local_t2p_l1136_47c7ec5d96_10
        value_23 = local_t2p_l1137_12b0df9f81_15
        value_24 = local_t2p_l1132_4570ac54ee_3
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "_zod", True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l1139_adc0719576_27 = _Cell(value_27)
        value_29 = local_t2p_l1139_adc0719576_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_30, True)
        value_32 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_32, True)
        value_34 = local_t2p_l1135_2adecf0759_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        value_36 = local_t2p_l1133_0ef4a9882e_4
        value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_35, value_36, True)
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        local_t2p_l1140_d1dba124eb_39 = value_39
        value_41 = local_t2p_l1140_d1dba124eb_39
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_0267c40aaf
            value_44 = value_44._value if not value_44._state else value_44.get()
            value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, "installing", True)
            value_46 = local_t2p_l1132_4570ac54ee_3
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "_zod", True)
            value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_47, True)
            value_49 = not (value_48)
            value_50 = value_49
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
            value_43 = value_51
        else:
            value_52 = local_t2p_l1140_d1dba124eb_39
            value_43 = value_52
        value_53 = value_43
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53, True)
        if value_54:
            value_55 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            local_t2p_l1141_7fa8b14fcb_55 = value_55
            value_57 = state.global____npm_cache_packages_e149b34141797f1bdf_0267c40aaf
            value_57 = value_57._value if not value_57._state else value_57.get()
            value_58 = local_t2p_l1141_7fa8b14fcb_55
            value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_57, value_58, False, True)
            value_60 = local_t2p_l1141_7fa8b14fcb_55
            value_61 = value_60
            value_62 = value_61
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_63
        else:
            pass
        value_64 = local_t2p_l1132_4570ac54ee_3
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "_zod", True)
        local_t2p_l1142_1894439895_65 = value_65
        value_67 = state.global____npm_cache_packages_e149b34141797f1bdf_0267c40aaf
        value_67 = value_67._value if not value_67._state else value_67.get()
        value_68 = local_t2p_l1142_1894439895_65
        value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_67, value_68, False, True)
        value_70 = local_t2p_l1142_1894439895_65
        value_71 = value_70
        value_72 = value_71
        value_73 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1143_8eebfb4069_73 = value_73
        value_75 = local_t2p_l1143_8eebfb4069_73
        value_76 = "defineProperty"
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
        value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_75, value_77, True)
        local_t2p_l1144_c87b11c899_78 = value_78
        value_80 = local_t2p_l1143_8eebfb4069_73
        value_81 = local_t2p_l1144_c87b11c899_78
        value_82 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_80, value_81, True)
        local_t2p_l1145_410750a4d8_82 = value_82
        value_84 = local_t2p_l1145_410750a4d8_82
        value_85 = local_t2p_l1143_8eebfb4069_73
        value_86 = local_t2p_l1144_c87b11c899_78
        value_87 = local_t2p_l1135_2adecf0759_7
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
        value_89 = _Cell(value_88)
        value_90 = local_t2p_l1133_0ef4a9882e_4
        value_91 = _Cell(value_90)
        value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1146_cfff42b6f7_92 = value_92
        value_94 = local_t2p_l1146_cfff42b6f7_92
        value_95 = True
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
        value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_94, "configurable", value_96, True)
        value_98 = local_t2p_l1146_cfff42b6f7_92
        value_99 = local_t2p_l1133_0ef4a9882e_4
        value_100 = _Cell(value_99)
        value_101 = local_t2p_l1134_0760a10d62_5
        value_102 = _Cell(value_101)
        def value_103(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_104 = capture0._value if not capture0._state else capture0.get()
                value_105 = _storage._copy_e18b50ad06c684(value_104, True)
                value_106 = _Cell(value_105)
                value_107 = capture1._value if not capture1._state else capture1.get()
                value_108 = _storage._copy_e18b50ad06c684(value_107, True)
                value_109 = _Cell(value_108)
                return value_103(value_106, value_109)
            return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92), (state, capture0, capture1,))
        value_110 = value_103(value_100, value_102)
        value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "get() {\n            // Shadowed before computing so a re-entrant read from a recursive schema resolves to undefined instead of running the getter again.\n            Object.defineProperty(this, key, breaker);\n            const outer = broke;\n            broke = false;\n            try {\n                const value = compute(this);\n                // A result that resolved through a recursion break is recomputed once the graph is complete; everything else memoizes, undefined included.\n                if (broke)\n                    delete this[key];\n                else\n                    Object.defineProperty(this, key, { configurable: true, writable: true, value });\n                broke = broke || outer;\n                return value;\n            }\n            catch (err) {\n                // A compute that threw memoizes nothing, so a later read runs it again and fails the same way. The shadow goes with it, since leaving it installed would answer undefined for every later read.\n                delete this[key];\n                broke = broke || outer;\n                throw err;\n            }\n        }", False, True, value_110, True)
        value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_98, "get", value_111, True)
        value_113 = local_t2p_l1146_cfff42b6f7_92
        value_114 = local_t2p_l1133_0ef4a9882e_4
        value_115 = _Cell(value_114)
        def value_116(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_117 = capture0._value if not capture0._state else capture0.get()
                value_118 = _storage._copy_e18b50ad06c684(value_117, True)
                value_119 = _Cell(value_118)
                return value_116(value_119)
            return _Function(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd, invoke, clone, state._function_code(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd), (state, capture0,))
        value_120 = value_116(value_115)
        value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 1.0, "set(value) {\n            Object.defineProperty(this, key, { configurable: true, writable: true, value });\n        }", False, True, value_120, True)
        value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_113, "set", value_121, True)
        value_123 = local_t2p_l1146_cfff42b6f7_92
        value_124 = value_123
        value_125 = _Cell(value_124)
        value_126 = _Vector([value_89, value_91, value_125], 3)
        local_t2p_l1147_0f0441cc3f_126 = _Cell(value_126)
        value_128 = local_t2p_l1147_0f0441cc3f_126
        value_129 = value_128
        value_130 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_84, value_85, value_86, value_129, True)
        value_131 = value_130
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_132
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l1193_dbd913d0dd_3 = _Cell(value_3)
        value_5 = local_t2p_l1193_dbd913d0dd_3
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a = False
def fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a, unit_5f1acd6a945c, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a = True
    try:
        def value_1():
            def invoke():
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895(state)
            def clone():
                return value_1()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "globalConfig", "./core.js", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l1195_3eea0226e0_5 = _Cell(value_5)
        value_7 = local_t2p_l1195_3eea0226e0_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564(state, local_t2p_l1200_450631a926_0, local_t2p_l1201_bfcf2f5176_1, local_t2p_l1202_1dbed34ea7_2, local_t2p_l1203_39f90e2dc3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564"
    if not _by_value:
        local_t2p_l1200_450631a926_0 = local_t2p_l1200_450631a926_0._value if not local_t2p_l1200_450631a926_0._state else local_t2p_l1200_450631a926_0.get()
        local_t2p_l1201_bfcf2f5176_1 = local_t2p_l1201_bfcf2f5176_1._value if not local_t2p_l1201_bfcf2f5176_1._state else local_t2p_l1201_bfcf2f5176_1.get()
        local_t2p_l1203_39f90e2dc3_3 = local_t2p_l1203_39f90e2dc3_3._value if not local_t2p_l1203_39f90e2dc3_3._state else local_t2p_l1203_39f90e2dc3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564 = True
    try:
        value_5 = local_t2p_l1203_39f90e2dc3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1200_450631a926_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1201_bfcf2f5176_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1203_39f90e2dc3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_976e8b77ef(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d = False
def fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d(state, local_t2p_l1296_9c730cf0af_0, local_t2p_l1297_92a6578337_1, local_t2p_l1298_908198bfe8_2, local_t2p_l1299_edf5fcfe9a_3, local_t2p_l1300_e1827f414e_4, local_t2p_l1301_92099740ff_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d"
    if not _by_value:
        local_t2p_l1296_9c730cf0af_0 = local_t2p_l1296_9c730cf0af_0._value if not local_t2p_l1296_9c730cf0af_0._state else local_t2p_l1296_9c730cf0af_0.get()
        local_t2p_l1297_92a6578337_1 = local_t2p_l1297_92a6578337_1._value if not local_t2p_l1297_92a6578337_1._state else local_t2p_l1297_92a6578337_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d, unit_27fa1200fdb8, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d = True
    try:
        value_7 = local_t2p_l1297_92a6578337_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_d251c82728
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, "EVALUATING", True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l1297_92a6578337_1
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_17, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_23 = state.global____npm_cache_packages_e149b34141797f1bdf_d251c82728
            value_23 = value_23._value if not value_23._state else value_23.get()
            value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, "EVALUATING", True)
            local_t2p_l1302_fa0bc6be84_24 = value_24
            value_26 = local_t2p_l1297_92a6578337_1
            value_27 = local_t2p_l1302_fa0bc6be84_24
            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_27, True)
            value_29 = local_t2p_l1302_fa0bc6be84_24
            value_30 = value_29
            value_31 = value_30
            value_32 = local_t2p_l1296_9c730cf0af_0
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_34 = _Vector([], 0)
            local_t2p_l1303_885e366366_34 = _Cell(value_34)
            value_36 = local_t2p_l1303_885e366366_34
            value_37 = value_36
            value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_32, value_33, value_37, "getter", True, True)
            local_t2p_l1304_72c49bd72d_38 = value_38
            value_40 = local_t2p_l1297_92a6578337_1
            value_41 = local_t2p_l1304_72c49bd72d_38
            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_40, value_41, True)
            value_43 = local_t2p_l1304_72c49bd72d_38
            value_44 = value_43
            value_45 = value_44
        else:
            pass
        value_46 = local_t2p_l1297_92a6578337_1
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        return value_47
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_48
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74e6932584 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74e6932584(state, local_t2p_l1333_9295fcca58_0, local_t2p_l1334_c303ee934b_1, local_t2p_l1335_3202cb875a_2, local_t2p_l1336_2c2947d66e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74e6932584"
    if not _by_value:
        local_t2p_l1333_9295fcca58_0 = local_t2p_l1333_9295fcca58_0._value if not local_t2p_l1333_9295fcca58_0._state else local_t2p_l1333_9295fcca58_0.get()
        local_t2p_l1334_c303ee934b_1 = local_t2p_l1334_c303ee934b_1._value if not local_t2p_l1334_c303ee934b_1._state else local_t2p_l1334_c303ee934b_1.get()
        local_t2p_l1336_2c2947d66e_3 = local_t2p_l1336_2c2947d66e_3._value if not local_t2p_l1336_2c2947d66e_3._state else local_t2p_l1336_2c2947d66e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74e6932584, unit_51fda80c043a, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74e6932584:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74e6932584 = True
    try:
        value_5 = local_t2p_l1334_c303ee934b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1336_2c2947d66e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1333_9295fcca58_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1336_2c2947d66e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1336_2c2947d66e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1336_2c2947d66e_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_673534484a(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a(state, local_t2p_l1400_13202c67ed_0, local_t2p_l1401_297f19986d_1, local_t2p_l1402_bacab908d2_2, local_t2p_l1403_a9d081a42f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a"
    if not _by_value:
        local_t2p_l1400_13202c67ed_0 = local_t2p_l1400_13202c67ed_0._value if not local_t2p_l1400_13202c67ed_0._state else local_t2p_l1400_13202c67ed_0.get()
        local_t2p_l1401_297f19986d_1 = local_t2p_l1401_297f19986d_1._value if not local_t2p_l1401_297f19986d_1._state else local_t2p_l1401_297f19986d_1.get()
        local_t2p_l1403_a9d081a42f_3 = local_t2p_l1403_a9d081a42f_3._value if not local_t2p_l1403_a9d081a42f_3._state else local_t2p_l1403_a9d081a42f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a, unit_51fda80c043a, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a = True
    try:
        value_5 = local_t2p_l1403_a9d081a42f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1400_13202c67ed_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1401_297f19986d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1403_a9d081a42f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1403_a9d081a42f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_cad842aa6b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_289392b10f = False
def fn____npm_cache_packages_e149b34141797f1bdf_289392b10f(state, local_t2p_l1436_130cf73c22_0, local_t2p_l1437_9a268fad33_1, local_t2p_l1438_abc0c0ef06_2, local_t2p_l1439_1cd52adf1f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_289392b10f"
    if not _by_value:
        local_t2p_l1436_130cf73c22_0 = local_t2p_l1436_130cf73c22_0._value if not local_t2p_l1436_130cf73c22_0._state else local_t2p_l1436_130cf73c22_0.get()
        local_t2p_l1437_9a268fad33_1 = local_t2p_l1437_9a268fad33_1._value if not local_t2p_l1437_9a268fad33_1._state else local_t2p_l1437_9a268fad33_1.get()
        local_t2p_l1439_1cd52adf1f_3 = local_t2p_l1439_1cd52adf1f_3._value if not local_t2p_l1439_1cd52adf1f_3._state else local_t2p_l1439_1cd52adf1f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_289392b10f, unit_51fda80c043a, unit_71a4a3d5067f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_289392b10f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_289392b10f = True
    try:
        value_5 = local_t2p_l1439_1cd52adf1f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1436_130cf73c22_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1437_9a268fad33_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1439_1cd52adf1f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_9470cffecf(state, value_6, value_8, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271(state, local_t2p_l1594_3dcc330c67_0, local_t2p_l1595_1da9b876fe_1, local_t2p_l1596_c4e2ed7e59_2, local_t2p_l1597_81ec187a82_3, local_t2p_l1598_3960fbc2a8_4, local_t2p_l1599_184872641d_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271"
    if not _by_value:
        local_t2p_l1594_3dcc330c67_0 = local_t2p_l1594_3dcc330c67_0._value if not local_t2p_l1594_3dcc330c67_0._state else local_t2p_l1594_3dcc330c67_0.get()
        local_t2p_l1595_1da9b876fe_1 = local_t2p_l1595_1da9b876fe_1._value if not local_t2p_l1595_1da9b876fe_1._state else local_t2p_l1595_1da9b876fe_1.get()
        local_t2p_l1596_c4e2ed7e59_2 = local_t2p_l1596_c4e2ed7e59_2._value if not local_t2p_l1596_c4e2ed7e59_2._state else local_t2p_l1596_c4e2ed7e59_2.get()
        local_t2p_l1597_81ec187a82_3 = local_t2p_l1597_81ec187a82_3._value if not local_t2p_l1597_81ec187a82_3._state else local_t2p_l1597_81ec187a82_3.get()
        local_t2p_l1598_3960fbc2a8_4 = local_t2p_l1598_3960fbc2a8_4._value if not local_t2p_l1598_3960fbc2a8_4._state else local_t2p_l1598_3960fbc2a8_4.get()
        local_t2p_l1599_184872641d_5 = local_t2p_l1599_184872641d_5._value if not local_t2p_l1599_184872641d_5._state else local_t2p_l1599_184872641d_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271, unit_51fda80c043a, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271 = True
    try:
        value_7 = local_t2p_l1594_3dcc330c67_0
        value_8 = local_t2p_l1595_1da9b876fe_1
        value_9 = local_t2p_l1599_184872641d_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1596_c4e2ed7e59_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1597_81ec187a82_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1598_3960fbc2a8_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1599_184872641d_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1599_184872641d_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9(state, local_t2p_l1745_aac493346b_0, local_t2p_l1746_0f8e5d6a4a_1, local_t2p_l1747_13cc937230_2, local_t2p_l1748_bf64237973_3, local_t2p_l1749_56fde570e9_4, local_t2p_l1750_e488db930d_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9"
    if not _by_value:
        local_t2p_l1745_aac493346b_0 = local_t2p_l1745_aac493346b_0._value if not local_t2p_l1745_aac493346b_0._state else local_t2p_l1745_aac493346b_0.get()
        local_t2p_l1746_0f8e5d6a4a_1 = local_t2p_l1746_0f8e5d6a4a_1._value if not local_t2p_l1746_0f8e5d6a4a_1._state else local_t2p_l1746_0f8e5d6a4a_1.get()
        local_t2p_l1747_13cc937230_2 = local_t2p_l1747_13cc937230_2._value if not local_t2p_l1747_13cc937230_2._state else local_t2p_l1747_13cc937230_2.get()
        local_t2p_l1748_bf64237973_3 = local_t2p_l1748_bf64237973_3._value if not local_t2p_l1748_bf64237973_3._state else local_t2p_l1748_bf64237973_3.get()
        local_t2p_l1750_e488db930d_5 = local_t2p_l1750_e488db930d_5._value if not local_t2p_l1750_e488db930d_5._state else local_t2p_l1750_e488db930d_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9, unit_51fda80c043a, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9 = True
    try:
        value_7 = local_t2p_l1745_aac493346b_0
        value_8 = local_t2p_l1746_0f8e5d6a4a_1
        value_9 = local_t2p_l1750_e488db930d_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1747_13cc937230_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1748_bf64237973_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1750_e488db930d_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1750_e488db930d_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_857b062dc1(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a(state, local_t2p_l2064_4787004fb5_0, local_t2p_l2065_f818bd569b_1, local_t2p_l2066_d5a66c5a64_2, local_t2p_l2067_d8eca857ac_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a"
    if not _by_value:
        local_t2p_l2064_4787004fb5_0 = local_t2p_l2064_4787004fb5_0._value if not local_t2p_l2064_4787004fb5_0._state else local_t2p_l2064_4787004fb5_0.get()
        local_t2p_l2065_f818bd569b_1 = local_t2p_l2065_f818bd569b_1._value if not local_t2p_l2065_f818bd569b_1._state else local_t2p_l2065_f818bd569b_1.get()
        local_t2p_l2067_d8eca857ac_3 = local_t2p_l2067_d8eca857ac_3._value if not local_t2p_l2067_d8eca857ac_3._state else local_t2p_l2067_d8eca857ac_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a, unit_51fda80c043a, unit_72f18560c671
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a = True
    try:
        value_5 = local_t2p_l2065_f818bd569b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2067_d8eca857ac_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2064_4787004fb5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2067_d8eca857ac_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_bbc14ca752(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25, unit_72f18560c671, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:2436", "defineLazy", 3.0, "function defineLazy(object, key, getter) {\n    let value = undefined;\n    Object.defineProperty(object, key, {\n        get() {\n            if (value === EVALUATING) {\n                // Circular reference detected, return undefined to break the cycle\n                return undefined;\n            }\n            if (value === undefined) {\n                value = EVALUATING;\n                value = getter();\n            }\n            return value;\n        },\n        set(v) {\n            Object.defineProperty(object, key, {\n                value: v,\n                // configurable: true,\n            });\n            // object[key] = v;\n        },\n        configurable: true,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6(state, local_t2p_l2112_efb6af0976_0, local_t2p_l2113_72e716c4eb_1, local_t2p_l2114_3c49b0c4ba_2, local_t2p_l2115_20f3613a15_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6"
    if not _by_value:
        local_t2p_l2112_efb6af0976_0 = local_t2p_l2112_efb6af0976_0._value if not local_t2p_l2112_efb6af0976_0._state else local_t2p_l2112_efb6af0976_0.get()
        local_t2p_l2113_72e716c4eb_1 = local_t2p_l2113_72e716c4eb_1._value if not local_t2p_l2113_72e716c4eb_1._state else local_t2p_l2113_72e716c4eb_1.get()
        local_t2p_l2115_20f3613a15_3 = local_t2p_l2115_20f3613a15_3._value if not local_t2p_l2115_20f3613a15_3._state else local_t2p_l2115_20f3613a15_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6, unit_51fda80c043a, unit_62b9d80a1bba
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6 = True
    try:
        value_5 = local_t2p_l2113_72e716c4eb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2115_20f3613a15_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2112_efb6af0976_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2115_20f3613a15_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_aefc636950(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38(state, local_t2p_l2120_0c71126b93_0, local_t2p_l2121_c76f1d3870_1, local_t2p_l2122_6c96736bc2_2, local_t2p_l2123_8a9aa65f75_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38"
    if not _by_value:
        local_t2p_l2120_0c71126b93_0 = local_t2p_l2120_0c71126b93_0._value if not local_t2p_l2120_0c71126b93_0._state else local_t2p_l2120_0c71126b93_0.get()
        local_t2p_l2121_c76f1d3870_1 = local_t2p_l2121_c76f1d3870_1._value if not local_t2p_l2121_c76f1d3870_1._state else local_t2p_l2121_c76f1d3870_1.get()
        local_t2p_l2123_8a9aa65f75_3 = local_t2p_l2123_8a9aa65f75_3._value if not local_t2p_l2123_8a9aa65f75_3._state else local_t2p_l2123_8a9aa65f75_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38, unit_51fda80c043a, unit_62b9d80a1bba
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38 = True
    try:
        value_5 = local_t2p_l2121_c76f1d3870_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2123_8a9aa65f75_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2120_0c71126b93_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2123_8a9aa65f75_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_eec63efd72(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c, unit_73e301235121, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:17043", "safeExtend", 2.0, "function safeExtend(schema, shape) {\n    if (!isPlainObject(shape)) {\n        throw new Error(\"Invalid input to safeExtend: expected a plain object\");\n    }\n    return clone(schema, mergeDefs(schema._zod.def, { shape: extended(schema, shape) }));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406 = False
def fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406(state, local_t2p_l2188_503b36c4b5_0, local_t2p_l2189_c95ce782d4_1, local_t2p_l2190_68946f6079_2, local_t2p_l2191_fdd3f9dae6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406"
    if not _by_value:
        local_t2p_l2188_503b36c4b5_0 = local_t2p_l2188_503b36c4b5_0._value if not local_t2p_l2188_503b36c4b5_0._state else local_t2p_l2188_503b36c4b5_0.get()
        local_t2p_l2189_c95ce782d4_1 = local_t2p_l2189_c95ce782d4_1._value if not local_t2p_l2189_c95ce782d4_1._state else local_t2p_l2189_c95ce782d4_1.get()
        local_t2p_l2191_fdd3f9dae6_3 = local_t2p_l2191_fdd3f9dae6_3._value if not local_t2p_l2191_fdd3f9dae6_3._state else local_t2p_l2191_fdd3f9dae6_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406, unit_178ba6e42234, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406 = True
    try:
        value_5 = local_t2p_l2189_c95ce782d4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2191_fdd3f9dae6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2188_503b36c4b5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2191_fdd3f9dae6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2191_fdd3f9dae6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2191_fdd3f9dae6_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_3800b6ad9a(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56(state, local_t2p_l2204_b1cee2ea92_0, local_t2p_l2205_6b8e7f2aa9_1, local_t2p_l2206_50b2a06aa9_2, local_t2p_l2207_7e6b794f58_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56"
    if not _by_value:
        local_t2p_l2204_b1cee2ea92_0 = local_t2p_l2204_b1cee2ea92_0._value if not local_t2p_l2204_b1cee2ea92_0._state else local_t2p_l2204_b1cee2ea92_0.get()
        local_t2p_l2205_6b8e7f2aa9_1 = local_t2p_l2205_6b8e7f2aa9_1._value if not local_t2p_l2205_6b8e7f2aa9_1._state else local_t2p_l2205_6b8e7f2aa9_1.get()
        local_t2p_l2207_7e6b794f58_3 = local_t2p_l2207_7e6b794f58_3._value if not local_t2p_l2207_7e6b794f58_3._state else local_t2p_l2207_7e6b794f58_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56, unit_51fda80c043a, unit_b64f2ca93958
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56 = True
    try:
        value_5 = local_t2p_l2205_6b8e7f2aa9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2207_7e6b794f58_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2204_b1cee2ea92_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2207_7e6b794f58_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_882bbb08cb(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0e9ae3bef3
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Cached", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "BIGINT_FORMAT_RANGES", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb = False
def fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb = True
    try:
        value_1 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_f9cb2a80d9(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
