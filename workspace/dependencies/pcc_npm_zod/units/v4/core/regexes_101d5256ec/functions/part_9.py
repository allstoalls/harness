# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_af923ca880 = False
def fn____npm_cache_packages_e149b34141797f1bdf_af923ca880(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_af923ca880"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_3 = local_t2p_l13_7c5e0b83ce_3._value if not local_t2p_l13_7c5e0b83ce_3._state else local_t2p_l13_7c5e0b83ce_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_af923ca880, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_af923ca880:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_af923ca880 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_6 = "^"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l13_7c5e0b83ce_3
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_8, True)
        value_10 = "$"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_9, value_11, True)
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l14_1e0578a88a_15 = _Cell(value_15)
        value_17 = local_t2p_l14_1e0578a88a_15
        value_18 = value_17
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_18, True)
        return value_19
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a8cc102c79 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a8cc102c79(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a8cc102c79"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_3 = local_t2p_l18_8601e4b9fd_3._value if not local_t2p_l18_8601e4b9fd_3._state else local_t2p_l18_8601e4b9fd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8cc102c79, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8cc102c79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8cc102c79 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hhmm", False, True)
        local_t2p_l19_4c1a73dcb3_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "regex", False, True)
        local_t2p_l20_414de710bd_7 = value_7
        value_9 = local_t2p_l19_4c1a73dcb3_5
        value_10 = "(?:[01]\\d|2[0-3]):[0-5]\\d"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11, True)
        value_13 = local_t2p_l20_414de710bd_7
        value_14 = local_t2p_l18_8601e4b9fd_3
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "precision", True)
        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = "number"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_20, True)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_26 = local_t2p_l18_8601e4b9fd_3
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "precision", True)
            value_28 = 1.0
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
            value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_29, True)
            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_27, value_30, True)
            value_32 = value_31
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
            if value_34:
                value_36 = ""
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                value_38 = local_t2p_l19_4c1a73dcb3_5
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_39, True)
                value_41 = ""
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_40, value_42, True)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_37, value_43, True)
                value_35 = value_44
            else:
                value_45 = local_t2p_l18_8601e4b9fd_3
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "precision", True)
                value_47 = 0.0
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_46, value_48, True)
                value_50 = value_49
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
                if value_52:
                    value_54 = ""
                    value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                    value_56 = local_t2p_l19_4c1a73dcb3_5
                    value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
                    value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_57, True)
                    value_59 = ":[0-5]\\d"
                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_58, value_60, True)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_55, value_61, True)
                    value_53 = value_62
                else:
                    value_63 = ""
                    value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                    value_65 = local_t2p_l19_4c1a73dcb3_5
                    value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_66, True)
                    value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_64, value_67, True)
                    value_69 = ":[0-5]\\d\\.\\d{"
                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                    value_71 = local_t2p_l18_8601e4b9fd_3
                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "precision", True)
                    value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_72, True)
                    value_74 = "}"
                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                    value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_73, value_75, True)
                    value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_70, value_76, True)
                    value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_68, value_77, True)
                    value_53 = value_78
                value_35 = value_53
            value_25 = value_35
        else:
            value_79 = local_t2p_l18_8601e4b9fd_3
            value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "seconds", True)
            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_80, True)
            if value_81:
                value_83 = ""
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                value_85 = local_t2p_l19_4c1a73dcb3_5
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_86, True)
                value_88 = ":[0-5]\\d(?:\\.\\d+)?"
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_87, value_89, True)
                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_84, value_90, True)
                value_82 = value_91
            else:
                value_92 = ""
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                value_94 = local_t2p_l19_4c1a73dcb3_5
                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_95, True)
                value_97 = "(?::[0-5]\\d(?:\\.\\d+)?)?"
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_96, value_98, True)
                value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_93, value_99, True)
                value_82 = value_100
            value_25 = value_82
        value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_25, True)
        value_102 = local_t2p_l20_414de710bd_7
        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
        return value_103
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_104
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c34f4d855 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c34f4d855(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c34f4d855"
    if not _by_value:
        local_t2p_l111_90fcc95819_3 = local_t2p_l111_90fcc95819_3._value if not local_t2p_l111_90fcc95819_3._state else local_t2p_l111_90fcc95819_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c34f4d855, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c34f4d855:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c34f4d855 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "regex", False, True)
        local_t2p_l112_d2555c70f0_5 = value_5
        value_7 = local_t2p_l112_d2555c70f0_5
        value_8 = local_t2p_l111_90fcc95819_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_11 = "[\\s\\S]{"
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
            value_13 = local_t2p_l111_90fcc95819_3
            local_t2p_l113_2af19f2002_13 = value_13
            value_15 = local_t2p_l113_2af19f2002_13
            value_16 = value_15.tag
            value_17 = value_16 == 0
            value_18 = value_17
            if not value_17:
                value_19 = local_t2p_l113_2af19f2002_13
                value_20 = value_19.tag
                value_21 = value_20 == 1
                value_18 = value_21
            if value_18:
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_22 = value_23
            else:
                value_24 = local_t2p_l113_2af19f2002_13
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "minimum", True)
                value_22 = value_25
            value_26 = value_22
            local_t2p_l114_c1b047f1d0_26 = value_26
            value_28 = local_t2p_l114_c1b047f1d0_26
            value_29 = value_28.tag
            value_30 = value_29 == 0
            value_31 = value_30
            if not value_30:
                value_32 = local_t2p_l114_c1b047f1d0_26
                value_33 = value_32.tag
                value_34 = value_33 == 1
                value_31 = value_34
            if value_31:
                value_36 = 0.0
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
                value_35 = value_37
            else:
                value_38 = local_t2p_l114_c1b047f1d0_26
                value_35 = value_38
            value_39 = value_35
            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_39, True)
            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_40, True)
            value_42 = ","
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
            value_44 = local_t2p_l111_90fcc95819_3
            local_t2p_l115_7d3eede67d_44 = value_44
            value_46 = local_t2p_l115_7d3eede67d_44
            value_47 = value_46.tag
            value_48 = value_47 == 0
            value_49 = value_48
            if not value_48:
                value_50 = local_t2p_l115_7d3eede67d_44
                value_51 = value_50.tag
                value_52 = value_51 == 1
                value_49 = value_52
            if value_49:
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_53 = value_54
            else:
                value_55 = local_t2p_l115_7d3eede67d_44
                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "maximum", True)
                value_53 = value_56
            value_57 = value_53
            local_t2p_l116_1b5eaeac14_57 = value_57
            value_59 = local_t2p_l116_1b5eaeac14_57
            value_60 = value_59.tag
            value_61 = value_60 == 0
            value_62 = value_61
            if not value_61:
                value_63 = local_t2p_l116_1b5eaeac14_57
                value_64 = value_63.tag
                value_65 = value_64 == 1
                value_62 = value_65
            if value_62:
                value_67 = ""
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                value_66 = value_68
            else:
                value_69 = local_t2p_l116_1b5eaeac14_57
                value_66 = value_69
            value_70 = value_66
            value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_70, True)
            value_72 = "}"
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_71, value_73, True)
            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_43, value_74, True)
            value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_41, value_75, True)
            value_10 = value_76
        else:
            value_77 = "[\\s\\S]*"
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
            value_10 = value_78
        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_10, True)
        value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_81 = "^"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = local_t2p_l112_d2555c70f0_5
        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
        value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_84, True)
        value_86 = "$"
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_85, value_87, True)
        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_88, True)
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_90], 1)
        local_t2p_l117_eddef7ff3e_91 = _Cell(value_91)
        value_93 = local_t2p_l117_eddef7ff3e_91
        value_94 = value_93
        value_95 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_80, value_94, True)
        return value_95
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_96
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8cc5c79886 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8cc5c79886(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8cc5c79886"
    if not _by_value:
        local_t2p_l130_57da4bd172_0 = local_t2p_l130_57da4bd172_0._value if not local_t2p_l130_57da4bd172_0._state else local_t2p_l130_57da4bd172_0.get()
        local_t2p_l131_8161343142_1 = local_t2p_l131_8161343142_1._value if not local_t2p_l131_8161343142_1._state else local_t2p_l131_8161343142_1.get()
        local_t2p_l133_93c8fd8dd5_3 = local_t2p_l133_93c8fd8dd5_3._value if not local_t2p_l133_93c8fd8dd5_3._state else local_t2p_l133_93c8fd8dd5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8cc5c79886, unit_51fda80c043a, unit_9418e6777684
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8cc5c79886:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_c as unit_9418e6777684
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8cc5c79886 = True
    try:
        value_5 = local_t2p_l131_8161343142_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l133_93c8fd8dd5_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l130_57da4bd172_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l133_93c8fd8dd5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_48c2205b3f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e85fa6c876 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e85fa6c876(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e85fa6c876"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e85fa6c876, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e85fa6c876:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e85fa6c876 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7eefe2ad5c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5e4e43d213 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5e4e43d213(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5e4e43d213"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e4e43d213, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e4e43d213:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e4e43d213 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bc813496c6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e8dd38450 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e8dd38450(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e8dd38450"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e8dd38450, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e8dd38450:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e8dd38450 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_52a3fd4cf7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_67b40855c0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_67b40855c0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_67b40855c0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_67b40855c0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_67b40855c0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_67b40855c0 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "unicodeEmail", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_031b94749d = False
def fn____npm_cache_packages_e149b34141797f1bdf_031b94749d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_031b94749d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_031b94749d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_031b94749d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_031b94749d = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "idnEmail", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3dbaaf0ab0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3dbaaf0ab0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3dbaaf0ab0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3dbaaf0ab0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3dbaaf0ab0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3dbaaf0ab0 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "string", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2545257b58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2545257b58(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2545257b58"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2545257b58, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2545257b58:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2545257b58 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "md5_base64", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
