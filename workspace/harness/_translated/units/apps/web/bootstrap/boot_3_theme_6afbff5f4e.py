# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6 = False
def fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6(state) -> None:
    "Generated function: fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6"
    global _linked_fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_boot_3_theme_mjs_t2p_call_1____1471f7a433(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_boot_3_theme_mjs_t2p_call_1____1471f7a433, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_call_1____1471f7a433), (state, ))
        value_2 = value_1()
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n  const preference = \"system\"\n  const systemDark = preference === 'system'\n    && typeof matchMedia !== 'undefined'\n    && matchMedia('(prefers-color-scheme: dark)').matches\n  const dark = preference === 'dark' || systemDark\n  document.documentElement.dataset.dsThemeSource = preference\n  document.body.toggleAttribute('data-ds-dark-theme', dark)\n  document.body.style.setProperty(\"--dsh-content-font-size\", \"14px\")\n  document.body.style.setProperty(\"--dsh-code-font-size\", \"11px\")\n  document.body.style.setProperty(\"--dsh-terminal-font-size\", \"13px\")\n}", False, True, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = _Vector([], 0)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = value_7
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_3, value_4, value_8, "", False, True)
        return None
    except _Return as returned:
        return returned.value

def fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4(state) -> None:
    "Generated function: fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4"
    try:
        value_1 = fn_boot_3_theme_mjs_t2p_top_0____113b6a24f6(state)
        local_t2p_l2_2f5406a576_1 = value_1
        return None
    except _Return as returned:
        return returned.value

def fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf = False
def fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf(state) -> None:
    "Generated function: fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf"
    global _linked_fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_3_theme_mjs_t2p_module_evaluate____496249ebaf = True
    try:
        value_1 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

def fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l4_683efe3e44_1 = _Cell(value_1)
        value_3 = local_t2p_l4_683efe3e44_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l5_b0cb50bf84_1 = _Cell(value_1)
        value_3 = local_t2p_l5_b0cb50bf84_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16 = False
def fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2):
    "Generated function: fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16"
    global _linked_fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "preference", False, True)
        local_t2p_l9_48b1474cb7_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "systemDark", False, True)
        local_t2p_l10_bfb1783f2d_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dark", False, True)
        local_t2p_l11_3de17e38ad_8 = value_8
        value_10 = local_t2p_l9_48b1474cb7_4
        value_11 = "system"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12, True)
        value_14 = local_t2p_l10_bfb1783f2d_6
        value_15 = local_t2p_l9_48b1474cb7_4
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = "system"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_16, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        local_t2p_l12_ce5cecb714_21 = _Cell(value_21)
        while True:
            value_23 = True
            if not value_23:
                break
            try:
                value_24 = local_t2p_l12_ce5cecb714_21._value if not local_t2p_l12_ce5cecb714_21._state else local_t2p_l12_ce5cecb714_21.get()
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
                if value_25:
                    value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "matchMedia", True, True)
                    value_27 = value_26
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                    value_29 = "undefined"
                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                    value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_30, True)
                    value_32 = not (value_31)
                    value_33 = value_32
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                    local_t2p_l12_ce5cecb714_21._value = value_34
                    local_t2p_l12_ce5cecb714_21._state = 0
                else:
                    raise _Break()
                value_35 = local_t2p_l12_ce5cecb714_21._value if not local_t2p_l12_ce5cecb714_21._state else local_t2p_l12_ce5cecb714_21.get()
                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
                if value_36:
                    value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "matchMedia", True, True)
                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_39 = "(prefers-color-scheme: dark)"
                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                    value_41 = _Cell(value_40)
                    value_42 = _Vector([value_41], 1)
                    local_t2p_l13_7c5e0b83ce_42 = _Cell(value_42)
                    value_44 = local_t2p_l13_7c5e0b83ce_42
                    value_45 = value_44
                    value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_37, value_38, value_45, "matchMedia", True, True)
                    value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "matches", True)
                    local_t2p_l12_ce5cecb714_21._value = value_47
                    local_t2p_l12_ce5cecb714_21._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_48 = local_t2p_l12_ce5cecb714_21._value if not local_t2p_l12_ce5cecb714_21._state else local_t2p_l12_ce5cecb714_21.get()
        value_49 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_49, True)
        value_51 = local_t2p_l11_3de17e38ad_8
        value_52 = local_t2p_l9_48b1474cb7_4
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
        value_54 = "dark"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_53, value_55, True)
        value_57 = value_56
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
        local_t2p_l14_1e0578a88a_58 = value_58
        value_60 = local_t2p_l14_1e0578a88a_58
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
        if value_61:
            value_63 = local_t2p_l14_1e0578a88a_58
            value_62 = value_63
        else:
            value_64 = local_t2p_l10_bfb1783f2d_6
            value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
            value_62 = value_65
        value_66 = value_62
        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_66, True)
        value_68 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "document", True, True)
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "documentElement", True)
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_69, "dataset", True)
        local_t2p_l15_c11a0aeb31_70 = value_70
        value_72 = "dsThemeSource"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        local_t2p_l16_0ee134e0ea_73 = value_73
        value_75 = local_t2p_l9_48b1474cb7_4
        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
        local_t2p_l17_abcbcd630c_76 = value_76
        value_78 = local_t2p_l15_c11a0aeb31_70
        value_79 = local_t2p_l16_0ee134e0ea_73
        value_80 = local_t2p_l17_abcbcd630c_76
        value_81 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_78, value_79, value_80, True, True)
        value_82 = local_t2p_l17_abcbcd630c_76
        value_83 = value_82
        value_84 = value_83
        value_85 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "document", True, True)
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "body", True)
        local_t2p_l18_8601e4b9fd_86 = value_86
        value_88 = local_t2p_l18_8601e4b9fd_86
        value_89 = "toggleAttribute"
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_88, value_90, True)
        local_t2p_l19_4c1a73dcb3_91 = value_91
        value_93 = local_t2p_l18_8601e4b9fd_86
        value_94 = local_t2p_l19_4c1a73dcb3_91
        value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_93, value_94, True)
        local_t2p_l20_414de710bd_95 = value_95
        value_97 = local_t2p_l20_414de710bd_95
        value_98 = local_t2p_l18_8601e4b9fd_86
        value_99 = local_t2p_l19_4c1a73dcb3_91
        value_100 = "data-ds-dark-theme"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        value_102 = _Cell(value_101)
        value_103 = local_t2p_l11_3de17e38ad_8
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        value_105 = _Cell(value_104)
        value_106 = _Vector([value_102, value_105], 2)
        local_t2p_l21_5df930dc86_106 = _Cell(value_106)
        value_108 = local_t2p_l21_5df930dc86_106
        value_109 = value_108
        value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_97, value_98, value_99, value_109, True)
        value_111 = value_110
        value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "document", True, True)
        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_112, "body", True)
        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_113, "style", True)
        local_t2p_l22_ac72df1520_114 = value_114
        value_116 = local_t2p_l22_ac72df1520_114
        value_117 = "setProperty"
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
        value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_116, value_118, True)
        local_t2p_l23_70c7383ef8_119 = value_119
        value_121 = local_t2p_l22_ac72df1520_114
        value_122 = local_t2p_l23_70c7383ef8_119
        value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_121, value_122, True)
        local_t2p_l24_80c640f929_123 = value_123
        value_125 = local_t2p_l24_80c640f929_123
        value_126 = local_t2p_l22_ac72df1520_114
        value_127 = local_t2p_l23_70c7383ef8_119
        value_128 = "--dsh-content-font-size"
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
        value_130 = _Cell(value_129)
        value_131 = "14px"
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
        value_133 = _Cell(value_132)
        value_134 = _Vector([value_130, value_133], 2)
        local_t2p_l25_e68f9c066f_134 = _Cell(value_134)
        value_136 = local_t2p_l25_e68f9c066f_134
        value_137 = value_136
        value_138 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_125, value_126, value_127, value_137, True)
        value_139 = value_138
        value_140 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "document", True, True)
        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, "body", True)
        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_141, "style", True)
        local_t2p_l26_3953cfda15_142 = value_142
        value_144 = local_t2p_l26_3953cfda15_142
        value_145 = "setProperty"
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
        value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_144, value_146, True)
        local_t2p_l27_bbe1d21ecf_147 = value_147
        value_149 = local_t2p_l26_3953cfda15_142
        value_150 = local_t2p_l27_bbe1d21ecf_147
        value_151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_149, value_150, True)
        local_t2p_l28_fa5f01525c_151 = value_151
        value_153 = local_t2p_l28_fa5f01525c_151
        value_154 = local_t2p_l26_3953cfda15_142
        value_155 = local_t2p_l27_bbe1d21ecf_147
        value_156 = "--dsh-code-font-size"
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
        value_158 = _Cell(value_157)
        value_159 = "11px"
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
        value_161 = _Cell(value_160)
        value_162 = _Vector([value_158, value_161], 2)
        local_t2p_l29_4c5d1997b2_162 = _Cell(value_162)
        value_164 = local_t2p_l29_4c5d1997b2_162
        value_165 = value_164
        value_166 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_153, value_154, value_155, value_165, True)
        value_167 = value_166
        value_168 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "document", True, True)
        value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, "body", True)
        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_169, "style", True)
        local_t2p_l30_f4b3324412_170 = value_170
        value_172 = local_t2p_l30_f4b3324412_170
        value_173 = "setProperty"
        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
        value_175 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_172, value_174, True)
        local_t2p_l31_c45a39a612_175 = value_175
        value_177 = local_t2p_l30_f4b3324412_170
        value_178 = local_t2p_l31_c45a39a612_175
        value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_177, value_178, True)
        local_t2p_l32_adacdc6612_179 = value_179
        value_181 = local_t2p_l32_adacdc6612_179
        value_182 = local_t2p_l30_f4b3324412_170
        value_183 = local_t2p_l31_c45a39a612_175
        value_184 = "--dsh-terminal-font-size"
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
        value_186 = _Cell(value_185)
        value_187 = "13px"
        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
        value_189 = _Cell(value_188)
        value_190 = _Vector([value_186, value_189], 2)
        local_t2p_l33_2273933e52_190 = _Cell(value_190)
        value_192 = local_t2p_l33_2273933e52_190
        value_193 = value_192
        value_194 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_181, value_182, value_183, value_193, True)
        value_195 = value_194
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_196
        return None
    except _Return as returned:
        return returned.value

def fn_boot_3_theme_mjs_t2p_call_1____1471f7a433(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, _by_value=False):
    "Generated function: fn_boot_3_theme_mjs_t2p_call_1____1471f7a433"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
        local_t2p_l37_91a9f6584d_3 = local_t2p_l37_91a9f6584d_3._value if not local_t2p_l37_91a9f6584d_3._state else local_t2p_l37_91a9f6584d_3.get()
    try:
        value_5 = local_t2p_l37_91a9f6584d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l34_ff37ecc8ca_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l35_b2aa569bbd_1
        value_10 = _Cell(value_9)
        value_11 = fn_boot_3_theme_mjs_t2p_fn_1____e33bfb3a16(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

def fn_boot_3_theme_mjs_t2p_module_reference_bo_1287c5a4d9(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_reference_bo_1287c5a4d9"
    _leaf_result = None
    value_1 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_boot_3_theme_mjs__initialization_____a80db9f5c7 = False
def fn_boot_3_theme_mjs__initialization_____a80db9f5c7(state) -> None:
    "Generated function: fn_boot_3_theme_mjs__initialization_____a80db9f5c7"
    global _linked_fn_boot_3_theme_mjs__initialization_____a80db9f5c7, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_3_theme_mjs__initialization_____a80db9f5c7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_3_theme_mjs__initialization_____a80db9f5c7 = True
    try:
        value_1 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175(state)
            def clone():
                return value_2()
            return _Function(fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_module_dependencies_91bf5a2175), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4(state)
            def clone():
                return value_4()
            return _Function(fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_module_body____c49c9492c4), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f(state)
            def clone():
                return value_8()
            return _Function(fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_module_exports____441b9b1a3f), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5(state)
            def clone():
                return value_10()
            return _Function(fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5, invoke, clone, state._function_code(fn_boot_3_theme_mjs_t2p_module_imports____12cf10dbb5), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67 = False
def fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67(state):
    "Generated function: fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67"
    global _linked_fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67, unit_fa6768f26563
    if not _linked_fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_boot_3_theme_mjs__initialization_cell____2641d1e730(state) -> None:
    "Generated function: fn_boot_3_theme_mjs__initialization_cell____2641d1e730"
    try:
        value_1 = fn_boot_3_theme_mjs__initialization_____a80db9f5c7(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
