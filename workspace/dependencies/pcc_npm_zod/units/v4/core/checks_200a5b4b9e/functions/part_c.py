# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_0 = local_t2p_l145_0cd52f4c23_0._value if not local_t2p_l145_0cd52f4c23_0._state else local_t2p_l145_0cd52f4c23_0.get()
        local_t2p_l146_e0c98ecf34_1 = local_t2p_l146_e0c98ecf34_1._value if not local_t2p_l146_e0c98ecf34_1._state else local_t2p_l146_e0c98ecf34_1.get()
        local_t2p_l148_6d4368a803_3 = local_t2p_l148_6d4368a803_3._value if not local_t2p_l148_6d4368a803_3._state else local_t2p_l148_6d4368a803_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9, unit_51fda80c043a, unit_fe3700ffc78b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_9 as unit_fe3700ffc78b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9 = True
    try:
        value_5 = local_t2p_l148_6d4368a803_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l145_0cd52f4c23_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l146_e0c98ecf34_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l148_6d4368a803_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_45a6350a62(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_733b877dd7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_733b877dd7(state, local_t2p_l180_1b5db7117d_0, local_t2p_l181_d33c509333_1, local_t2p_l182_cadb927072_2, local_t2p_l183_c8ce4b4dfb_3, local_t2p_l184_b59a86a168_4, local_t2p_l185_cf50a3ed13_5, local_t2p_l186_9ff616a9ae_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_733b877dd7"
    if not _by_value:
        local_t2p_l180_1b5db7117d_0 = local_t2p_l180_1b5db7117d_0._value if not local_t2p_l180_1b5db7117d_0._state else local_t2p_l180_1b5db7117d_0.get()
        local_t2p_l181_d33c509333_1 = local_t2p_l181_d33c509333_1._value if not local_t2p_l181_d33c509333_1._state else local_t2p_l181_d33c509333_1.get()
        local_t2p_l182_cadb927072_2 = local_t2p_l182_cadb927072_2._value if not local_t2p_l182_cadb927072_2._state else local_t2p_l182_cadb927072_2.get()
        local_t2p_l183_c8ce4b4dfb_3 = local_t2p_l183_c8ce4b4dfb_3._value if not local_t2p_l183_c8ce4b4dfb_3._state else local_t2p_l183_c8ce4b4dfb_3.get()
        local_t2p_l184_b59a86a168_4 = local_t2p_l184_b59a86a168_4._value if not local_t2p_l184_b59a86a168_4._state else local_t2p_l184_b59a86a168_4.get()
        local_t2p_l186_9ff616a9ae_6 = local_t2p_l186_9ff616a9ae_6._value if not local_t2p_l186_9ff616a9ae_6._state else local_t2p_l186_9ff616a9ae_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_733b877dd7, unit_51fda80c043a, unit_700acde97527
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_733b877dd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_a as unit_700acde97527
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_733b877dd7 = True
    try:
        value_8 = local_t2p_l180_1b5db7117d_0
        value_9 = local_t2p_l181_d33c509333_1
        value_10 = local_t2p_l182_cadb927072_2
        value_11 = local_t2p_l186_9ff616a9ae_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l183_c8ce4b4dfb_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l184_b59a86a168_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l186_9ff616a9ae_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_700acde97527.fn____npm_cache_packages_e149b34141797f1bdf_91079174da(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f(state, local_t2p_l375_d66d67585e_0, local_t2p_l376_fb16f85676_1, local_t2p_l377_3c3776ac74_2, local_t2p_l378_4cbf8bf8ea_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f"
    if not _by_value:
        local_t2p_l375_d66d67585e_0 = local_t2p_l375_d66d67585e_0._value if not local_t2p_l375_d66d67585e_0._state else local_t2p_l375_d66d67585e_0.get()
        local_t2p_l376_fb16f85676_1 = local_t2p_l376_fb16f85676_1._value if not local_t2p_l376_fb16f85676_1._state else local_t2p_l376_fb16f85676_1.get()
        local_t2p_l378_4cbf8bf8ea_3 = local_t2p_l378_4cbf8bf8ea_3._value if not local_t2p_l378_4cbf8bf8ea_3._state else local_t2p_l378_4cbf8bf8ea_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f, unit_51fda80c043a, unit_700acde97527
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_a as unit_700acde97527
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f = True
    try:
        value_5 = local_t2p_l378_4cbf8bf8ea_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l375_d66d67585e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l376_fb16f85676_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l378_4cbf8bf8ea_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l378_4cbf8bf8ea_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_700acde97527.fn____npm_cache_packages_e149b34141797f1bdf_1071efc9b3(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_89241435ea = False
def fn____npm_cache_packages_e149b34141797f1bdf_89241435ea(state, local_t2p_l601_17bd24895f_0, local_t2p_l602_35ad8f350d_1, local_t2p_l603_659002e41b_2, local_t2p_l604_5c73495b6a_3, local_t2p_l605_f3210bc4db_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_89241435ea"
    if not _by_value:
        local_t2p_l604_5c73495b6a_3 = local_t2p_l604_5c73495b6a_3._value if not local_t2p_l604_5c73495b6a_3._state else local_t2p_l604_5c73495b6a_3.get()
        local_t2p_l605_f3210bc4db_4 = local_t2p_l605_f3210bc4db_4._value if not local_t2p_l605_f3210bc4db_4._state else local_t2p_l605_f3210bc4db_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_89241435ea, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3ec58c45c64, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_89241435ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_7 as unit_a3ec58c45c64
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_89241435ea = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l606_548bfca67e_6 = value_6
        value_8 = local_t2p_l606_548bfca67e_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "$ZodCheck", True)
        local_t2p_l607_d1388aeabe_12 = value_12
        value_14 = local_t2p_l607_d1388aeabe_12
        value_15 = "init"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l608_0813a5c274_17 = value_17
        value_19 = local_t2p_l607_d1388aeabe_12
        value_20 = local_t2p_l608_0813a5c274_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l609_8eb6f84026_21 = value_21
        value_23 = local_t2p_l609_8eb6f84026_21
        value_24 = local_t2p_l607_d1388aeabe_12
        value_25 = local_t2p_l608_0813a5c274_17
        value_26 = local_t2p_l604_5c73495b6a_3
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l605_f3210bc4db_4
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_27, value_29], 2)
        local_t2p_l610_8fcb7e5587_30 = _Cell(value_30)
        value_32 = local_t2p_l610_8fcb7e5587_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_33, True)
        value_35 = value_34
        value_36 = local_t2p_l604_5c73495b6a_3
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "_zod", True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "def", True)
        local_t2p_l611_023b6f0a0f_38 = value_38
        value_40 = local_t2p_l606_548bfca67e_6
        value_41 = local_t2p_l611_023b6f0a0f_38
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_40, value_41, True)
        value_43 = local_t2p_l611_023b6f0a0f_38
        value_44 = value_43
        value_45 = value_44
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "when", True)
        local_t2p_l612_762577214f_46 = value_46
        value_48 = local_t2p_l612_762577214f_46
        value_49 = value_48.tag
        value_50 = value_49 == 0
        value_51 = value_50
        if not value_50:
            value_52 = local_t2p_l612_762577214f_46
            value_53 = value_52.tag
            value_54 = value_53 == 1
            value_51 = value_54
        if value_51:
            value_56 = local_t2p_l606_548bfca67e_6
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            local_t2p_l613_d8b1291d46_57 = value_57
            value_59 = "when"
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            local_t2p_l614_a15f3c9119_60 = value_60
            value_62 = state.global____npm_cache_packages_e149b34141797f1bdf_96892c0266
            value_62 = value_62._value if not value_62._state else value_62.get()
            value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, "_whenHasLength", True)
            local_t2p_l615_35d3ad9da5_63 = value_63
            value_65 = local_t2p_l613_d8b1291d46_57
            value_66 = local_t2p_l614_a15f3c9119_60
            value_67 = local_t2p_l615_35d3ad9da5_63
            value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_65, value_66, value_67, True, True)
            value_69 = local_t2p_l615_35d3ad9da5_63
            value_70 = value_69
            value_71 = value_70
            value_55 = value_71
        else:
            value_72 = local_t2p_l612_762577214f_46
            value_55 = value_72
        value_73 = value_55
        value_74 = local_t2p_l604_5c73495b6a_3
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "_zod", True)
        local_t2p_l616_95e6760c10_75 = value_75
        value_77 = "check"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        local_t2p_l617_d121c3d9aa_78 = value_78
        value_80 = local_t2p_l604_5c73495b6a_3
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l605_f3210bc4db_4
        value_83 = _Cell(value_82)
        def value_84(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_884132627d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                value_87 = _Cell(value_86)
                value_88 = capture1._value if not capture1._state else capture1.get()
                value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                value_90 = _Cell(value_89)
                return value_84(value_87, value_90)
            return _Function(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_884132627d, invoke, clone, state._function_code(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_884132627d), (state, capture0, capture1,))
        value_91 = value_84(value_81, value_83)
        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        const input = payload.value;\n        const units = input.length;\n        // Strings are measured in Unicode code points, not UTF-16 units. A code point is at most two units, so a string that already fits in units fits in code points; only an overflow has to be counted.\n        const length = typeof input === \"string\" && units > def.maximum ? util.codePointLength(input) : units;\n        if (length <= def.maximum)\n            return;\n        const origin = util.getLengthableOrigin(input);\n        payload.issues.push({\n            origin,\n            code: \"too_big\",\n            maximum: def.maximum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    }", False, True, value_91, True)
        local_t2p_l618_d76d2823e2_92 = value_92
        value_94 = local_t2p_l616_95e6760c10_75
        value_95 = local_t2p_l617_d121c3d9aa_78
        value_96 = local_t2p_l618_d76d2823e2_92
        value_97 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_94, value_95, value_96, True, True)
        value_98 = local_t2p_l618_d76d2823e2_92
        value_99 = value_98
        value_100 = value_99
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_101
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b8084961be = False
def fn____npm_cache_packages_e149b34141797f1bdf_b8084961be(state, local_t2p_l1085_1218bcd9c5_0, local_t2p_l1086_57a3be4a1d_1, local_t2p_l1087_3316335c97_2, local_t2p_l1088_6ec90a5108_3, local_t2p_l1089_a8052eb324_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b8084961be"
    if not _by_value:
        local_t2p_l1085_1218bcd9c5_0 = local_t2p_l1085_1218bcd9c5_0._value if not local_t2p_l1085_1218bcd9c5_0._state else local_t2p_l1085_1218bcd9c5_0.get()
        local_t2p_l1086_57a3be4a1d_1 = local_t2p_l1086_57a3be4a1d_1._value if not local_t2p_l1086_57a3be4a1d_1._state else local_t2p_l1086_57a3be4a1d_1.get()
        local_t2p_l1087_3316335c97_2 = local_t2p_l1087_3316335c97_2._value if not local_t2p_l1087_3316335c97_2._state else local_t2p_l1087_3316335c97_2.get()
        local_t2p_l1089_a8052eb324_4 = local_t2p_l1089_a8052eb324_4._value if not local_t2p_l1089_a8052eb324_4._state else local_t2p_l1089_a8052eb324_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8084961be, unit_51fda80c043a, unit_bb69ec3ff107
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8084961be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_e as unit_bb69ec3ff107
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8084961be = True
    try:
        value_6 = local_t2p_l1085_1218bcd9c5_0
        value_7 = local_t2p_l1089_a8052eb324_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1086_57a3be4a1d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1087_3316335c97_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1089_a8052eb324_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_ebec42f033(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6bbbf8f2cd = False
def fn____npm_cache_packages_e149b34141797f1bdf_6bbbf8f2cd(state, local_t2p_l1090_04032e6ced_0, local_t2p_l1091_b2f5ec971b_1, local_t2p_l1092_b1d9b8ff39_2, local_t2p_l1093_c475a4fb51_3, local_t2p_l1094_94c0690383_4, local_t2p_l1095_baf5403672_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6bbbf8f2cd"
    if not _by_value:
        local_t2p_l1090_04032e6ced_0 = local_t2p_l1090_04032e6ced_0._value if not local_t2p_l1090_04032e6ced_0._state else local_t2p_l1090_04032e6ced_0.get()
        local_t2p_l1091_b2f5ec971b_1 = local_t2p_l1091_b2f5ec971b_1._value if not local_t2p_l1091_b2f5ec971b_1._state else local_t2p_l1091_b2f5ec971b_1.get()
        local_t2p_l1095_baf5403672_5 = local_t2p_l1095_baf5403672_5._value if not local_t2p_l1095_baf5403672_5._state else local_t2p_l1095_baf5403672_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bbbf8f2cd, unit_19a025ef17d0, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bbbf8f2cd:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_d as unit_19a025ef17d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bbbf8f2cd = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_checks_js:16546", "handleCheckPropertyResult", 3.0, "function handleCheckPropertyResult(result, payload, property) {\n    if (result.issues.length) {\n        payload.issues.push(...util.prefixIssues(property, result.issues));\n    }\n}", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1095_baf5403672_5
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1090_04032e6ced_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1091_b2f5ec971b_1
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_12, value_14, value_16], 3)
        local_t2p_l1096_5d05e007d6_17 = _Cell(value_17)
        value_19 = local_t2p_l1096_5d05e007d6_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_20, "handleCheckPropertyResult", True, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c019b5382d = False
def fn____npm_cache_packages_e149b34141797f1bdf_c019b5382d(state, local_t2p_l1103_a74c1398dc_0, local_t2p_l1104_b2e9ccb814_1, local_t2p_l1105_9b84fb5548_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c019b5382d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c019b5382d, unit_9cf40e83cb9a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c019b5382d:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c019b5382d = True
    try:
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d734c1e75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d734c1e75(state, local_t2p_l1205_51ff5ca962_0, local_t2p_l1206_497353d60a_1, local_t2p_l1207_58134b0d4f_2, local_t2p_l1208_bb5100fe78_3, local_t2p_l1209_2e2e786e38_4, local_t2p_l1210_f2562269ef_5, local_t2p_l1211_2004cbb1f3_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d734c1e75"
    if not _by_value:
        local_t2p_l1205_51ff5ca962_0 = local_t2p_l1205_51ff5ca962_0._value if not local_t2p_l1205_51ff5ca962_0._state else local_t2p_l1205_51ff5ca962_0.get()
        local_t2p_l1206_497353d60a_1 = local_t2p_l1206_497353d60a_1._value if not local_t2p_l1206_497353d60a_1._state else local_t2p_l1206_497353d60a_1.get()
        local_t2p_l1207_58134b0d4f_2 = local_t2p_l1207_58134b0d4f_2._value if not local_t2p_l1207_58134b0d4f_2._state else local_t2p_l1207_58134b0d4f_2.get()
        local_t2p_l1211_2004cbb1f3_6 = local_t2p_l1211_2004cbb1f3_6._value if not local_t2p_l1211_2004cbb1f3_6._state else local_t2p_l1211_2004cbb1f3_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d734c1e75, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d734c1e75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d734c1e75 = True
    try:
        value_8 = local_t2p_l1207_58134b0d4f_2
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        local_t2p_l1212_1a9f128058_9 = value_9
        value_11 = local_t2p_l1212_1a9f128058_9
        value_12 = "has"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l1213_2ffbcadcdd_14 = value_14
        value_16 = local_t2p_l1212_1a9f128058_9
        value_17 = local_t2p_l1213_2ffbcadcdd_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l1214_d0c12f42cc_18 = value_18
        value_20 = local_t2p_l1214_d0c12f42cc_18
        value_21 = local_t2p_l1212_1a9f128058_9
        value_22 = local_t2p_l1213_2ffbcadcdd_14
        value_23 = local_t2p_l1211_2004cbb1f3_6
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "value", True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "type", True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l1215_3a5ab4ce02_27 = _Cell(value_27)
        value_29 = local_t2p_l1215_3a5ab4ce02_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_30, True)
        value_32 = value_31
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_34
        else:
            pass
        value_35 = local_t2p_l1211_2004cbb1f3_6
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "issues", True)
        local_t2p_l1216_857f50a0c3_36 = value_36
        value_38 = local_t2p_l1216_857f50a0c3_36
        value_39 = "push"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l1217_1b81d688bf_41 = value_41
        value_43 = local_t2p_l1216_857f50a0c3_36
        value_44 = local_t2p_l1217_1b81d688bf_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l1218_4fbac1cb27_45 = value_45
        value_47 = local_t2p_l1218_4fbac1cb27_45
        value_48 = local_t2p_l1216_857f50a0c3_36
        value_49 = local_t2p_l1217_1b81d688bf_41
        value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1219_c8cb06d6da_50 = value_50
        value_52 = local_t2p_l1219_c8cb06d6da_50
        value_53 = "invalid_value"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_52, "code", value_54, True)
        value_56 = local_t2p_l1219_c8cb06d6da_50
        value_57 = local_t2p_l1206_497353d60a_1
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "mime", True)
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_56, "values", value_58, True)
        value_60 = local_t2p_l1219_c8cb06d6da_50
        value_61 = local_t2p_l1211_2004cbb1f3_6
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "value", True)
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "type", True)
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_60, "input", value_63, True)
        value_65 = local_t2p_l1219_c8cb06d6da_50
        value_66 = local_t2p_l1205_51ff5ca962_0
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_65, "inst", value_66, True)
        value_68 = local_t2p_l1219_c8cb06d6da_50
        value_69 = local_t2p_l1206_497353d60a_1
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_69, "abort", True)
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
        value_72 = not (value_71)
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_68, "continue", value_74, True)
        value_76 = local_t2p_l1219_c8cb06d6da_50
        value_77 = value_76
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_78], 1)
        local_t2p_l1220_2a7be5cfb2_79 = _Cell(value_79)
        value_81 = local_t2p_l1220_2a7be5cfb2_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_82, True)
        value_84 = value_83
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_85
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7398e50455 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7398e50455(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7398e50455"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7398e50455, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7398e50455:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7398e50455 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7ff25f9d19
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
