# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba"
    if not _by_value:
        local_t2p_l505_c54c4e8bce_0 = local_t2p_l505_c54c4e8bce_0._value if not local_t2p_l505_c54c4e8bce_0._state else local_t2p_l505_c54c4e8bce_0.get()
        local_t2p_l506_edb8dfdf9f_1 = local_t2p_l506_edb8dfdf9f_1._value if not local_t2p_l506_edb8dfdf9f_1._state else local_t2p_l506_edb8dfdf9f_1.get()
        local_t2p_l508_c00033ee7a_3 = local_t2p_l508_c00033ee7a_3._value if not local_t2p_l508_c00033ee7a_3._state else local_t2p_l508_c00033ee7a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba, unit_51fda80c043a, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba = True
    try:
        value_5 = local_t2p_l508_c00033ee7a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l505_c54c4e8bce_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l506_edb8dfdf9f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l508_c00033ee7a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l508_c00033ee7a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_8f1d27a328(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_970746c636 = False
def fn____npm_cache_packages_e149b34141797f1bdf_970746c636(state, local_t2p_l558_a50ee4c0e6_0, local_t2p_l559_2c535902bc_1, local_t2p_l560_5d6fc149fa_2, local_t2p_l561_b018810c9d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_970746c636"
    if not _by_value:
        local_t2p_l558_a50ee4c0e6_0 = local_t2p_l558_a50ee4c0e6_0._value if not local_t2p_l558_a50ee4c0e6_0._state else local_t2p_l558_a50ee4c0e6_0.get()
        local_t2p_l559_2c535902bc_1 = local_t2p_l559_2c535902bc_1._value if not local_t2p_l559_2c535902bc_1._state else local_t2p_l559_2c535902bc_1.get()
        local_t2p_l561_b018810c9d_3 = local_t2p_l561_b018810c9d_3._value if not local_t2p_l561_b018810c9d_3._state else local_t2p_l561_b018810c9d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_970746c636, unit_51fda80c043a, unit_edb8ce5ab22d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_970746c636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_3 as unit_edb8ce5ab22d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_970746c636 = True
    try:
        value_5 = local_t2p_l561_b018810c9d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l558_a50ee4c0e6_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l559_2c535902bc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l561_b018810c9d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l561_b018810c9d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b = False
def fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b(state, local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2, local_t2p_l585_ac66cdd81c_3, local_t2p_l586_d888c7611e_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b"
    if not _by_value:
        local_t2p_l585_ac66cdd81c_3 = local_t2p_l585_ac66cdd81c_3._value if not local_t2p_l585_ac66cdd81c_3._state else local_t2p_l585_ac66cdd81c_3.get()
        local_t2p_l586_d888c7611e_4 = local_t2p_l586_d888c7611e_4._value if not local_t2p_l586_d888c7611e_4._state else local_t2p_l586_d888c7611e_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b, unit_0ff292b212bb, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_cefc3c3dba
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "narrowBoth", True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l585_ac66cdd81c_3
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l586_d888c7611e_4
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "size", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_10, value_13], 2)
        local_t2p_l587_ef53ba7415_14 = _Cell(value_14)
        value_16 = local_t2p_l587_ef53ba7415_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_17, "narrowBoth", True, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1(state, local_t2p_l592_8741627745_0, local_t2p_l593_49880a0aff_1, local_t2p_l594_2eb9e74e20_2, local_t2p_l595_702cd2a90c_3, local_t2p_l596_a29b823e1a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1"
    if not _by_value:
        local_t2p_l595_702cd2a90c_3 = local_t2p_l595_702cd2a90c_3._value if not local_t2p_l595_702cd2a90c_3._state else local_t2p_l595_702cd2a90c_3.get()
        local_t2p_l596_a29b823e1a_4 = local_t2p_l596_a29b823e1a_4._value if not local_t2p_l596_a29b823e1a_4._state else local_t2p_l596_a29b823e1a_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1, unit_0ff292b212bb, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_fa2a2f4bda
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "setFormat", True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l595_702cd2a90c_3
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l596_a29b823e1a_4
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "format", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_10, value_13], 2)
        local_t2p_l597_1c17ea01e4_14 = _Cell(value_14)
        value_16 = local_t2p_l597_1c17ea01e4_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_17, "setFormat", True, True)
        value_19 = local_t2p_l596_a29b823e1a_4
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "pattern", True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_97dddb85d6
            value_22 = value_22._value if not value_22._state else value_22.get()
            value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, "addPattern", True)
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = local_t2p_l595_702cd2a90c_3
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l596_a29b823e1a_4
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "pattern", True)
            value_29 = _Cell(value_28)
            value_30 = _Vector([value_26, value_29], 2)
            local_t2p_l598_9c43c683aa_30 = _Cell(value_30)
            value_32 = local_t2p_l598_9c43c683aa_30
            value_33 = value_32
            value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_33, "addPattern", True, True)
        else:
            pass
        value_35 = local_t2p_l596_a29b823e1a_4
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "format", True)
        value_37 = "base64"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_36, value_38, True)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
        local_t2p_l599_5709d435a3_41 = value_41
        value_43 = local_t2p_l599_5709d435a3_41
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        if value_44:
            value_46 = local_t2p_l599_5709d435a3_41
            value_45 = value_46
        else:
            value_47 = local_t2p_l596_a29b823e1a_4
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "format", True)
            value_49 = "base64url"
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
            value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_48, value_50, True)
            value_52 = value_51
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
            value_45 = value_53
        value_54 = value_45
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54, True)
        if value_55:
            value_56 = local_t2p_l595_702cd2a90c_3
            local_t2p_l600_fe6a3b0fe8_56 = value_56
            value_58 = "contentEncoding"
            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
            local_t2p_l601_17bd24895f_59 = value_59
            value_61 = local_t2p_l596_a29b823e1a_4
            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "format", True)
            local_t2p_l602_35ad8f350d_62 = value_62
            value_64 = local_t2p_l600_fe6a3b0fe8_56
            value_65 = local_t2p_l601_17bd24895f_59
            value_66 = local_t2p_l602_35ad8f350d_62
            value_67 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_64, value_65, value_66, True, True)
            value_68 = local_t2p_l602_35ad8f350d_62
            value_69 = value_68
            value_70 = value_69
        else:
            pass
        value_71 = local_t2p_l596_a29b823e1a_4
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "local", True)
        local_t2p_l603_659002e41b_72 = value_72
        value_74 = local_t2p_l603_659002e41b_72
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
        if value_75:
            value_77 = local_t2p_l603_659002e41b_72
            value_76 = value_77
        else:
            value_78 = local_t2p_l596_a29b823e1a_4
            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "precision", True)
            value_80 = 1.0
            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_80,))
            value_82 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_81, True)
            value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_79, value_82, True)
            value_84 = value_83
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
            value_76 = value_85
        value_86 = value_76
        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_86, True)
        if value_87:
            value_88 = local_t2p_l595_702cd2a90c_3
            local_t2p_l604_5c73495b6a_88 = value_88
            value_90 = "laxFormat"
            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
            local_t2p_l605_f3210bc4db_91 = value_91
            value_93 = True
            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
            local_t2p_l606_548bfca67e_94 = value_94
            value_96 = local_t2p_l604_5c73495b6a_88
            value_97 = local_t2p_l605_f3210bc4db_91
            value_98 = local_t2p_l606_548bfca67e_94
            value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_96, value_97, value_98, True, True)
            value_100 = local_t2p_l606_548bfca67e_94
            value_101 = value_100
            value_102 = value_101
        else:
            pass
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_103
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_58941a1691 = False
def fn____npm_cache_packages_e149b34141797f1bdf_58941a1691(state, local_t2p_l924_90476d8159_0, local_t2p_l925_62f5dd8f2e_1, local_t2p_l926_b296909323_2, local_t2p_l927_7bd715d3ff_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_58941a1691"
    if not _by_value:
        local_t2p_l924_90476d8159_0 = local_t2p_l924_90476d8159_0._value if not local_t2p_l924_90476d8159_0._state else local_t2p_l924_90476d8159_0.get()
        local_t2p_l925_62f5dd8f2e_1 = local_t2p_l925_62f5dd8f2e_1._value if not local_t2p_l925_62f5dd8f2e_1._state else local_t2p_l925_62f5dd8f2e_1.get()
        local_t2p_l927_7bd715d3ff_3 = local_t2p_l927_7bd715d3ff_3._value if not local_t2p_l927_7bd715d3ff_3._state else local_t2p_l927_7bd715d3ff_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_58941a1691, unit_51fda80c043a, unit_d7b99a5941fd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_58941a1691:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_58941a1691 = True
    try:
        value_5 = local_t2p_l927_7bd715d3ff_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l924_90476d8159_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l925_62f5dd8f2e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l927_7bd715d3ff_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l927_7bd715d3ff_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l927_7bd715d3ff_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l927_7bd715d3ff_3
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 3.0, True)
        value_22 = _Cell(value_21)
        value_23 = unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_37011c14fa(state, value_6, value_8, value_10, value_13, value_16, value_19, value_22)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc = False
def fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc(state, local_t2p_l1625_475a7b3033_0, local_t2p_l1626_4b7331ba58_1, local_t2p_l1627_840b758a66_2, local_t2p_l1628_92e2eb1007_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc"
    if not _by_value:
        local_t2p_l1625_475a7b3033_0 = local_t2p_l1625_475a7b3033_0._value if not local_t2p_l1625_475a7b3033_0._state else local_t2p_l1625_475a7b3033_0.get()
        local_t2p_l1626_4b7331ba58_1 = local_t2p_l1626_4b7331ba58_1._value if not local_t2p_l1626_4b7331ba58_1._state else local_t2p_l1626_4b7331ba58_1.get()
        local_t2p_l1628_92e2eb1007_3 = local_t2p_l1628_92e2eb1007_3._value if not local_t2p_l1628_92e2eb1007_3._state else local_t2p_l1628_92e2eb1007_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc, unit_51fda80c043a, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc = True
    try:
        value_5 = local_t2p_l1628_92e2eb1007_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1625_475a7b3033_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1626_4b7331ba58_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1628_92e2eb1007_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_d5bd8a8340(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_094010beaf = False
def fn____npm_cache_packages_e149b34141797f1bdf_094010beaf(state, local_t2p_l1652_9702237bc9_0, local_t2p_l1653_8a65f493a7_1, local_t2p_l1654_2f434f69d8_2, local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_094010beaf"
    if not _by_value:
        local_t2p_l1655_2e621b3027_3 = local_t2p_l1655_2e621b3027_3._value if not local_t2p_l1655_2e621b3027_3._state else local_t2p_l1655_2e621b3027_3.get()
        local_t2p_l1656_22616d5f26_4 = local_t2p_l1656_22616d5f26_4._value if not local_t2p_l1656_22616d5f26_4._state else local_t2p_l1656_22616d5f26_4.get()
        local_t2p_l1657_176301b59b_5 = local_t2p_l1657_176301b59b_5._value if not local_t2p_l1657_176301b59b_5._state else local_t2p_l1657_176301b59b_5.get()
        local_t2p_l1658_8720df9d88_6 = local_t2p_l1658_8720df9d88_6._value if not local_t2p_l1658_8720df9d88_6._state else local_t2p_l1658_8720df9d88_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_094010beaf, unit_0ff292b212bb, unit_1cd8e40752bf, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_78b5434cbb1f, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b4c1e60142c7, unit_c5fed1039dd5, unit_d20b8c3527a4, unit_d79bc5f7d0bd, unit_d7b99a5941fd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_094010beaf:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_094010beaf = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "json", False, True)
        local_t2p_l1659_bbf23fe095_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1660_fd26f1426b_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyType", False, True)
        local_t2p_l1661_52dbb4c987_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "patterns", False, True)
        local_t2p_l1662_2eeae88397_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyValues", False, True)
        local_t2p_l1663_6fcafa651f_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "omittableOnInput", False, True)
        local_t2p_l1664_c9faccc141_18 = value_18
        value_20 = local_t2p_l1659_bbf23fe095_8
        value_21 = local_t2p_l1657_176301b59b_5
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_21, True)
        value_23 = local_t2p_l1660_fd26f1426b_10
        value_24 = local_t2p_l1655_2e621b3027_3
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "_zod", True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "def", True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_26, True)
        value_28 = local_t2p_l1659_bbf23fe095_8
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
        local_t2p_l1665_b144d6a97b_29 = value_29
        value_31 = "type"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        local_t2p_l1666_30135c028e_32 = value_32
        value_34 = "object"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        local_t2p_l1667_c06ade3d60_35 = value_35
        value_37 = local_t2p_l1665_b144d6a97b_29
        value_38 = local_t2p_l1666_30135c028e_32
        value_39 = local_t2p_l1667_c06ade3d60_35
        value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_37, value_38, value_39, True, True)
        value_41 = local_t2p_l1667_c06ade3d60_35
        value_42 = value_41
        value_43 = value_42
        value_44 = local_t2p_l1661_52dbb4c987_12
        value_45 = local_t2p_l1660_fd26f1426b_10
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "keyType", True)
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_47, True)
        value_49 = local_t2p_l1662_2eeae88397_14
        def value_50():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_50()
            return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40), (state, ))
        value_51 = value_50()
        value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:2786", "aggregateChecks", 1.0, "function aggregateChecks(schema) {\n    const agg = {};\n    const def = schema._zod.def;\n    // a format schema is its own first check, same rule as $ZodType init\n    const list = schema._zod.traits.has(\"$ZodCheck\")\n        ? [schema, ...(def.checks ?? [])]\n        : (def.checks ?? []);\n    for (const ch of list)\n        contributors[ch._zod.def.check]?.(agg, ch._zod.def);\n    // reconcile with the bag so third-party onattach contributions still land; first-party residue is never tighter than the fold, so merging it back is idempotent for one and additive for the other\n    const bag = schema._zod.bag;\n    if (bag.minimum !== undefined)\n        narrowMin(agg, \"minimum\", bag.minimum);\n    if (bag.exclusiveMinimum !== undefined)\n        narrowMin(agg, \"exclusiveMinimum\", bag.exclusiveMinimum);\n    if (bag.maximum !== undefined)\n        narrowMax(agg, \"maximum\", bag.maximum);\n    if (bag.exclusiveMaximum !== undefined)\n        narrowMax(agg, \"exclusiveMaximum\", bag.exclusiveMaximum);\n    if (bag.multipleOf !== undefined)\n        addDivisor(agg, bag.multipleOf);\n    if (bag.format !== undefined) {\n        agg.format ?? (agg.format = bag.format);\n        if (bag.format.includes(\"int\"))\n            agg.isInt = true;\n    }\n    if (bag.mime)\n        intersectMime(agg, bag.mime);\n    for (const pattern of bag.patterns ?? [])\n        addPattern(agg, pattern);\n    return agg;\n}", True, True, value_51, True)
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = local_t2p_l1661_52dbb4c987_12
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_56], 1)
        local_t2p_l1668_37c393edcf_57 = _Cell(value_57)
        value_59 = local_t2p_l1668_37c393edcf_57
        value_60 = value_59
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_60, "aggregateChecks", True, True)
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "patterns", True)
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_62, True)
        value_64 = local_t2p_l1660_fd26f1426b_10
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "mode", True)
        value_67 = "loose"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_66, value_68, True)
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
        local_t2p_l1669_9d7e7266e5_71 = _Cell(value_71)
        while True:
            value_73 = True
            if not value_73:
                break
            try:
                value_74 = local_t2p_l1669_9d7e7266e5_71._value if not local_t2p_l1669_9d7e7266e5_71._state else local_t2p_l1669_9d7e7266e5_71.get()
                value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
                if value_75:
                    def value_76():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                        value_77 = local_t2p_l1662_2eeae88397_14
                        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
                        local_t2p_l1669_9d7e7266e5_71._value = value_78
                        local_t2p_l1669_9d7e7266e5_71._state = 0
                    value_76()
                else:
                    def value_79():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                        raise _Break()
                    value_79()
                value_80 = local_t2p_l1669_9d7e7266e5_71._value if not local_t2p_l1669_9d7e7266e5_71._state else local_t2p_l1669_9d7e7266e5_71.get()
                value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_80, True)
                if value_81:
                    def value_82():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                        value_83 = local_t2p_l1662_2eeae88397_14
                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
                        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "size", True)
                        value_86 = 0.0
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_86,))
                        value_88 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_85, value_87, "Gt", True)
                        value_89 = value_88
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                        local_t2p_l1669_9d7e7266e5_71._value = value_90
                        local_t2p_l1669_9d7e7266e5_71._state = 0
                    value_82()
                else:
                    def value_91():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                        raise _Break()
                    value_91()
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
        value_92 = local_t2p_l1669_9d7e7266e5_71._value if not local_t2p_l1669_9d7e7266e5_71._state else local_t2p_l1669_9d7e7266e5_71.get()
        value_93 = value_92
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_93, True)
        if value_94:
            value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "valueSchema", False, True)
            local_t2p_l1670_d1f716a6cc_95 = value_95
            value_97 = local_t2p_l1670_d1f716a6cc_95
            value_98 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
            value_98 = value_98._value if not value_98._state else value_98.get()
            value_99 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_98, "processSchema", "processSchema", True)
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_101 = local_t2p_l1660_fd26f1426b_10
            value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101, True)
            value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "valueType", True)
            value_104 = _Cell(value_103)
            value_105 = local_t2p_l1656_22616d5f26_4
            value_106 = _Cell(value_105)
            value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1671_6371ac42f6_107 = value_107
            value_109 = local_t2p_l1671_6371ac42f6_107
            value_110 = local_t2p_l1658_8720df9d88_6
            value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_109, value_110, True)
            value_112 = local_t2p_l1671_6371ac42f6_107
            def value_113():
                nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                value_114 = _Vector([], 0)
                local_t2p_l1672_81284dc594_114 = _Cell(value_114)
                value_116 = local_t2p_l1672_81284dc594_114
                value_117 = local_t2p_l1658_8720df9d88_6
                value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, "path", True)
                value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_116, value_118, True)
                value_120 = local_t2p_l1672_81284dc594_114._value if not local_t2p_l1672_81284dc594_114._state else local_t2p_l1672_81284dc594_114.get()
                value_121 = "patternProperties"
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                value_123 = value_120.capacity
                try:
                    value_120.cells.append(_Cell(value_122))
                    value_124 = len(value_120.cells)
                    value_120.capacity = value_123 if value_124 <= value_123 else max(value_124, max(1, value_123 * 2))
                    if value_120.capacity != value_123:
                        value_120.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_125 = local_t2p_l1672_81284dc594_114._value if not local_t2p_l1672_81284dc594_114._state else local_t2p_l1672_81284dc594_114.get()
                value_126 = "*"
                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                value_128 = value_125.capacity
                try:
                    value_125.cells.append(_Cell(value_127))
                    value_129 = len(value_125.cells)
                    value_125.capacity = value_128 if value_129 <= value_128 else max(value_129, max(1, value_128 * 2))
                    if value_125.capacity != value_128:
                        value_125.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_130 = local_t2p_l1672_81284dc594_114
                value_131 = value_130
                return value_131
            value_132 = value_113()
            value_133 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_132, True)
            value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_112, "path", value_133, True)
            value_135 = local_t2p_l1671_6371ac42f6_107
            value_136 = value_135
            value_137 = _Cell(value_136)
            value_138 = _Vector([value_104, value_106, value_137], 3)
            local_t2p_l1673_422f307572_138 = _Cell(value_138)
            value_140 = local_t2p_l1673_422f307572_138
            value_141 = value_140
            value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_99, value_100, value_141, "processSchema", True, True)
            value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_97, value_142, True)
            value_144 = local_t2p_l1659_bbf23fe095_8
            value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144, True)
            local_t2p_l1674_9f13339adc_145 = value_145
            value_147 = "patternProperties"
            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
            local_t2p_l1675_fb8b5f4f14_148 = value_148
            def value_150():
                nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                value_151 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l1676_cd24b91367_151 = value_151
                value_153 = local_t2p_l1676_cd24b91367_151
                value_154 = value_153
                return value_154
            value_155 = value_150()
            local_t2p_l1677_ab66f141b7_155 = value_155
            value_157 = local_t2p_l1674_9f13339adc_145
            value_158 = local_t2p_l1675_fb8b5f4f14_148
            value_159 = local_t2p_l1677_ab66f141b7_155
            value_160 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_157, value_158, value_159, True, True)
            value_161 = local_t2p_l1677_ab66f141b7_155
            value_162 = value_161
            value_163 = value_162
            value_164 = local_t2p_l1662_2eeae88397_14
            value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
            value_166 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_165, True)
            local_t2p_l1678_c6eacc41ab_166 = value_166
            value_168 = local_t2p_l1678_c6eacc41ab_166
            value_169 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_168, 0.0, True)
            local_t2p_l1679_46fe852cfd_169 = value_169
            value_171 = None
            try:
                try:
                    def value_173():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6, local_t2p_l1679_46fe852cfd_169
                        while True:
                            value_174 = local_t2p_l1679_46fe852cfd_169
                            value_175 = value_174 >= 0.0
                            value_176 = value_175
                            if not value_176:
                                break
                            try:
                                value_177 = local_t2p_l1678_c6eacc41ab_166
                                value_178 = local_t2p_l1679_46fe852cfd_169
                                value_179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_177, value_178, True)
                                local_t2p_l1680_abe991f14e_179 = value_179
                                value_181 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                                value_181 = value_181._value if not value_181._state else value_181.get()
                                value_182 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_181, "assignProp", "assignProp", True)
                                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_184 = local_t2p_l1659_bbf23fe095_8
                                value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184, True)
                                value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_185, "patternProperties", True)
                                value_187 = _Cell(value_186)
                                value_188 = state.global____npm_cache_packages_e149b34141797f1bdf_c33c155d30
                                value_188 = value_188._value if not value_188._state else value_188.get()
                                value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_188, "exactPattern", True)
                                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_191 = local_t2p_l1680_abe991f14e_179
                                value_192 = _Cell(value_191)
                                value_193 = _Vector([value_192], 1)
                                local_t2p_l1681_d4ba3146b3_193 = _Cell(value_193)
                                value_195 = local_t2p_l1681_d4ba3146b3_193
                                value_196 = value_195
                                value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_189, value_190, value_196, "exactPattern", True, True)
                                value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_197, "source", True)
                                value_199 = _Cell(value_198)
                                value_200 = local_t2p_l1670_d1f716a6cc_95
                                value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
                                value_202 = _Cell(value_201)
                                value_203 = _Vector([value_187, value_199, value_202], 3)
                                local_t2p_l1682_9317f877b3_203 = _Cell(value_203)
                                value_205 = local_t2p_l1682_9317f877b3_203
                                value_206 = value_205
                                value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_182, value_183, value_206, "assignProp", True, True)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_208 = local_t2p_l1678_c6eacc41ab_166
                                value_209 = local_t2p_l1679_46fe852cfd_169
                                value_210 = value_209 + 1.0
                                value_211 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_208, value_210, True)
                                local_t2p_l1679_46fe852cfd_169 = value_211
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_173()
                except _Thrown as value_172:
                    if value_172.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1683_417405a233_211 = _Cell(value_172.value)
                        value_213 = None
                        try:
                            try:
                                def value_215():
                                    nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6, local_t2p_l1679_46fe852cfd_169
                                    value_216 = local_t2p_l1678_c6eacc41ab_166
                                    value_217 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_216, True)
                                value_215()
                            except _Thrown as value_214:
                                if value_214.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1684_164d789558_217 = _Cell(value_214.value)
                                else:
                                    raise
                        except BaseException as value_214:
                            value_213 = value_214
                        if not isinstance(value_213, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_213):
                                    pass
                            except BaseException as value_214:
                                value_213 = value_214
                        if value_213 is not None:
                            raise value_213
                        value_219 = local_t2p_l1683_417405a233_211._value if not local_t2p_l1683_417405a233_211._state else local_t2p_l1683_417405a233_211.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_219, True)
                    else:
                        raise
            except BaseException as value_172:
                value_171 = value_172
            if not isinstance(value_171, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_171):
                        def value_220():
                            nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6, local_t2p_l1679_46fe852cfd_169
                            value_221 = local_t2p_l1678_c6eacc41ab_166
                            value_222 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_221, True)
                        value_220()
                except BaseException as value_172:
                    value_171 = value_172
            if value_171 is not None:
                raise value_171
        else:
            value_223 = local_t2p_l1656_22616d5f26_4
            value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_223, "target", True)
            value_225 = "draft-07"
            value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
            value_227 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_224, value_226, True)
            value_228 = value_227
            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_228,))
            local_t2p_l1685_791d5f4095_229 = value_229
            value_231 = local_t2p_l1685_791d5f4095_229
            value_232 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_231, True)
            if value_232:
                value_234 = local_t2p_l1685_791d5f4095_229
                value_233 = value_234
            else:
                value_235 = local_t2p_l1656_22616d5f26_4
                value_236 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_235, "target", True)
                value_237 = "draft-2020-12"
                value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
                value_239 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_236, value_238, True)
                value_240 = value_239
                value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_240,))
                value_233 = value_241
            value_242 = value_233
            value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_242, True)
            if value_243:
                value_244 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "pending", True, True)
                local_t2p_l1686_fc54688f4c_244 = value_244
                value_246 = local_t2p_l1659_bbf23fe095_8
                value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_246, True)
                local_t2p_l1687_333aa36c35_247 = value_247
                value_249 = "propertyNames"
                value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                local_t2p_l1688_0a5879c86c_250 = value_250
                def value_252():
                    nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                    value_253 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
                    value_253 = value_253._value if not value_253._state else value_253.get()
                    value_254 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_253, "processSchema", "processSchema", True)
                    value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_256 = local_t2p_l1660_fd26f1426b_10
                    value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256, True)
                    value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_257, "keyType", True)
                    value_259 = _Cell(value_258)
                    value_260 = local_t2p_l1656_22616d5f26_4
                    value_261 = _Cell(value_260)
                    value_262 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l1689_c3f853fbdd_262 = value_262
                    value_264 = local_t2p_l1689_c3f853fbdd_262
                    value_265 = local_t2p_l1658_8720df9d88_6
                    value_266 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_264, value_265, True)
                    value_267 = local_t2p_l1689_c3f853fbdd_262
                    value_268 = _Vector([], 0)
                    local_t2p_l1690_235914cbbd_268 = _Cell(value_268)
                    value_270 = local_t2p_l1690_235914cbbd_268
                    value_271 = local_t2p_l1658_8720df9d88_6
                    value_272 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_271, "path", True)
                    value_273 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_270, value_272, True)
                    value_274 = local_t2p_l1690_235914cbbd_268._value if not local_t2p_l1690_235914cbbd_268._state else local_t2p_l1690_235914cbbd_268.get()
                    value_275 = "propertyNames"
                    value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                    value_277 = value_274.capacity
                    try:
                        value_274.cells.append(_Cell(value_276))
                        value_278 = len(value_274.cells)
                        value_274.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                        if value_274.capacity != value_277:
                            value_274.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_279 = local_t2p_l1690_235914cbbd_268
                    value_280 = value_279
                    value_281 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_280, True)
                    value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_267, "path", value_281, True)
                    value_283 = local_t2p_l1689_c3f853fbdd_262
                    value_284 = value_283
                    value_285 = _Cell(value_284)
                    value_286 = _Vector([value_259, value_261, value_285], 3)
                    local_t2p_l1691_5103abea50_286 = _Cell(value_286)
                    value_288 = local_t2p_l1691_5103abea50_286
                    value_289 = value_288
                    value_290 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_254, value_255, value_289, "processSchema", True, True)
                    local_t2p_l1692_eda90cdc6e_290 = value_290
                    value_292 = local_t2p_l1687_333aa36c35_247
                    value_293 = local_t2p_l1688_0a5879c86c_250
                    value_294 = local_t2p_l1692_eda90cdc6e_290
                    value_295 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_292, value_293, value_294, True, True)
                    value_296 = local_t2p_l1692_eda90cdc6e_290
                    value_297 = value_296
                    return value_297
                value_298 = value_252()
                value_299 = value_298
                value_300 = local_t2p_l1686_fc54688f4c_244
                value_301 = state.global____npm_cache_packages_e149b34141797f1bdf_4625f17c54
                value_301 = value_301._value if not value_301._state else value_301.get()
                value_302 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_301, "pendingRecords", True)
                local_t2p_l1693_155f42afa1_302 = value_302
                value_304 = local_t2p_l1693_155f42afa1_302
                value_305 = "get"
                value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
                value_307 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_304, value_306, True)
                local_t2p_l1694_652d4f0a7a_307 = value_307
                value_309 = local_t2p_l1693_155f42afa1_302
                value_310 = local_t2p_l1694_652d4f0a7a_307
                value_311 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_309, value_310, True)
                local_t2p_l1695_0aae7a2891_311 = value_311
                value_313 = local_t2p_l1695_0aae7a2891_311
                value_314 = local_t2p_l1693_155f42afa1_302
                value_315 = local_t2p_l1694_652d4f0a7a_307
                def value_316():
                    nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                    value_317 = local_t2p_l1656_22616d5f26_4
                    value_318 = _Cell(value_317)
                    value_319 = _Vector([value_318], 1)
                    local_t2p_l1696_7c082f9cd6_319 = _Cell(value_319)
                    value_321 = local_t2p_l1696_7c082f9cd6_319
                    value_322 = value_321
                    return value_322
                value_323 = value_316()
                value_324 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_313, value_314, value_315, value_323, True)
                value_325 = value_324
                value_326 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_300, value_325, True)
                value_327 = local_t2p_l1686_fc54688f4c_244
                value_328 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_327, True)
                value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_328, True)
                value_330 = not (value_329)
                value_331 = value_330
                value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_331,))
                value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_332, True)
                if value_333:
                    def value_334():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                        value_335 = _Vector([], 0)
                        local_t2p_l1697_c311290fba_335 = _Cell(value_335)
                        value_337 = local_t2p_l1697_c311290fba_335
                        value_338 = value_337
                        value_339 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_338, True)
                        local_t2p_l1698_874b103f2b_339 = value_339
                        value_341 = local_t2p_l1686_fc54688f4c_244
                        value_342 = local_t2p_l1698_874b103f2b_339
                        value_343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_341, value_342, True)
                        value_344 = local_t2p_l1698_874b103f2b_339
                        value_345 = value_344
                        value_346 = value_345
                        value_347 = state.global____npm_cache_packages_e149b34141797f1bdf_4625f17c54
                        value_347 = value_347._value if not value_347._state else value_347.get()
                        value_348 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_347, "pendingRecords", True)
                        local_t2p_l1699_9ba02651eb_348 = value_348
                        value_350 = local_t2p_l1699_9ba02651eb_348
                        value_351 = "set"
                        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                        value_353 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_350, value_352, True)
                        local_t2p_l1700_2c73da1af7_353 = value_353
                        value_355 = local_t2p_l1699_9ba02651eb_348
                        value_356 = local_t2p_l1700_2c73da1af7_353
                        value_357 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_355, value_356, True)
                        local_t2p_l1701_d334225e2d_357 = value_357
                        value_359 = local_t2p_l1701_d334225e2d_357
                        value_360 = local_t2p_l1699_9ba02651eb_348
                        value_361 = local_t2p_l1700_2c73da1af7_353
                        value_362 = local_t2p_l1656_22616d5f26_4
                        value_363 = _Cell(value_362)
                        value_364 = local_t2p_l1686_fc54688f4c_244
                        value_365 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_364, True)
                        value_366 = _Cell(value_365)
                        value_367 = _Vector([value_363, value_366], 2)
                        local_t2p_l1702_81478edeba_367 = _Cell(value_367)
                        value_369 = local_t2p_l1702_81478edeba_367
                        value_370 = value_369
                        value_371 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_359, value_360, value_361, value_370, True)
                        value_372 = value_371
                        value_373 = local_t2p_l1656_22616d5f26_4
                        value_374 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_373, "deferred", True)
                        local_t2p_l1703_c1481a5fc4_374 = value_374
                        value_376 = local_t2p_l1703_c1481a5fc4_374
                        value_377 = "push"
                        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                        value_379 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_376, value_378, True)
                        local_t2p_l1704_1b585e45bc_379 = value_379
                        value_381 = local_t2p_l1703_c1481a5fc4_374
                        value_382 = local_t2p_l1704_1b585e45bc_379
                        value_383 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_381, value_382, True)
                        local_t2p_l1705_ce9486d568_383 = value_383
                        value_385 = local_t2p_l1705_ce9486d568_383
                        value_386 = local_t2p_l1703_c1481a5fc4_374
                        value_387 = local_t2p_l1704_1b585e45bc_379
                        value_388 = local_t2p_l1656_22616d5f26_4
                        value_389 = _Cell(value_388)
                        def value_390(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_391 = capture0._value if not capture0._state else capture0.get()
                                value_392 = _storage._copy_e18b50ad06c684(value_391, True)
                                value_393 = _Cell(value_392)
                                return value_390(value_393)
                            return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70), (state, capture0,))
                        value_394 = value_390(value_389)
                        value_395 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => rewriteKeyNames(ctx)", False, True, value_394, True)
                        value_396 = _Cell(value_395)
                        value_397 = _Vector([value_396], 1)
                        local_t2p_l1706_072e590982_397 = _Cell(value_397)
                        value_399 = local_t2p_l1706_072e590982_397
                        value_400 = value_399
                        value_401 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_385, value_386, value_387, value_400, True)
                        value_402 = value_401
                    value_334()
                else:
                    pass
                value_403 = local_t2p_l1686_fc54688f4c_244
                value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_403, True)
                local_t2p_l1707_3c87365ab9_404 = value_404
                value_406 = local_t2p_l1707_3c87365ab9_404
                value_407 = "push"
                value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_407,))
                value_409 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_406, value_408, True)
                local_t2p_l1708_1a9188ee38_409 = value_409
                value_411 = local_t2p_l1707_3c87365ab9_404
                value_412 = local_t2p_l1708_1a9188ee38_409
                value_413 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_411, value_412, True)
                local_t2p_l1709_3be538cd91_413 = value_413
                value_415 = local_t2p_l1709_3be538cd91_413
                value_416 = local_t2p_l1707_3c87365ab9_404
                value_417 = local_t2p_l1708_1a9188ee38_409
                def value_418():
                    nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                    value_419 = local_t2p_l1655_2e621b3027_3
                    value_420 = _Cell(value_419)
                    value_421 = _Vector([value_420], 1)
                    local_t2p_l1710_9db5d9f9de_421 = _Cell(value_421)
                    value_423 = local_t2p_l1710_9db5d9f9de_421
                    value_424 = value_423
                    return value_424
                value_425 = value_418()
                value_426 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_415, value_416, value_417, value_425, True)
                value_427 = value_426
            else:
                pass
            value_428 = local_t2p_l1659_bbf23fe095_8
            value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428, True)
            local_t2p_l1711_eff5b67206_429 = value_429
            value_431 = "additionalProperties"
            value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
            local_t2p_l1712_3c4a552f24_432 = value_432
            value_434 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
            value_434 = value_434._value if not value_434._state else value_434.get()
            value_435 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_434, "processSchema", "processSchema", True)
            value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_437 = local_t2p_l1660_fd26f1426b_10
            value_438 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_437, True)
            value_439 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_438, "valueType", True)
            value_440 = _Cell(value_439)
            value_441 = local_t2p_l1656_22616d5f26_4
            value_442 = _Cell(value_441)
            def value_443():
                nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                value_444 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l1713_0e73cc2573_444 = value_444
                value_446 = local_t2p_l1713_0e73cc2573_444
                value_447 = local_t2p_l1658_8720df9d88_6
                value_448 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_446, value_447, True)
                value_449 = local_t2p_l1713_0e73cc2573_444
                value_450 = _Vector([], 0)
                local_t2p_l1714_0656b8ade9_450 = _Cell(value_450)
                value_452 = local_t2p_l1714_0656b8ade9_450
                value_453 = local_t2p_l1658_8720df9d88_6
                value_454 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_453, "path", True)
                value_455 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_452, value_454, True)
                value_456 = local_t2p_l1714_0656b8ade9_450._value if not local_t2p_l1714_0656b8ade9_450._state else local_t2p_l1714_0656b8ade9_450.get()
                value_457 = "additionalProperties"
                value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_457,))
                value_459 = value_456.capacity
                try:
                    value_456.cells.append(_Cell(value_458))
                    value_460 = len(value_456.cells)
                    value_456.capacity = value_459 if value_460 <= value_459 else max(value_460, max(1, value_459 * 2))
                    if value_456.capacity != value_459:
                        value_456.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_461 = local_t2p_l1714_0656b8ade9_450
                value_462 = value_461
                value_463 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_462, True)
                value_464 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_449, "path", value_463, True)
                value_465 = local_t2p_l1713_0e73cc2573_444
                value_466 = value_465
                return value_466
            value_467 = value_443()
            value_468 = _Cell(value_467)
            value_469 = _Vector([value_440, value_442, value_468], 3)
            local_t2p_l1715_87f095d5a5_469 = _Cell(value_469)
            value_471 = local_t2p_l1715_87f095d5a5_469
            value_472 = value_471
            value_473 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_435, value_436, value_472, "processSchema", True, True)
            local_t2p_l1716_01c8f5e0f8_473 = value_473
            value_475 = local_t2p_l1711_eff5b67206_429
            value_476 = local_t2p_l1712_3c4a552f24_432
            value_477 = local_t2p_l1716_01c8f5e0f8_473
            value_478 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_475, value_476, value_477, True, True)
            value_479 = local_t2p_l1716_01c8f5e0f8_473
            value_480 = value_479
            value_481 = value_480
        value_482 = local_t2p_l1663_6fcafa651f_16
        value_483 = local_t2p_l1661_52dbb4c987_12
        value_484 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_483, True)
        value_485 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_484, "_zod", True)
        value_486 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_485, "values", True)
        value_487 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_482, value_486, True)
        value_488 = local_t2p_l1664_c9faccc141_18
        value_489 = local_t2p_l1656_22616d5f26_4
        value_490 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_489, "io", True)
        value_491 = "input"
        value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_491,))
        value_493 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_490, value_492, True)
        value_494 = value_493
        value_495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_494,))
        local_t2p_l1717_aa343da678_495 = value_495
        value_497 = local_t2p_l1717_aa343da678_495
        value_498 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_497, True)
        if value_498:
            def value_500():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_500()
                return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d), (state, ))
            value_501 = value_500()
            value_502 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:15374", "inputOptin", 1.0, "function inputOptin(schema) {\n    const def = schema._zod.def;\n    if (def.type === \"pipe\" && def.in._zod.traits.has(\"$ZodTransform\")) {\n        return inputOptin(def.out);\n    }\n    if (def.type === \"catch\") {\n        return inputOptin(def.innerType);\n    }\n    return schema._zod.optin;\n}", True, True, value_501, True)
            value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_504 = local_t2p_l1660_fd26f1426b_10
            value_505 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_504, True)
            value_506 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_505, "valueType", True)
            value_507 = _Cell(value_506)
            value_508 = _Vector([value_507], 1)
            local_t2p_l1718_b778939fb9_508 = _Cell(value_508)
            value_510 = local_t2p_l1718_b778939fb9_508
            value_511 = value_510
            value_512 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_502, value_503, value_511, "inputOptin", True, True)
            value_513 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_514 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_512, value_513, True)
            value_515 = not (value_514)
            value_516 = value_515
            value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_516,))
            value_499 = value_517
        else:
            value_518 = local_t2p_l1717_aa343da678_495
            value_499 = value_518
        value_519 = value_499
        value_520 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_488, value_519, True)
        value_521 = local_t2p_l1663_6fcafa651f_16
        value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_521, True)
        local_t2p_l1719_f3dbdfe22f_522 = _Cell(value_522)
        while True:
            value_524 = True
            if not value_524:
                break
            try:
                value_525 = local_t2p_l1719_f3dbdfe22f_522._value if not local_t2p_l1719_f3dbdfe22f_522._state else local_t2p_l1719_f3dbdfe22f_522.get()
                value_526 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_525, True)
                if value_526:
                    def value_527():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                        value_528 = local_t2p_l1660_fd26f1426b_10
                        value_529 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_528, True)
                        value_530 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_529, "partial", True)
                        value_531 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_530, True)
                        value_532 = not (value_531)
                        value_533 = value_532
                        value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_533,))
                        local_t2p_l1719_f3dbdfe22f_522._value = value_534
                        local_t2p_l1719_f3dbdfe22f_522._state = 0
                    value_527()
                else:
                    def value_535():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                        raise _Break()
                    value_535()
                value_536 = local_t2p_l1719_f3dbdfe22f_522._value if not local_t2p_l1719_f3dbdfe22f_522._state else local_t2p_l1719_f3dbdfe22f_522.get()
                value_537 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_536, True)
                if value_537:
                    def value_538():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                        value_539 = local_t2p_l1664_c9faccc141_18
                        value_540 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_539, True)
                        value_541 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_540, True)
                        value_542 = not (value_541)
                        value_543 = value_542
                        value_544 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_543,))
                        local_t2p_l1719_f3dbdfe22f_522._value = value_544
                        local_t2p_l1719_f3dbdfe22f_522._state = 0
                    value_538()
                else:
                    def value_545():
                        nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                        raise _Break()
                    value_545()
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
        value_546 = local_t2p_l1719_f3dbdfe22f_522._value if not local_t2p_l1719_f3dbdfe22f_522._state else local_t2p_l1719_f3dbdfe22f_522.get()
        value_547 = value_546
        value_548 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_547, True)
        if value_548:
            value_549 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "validKeyValues", False, True)
            local_t2p_l1720_a205effc23_549 = value_549
            value_551 = local_t2p_l1720_a205effc23_549
            value_552 = _Vector([], 0)
            local_t2p_l1721_2091e83c55_552 = _Cell(value_552)
            value_554 = local_t2p_l1721_2091e83c55_552
            value_555 = local_t2p_l1663_6fcafa651f_16
            value_556 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_555, True)
            value_557 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_554, value_556, True)
            value_558 = local_t2p_l1721_2091e83c55_552
            value_559 = value_558
            value_560 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_559, True)
            local_t2p_l1722_6f7e1af8a8_560 = value_560
            value_562 = local_t2p_l1722_6f7e1af8a8_560
            value_563 = "filter"
            value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_563,))
            value_565 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_562, value_564, True)
            local_t2p_l1723_8c3b309948_565 = value_565
            value_567 = local_t2p_l1722_6f7e1af8a8_560
            value_568 = local_t2p_l1723_8c3b309948_565
            value_569 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_567, value_568, True)
            local_t2p_l1724_6f8d172757_569 = value_569
            value_571 = local_t2p_l1724_6f8d172757_569
            value_572 = local_t2p_l1722_6f7e1af8a8_560
            value_573 = local_t2p_l1723_8c3b309948_565
            def value_574():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_574()
                return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7), (state, ))
            value_575 = value_574()
            value_576 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(v) => typeof v === \"string\" || typeof v === \"number\"", False, True, value_575, True)
            value_577 = _Cell(value_576)
            value_578 = _Vector([value_577], 1)
            local_t2p_l1725_8f6917fb6b_578 = _Cell(value_578)
            value_580 = local_t2p_l1725_8f6917fb6b_578
            value_581 = value_580
            value_582 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_571, value_572, value_573, value_581, True)
            value_583 = value_582
            value_584 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_551, value_583, True)
            value_585 = local_t2p_l1720_a205effc23_549
            value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585, True)
            value_587 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_586, "length", True)
            value_588 = 0.0
            value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_588,))
            value_590 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_587, value_589, "Gt", True)
            value_591 = value_590
            value_592 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_591,))
            value_593 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_592, True)
            if value_593:
                value_594 = local_t2p_l1659_bbf23fe095_8
                value_595 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_594, True)
                local_t2p_l1726_00abcf0e1f_595 = value_595
                value_597 = "required"
                value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_597,))
                local_t2p_l1727_5c9ab8bba3_598 = value_598
                def value_600():
                    nonlocal local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6
                    value_601 = local_t2p_l1720_a205effc23_549
                    value_602 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_601, True)
                    local_t2p_l1728_bc9a76fea5_602 = value_602
                    value_604 = local_t2p_l1728_bc9a76fea5_602
                    value_605 = "map"
                    value_606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_605,))
                    value_607 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_604, value_606, True)
                    local_t2p_l1729_d5fb8267a7_607 = value_607
                    value_609 = local_t2p_l1728_bc9a76fea5_602
                    value_610 = local_t2p_l1729_d5fb8267a7_607
                    value_611 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_609, value_610, True)
                    local_t2p_l1730_05bb28ad5a_611 = value_611
                    value_613 = local_t2p_l1730_05bb28ad5a_611
                    value_614 = local_t2p_l1728_bc9a76fea5_602
                    value_615 = local_t2p_l1729_d5fb8267a7_607
                    value_616 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
                    value_617 = _Cell(value_616)
                    value_618 = _Vector([value_617], 1)
                    local_t2p_l1731_c24e0893ea_618 = _Cell(value_618)
                    value_620 = local_t2p_l1731_c24e0893ea_618
                    value_621 = value_620
                    value_622 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_613, value_614, value_615, value_621, True)
                    value_623 = value_622
                    local_t2p_l1732_87c7f8248c_623 = value_623
                    value_625 = local_t2p_l1726_00abcf0e1f_595
                    value_626 = local_t2p_l1727_5c9ab8bba3_598
                    value_627 = local_t2p_l1732_87c7f8248c_623
                    value_628 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_625, value_626, value_627, True, True)
                    value_629 = local_t2p_l1732_87c7f8248c_623
                    value_630 = value_629
                    return value_630
                value_631 = value_600()
                value_632 = value_631
            else:
                pass
        else:
            pass
        value_633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_633)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df = False
def fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df(state, local_t2p_l1939_9246affe1b_0, local_t2p_l1940_2435d75da1_1, local_t2p_l1941_e81d1b1fb1_2, local_t2p_l1942_30afcc0432_3, local_t2p_l1943_6e28042bce_4, local_t2p_l1944_e286f8afbd_5, local_t2p_l1945_c177fcdab3_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df"
    if not _by_value:
        local_t2p_l1942_30afcc0432_3 = local_t2p_l1942_30afcc0432_3._value if not local_t2p_l1942_30afcc0432_3._state else local_t2p_l1942_30afcc0432_3.get()
        local_t2p_l1943_6e28042bce_4 = local_t2p_l1943_6e28042bce_4._value if not local_t2p_l1943_6e28042bce_4._state else local_t2p_l1943_6e28042bce_4.get()
        local_t2p_l1945_c177fcdab3_6 = local_t2p_l1945_c177fcdab3_6._value if not local_t2p_l1945_c177fcdab3_6._state else local_t2p_l1945_c177fcdab3_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df, unit_1cd8e40752bf, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1946_3867da3718_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
        local_t2p_l1947_7d23d56ec0_10 = value_10
        value_12 = local_t2p_l1946_3867da3718_8
        value_13 = local_t2p_l1942_30afcc0432_3
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "_zod", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "def", True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_15, True)
        value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_17, "processSchema", "processSchema", True)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = local_t2p_l1946_3867da3718_8
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "innerType", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l1943_6e28042bce_4
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1945_c177fcdab3_6
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_23, value_25, value_27], 3)
        local_t2p_l1948_3a6e1f72a0_28 = _Cell(value_28)
        value_30 = local_t2p_l1948_3a6e1f72a0_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_31, "processSchema", True, True)
        value_33 = local_t2p_l1947_7d23d56ec0_10
        value_34 = local_t2p_l1943_6e28042bce_4
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "seen", True)
        local_t2p_l1949_63bca7a4ee_35 = value_35
        value_37 = local_t2p_l1949_63bca7a4ee_35
        value_38 = "get"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
        local_t2p_l1950_d33c759ad1_40 = value_40
        value_42 = local_t2p_l1949_63bca7a4ee_35
        value_43 = local_t2p_l1950_d33c759ad1_40
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
        local_t2p_l1951_7cd0ef6037_44 = value_44
        value_46 = local_t2p_l1951_7cd0ef6037_44
        value_47 = local_t2p_l1949_63bca7a4ee_35
        value_48 = local_t2p_l1950_d33c759ad1_40
        value_49 = local_t2p_l1942_30afcc0432_3
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_50], 1)
        local_t2p_l1952_f207d3ada9_51 = _Cell(value_51)
        value_53 = local_t2p_l1952_f207d3ada9_51
        value_54 = value_53
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_54, True)
        value_56 = value_55
        value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_56, True)
        value_58 = local_t2p_l1947_7d23d56ec0_10
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
        local_t2p_l1953_75368baa4c_59 = value_59
        value_61 = "ref"
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
        local_t2p_l1954_9e156839e7_62 = value_62
        value_64 = local_t2p_l1946_3867da3718_8
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "innerType", True)
        local_t2p_l1955_a305959a88_66 = value_66
        value_68 = local_t2p_l1953_75368baa4c_59
        value_69 = local_t2p_l1954_9e156839e7_62
        value_70 = local_t2p_l1955_a305959a88_66
        value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_68, value_69, value_70, True, True)
        value_72 = local_t2p_l1955_a305959a88_66
        value_73 = value_72
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_75
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d6abc7d22e
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4414e96a18
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e9e4c41bad
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9a59f2a00b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_343acf369c = False
def fn____npm_cache_packages_e149b34141797f1bdf_343acf369c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_343acf369c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_343acf369c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_343acf369c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_343acf369c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "narrowMax", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "recordProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
