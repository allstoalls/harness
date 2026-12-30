# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7463801738 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7463801738(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7463801738"
    if not _by_value:
        local_t2p_l241_ea025e53d8_0 = local_t2p_l241_ea025e53d8_0._value if not local_t2p_l241_ea025e53d8_0._state else local_t2p_l241_ea025e53d8_0.get()
        local_t2p_l242_b6edf2537f_1 = local_t2p_l242_b6edf2537f_1._value if not local_t2p_l242_b6edf2537f_1._state else local_t2p_l242_b6edf2537f_1.get()
        local_t2p_l244_a1c0e986e2_3 = local_t2p_l244_a1c0e986e2_3._value if not local_t2p_l244_a1c0e986e2_3._state else local_t2p_l244_a1c0e986e2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7463801738, unit_51fda80c043a, unit_c145ccf070f2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7463801738:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_b as unit_c145ccf070f2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7463801738 = True
    try:
        value_5 = local_t2p_l244_a1c0e986e2_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l241_ea025e53d8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l242_b6edf2537f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l244_a1c0e986e2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l244_a1c0e986e2_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_c7fd82d7db(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e35963945e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e35963945e(state, local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1, local_t2p_l503_ed16e6bea3_2, local_t2p_l504_6040cb87d3_3, local_t2p_l505_c54c4e8bce_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e35963945e"
    if not _by_value:
        local_t2p_l504_6040cb87d3_3 = local_t2p_l504_6040cb87d3_3._value if not local_t2p_l504_6040cb87d3_3._state else local_t2p_l504_6040cb87d3_3.get()
        local_t2p_l505_c54c4e8bce_4 = local_t2p_l505_c54c4e8bce_4._value if not local_t2p_l505_c54c4e8bce_4._state else local_t2p_l505_c54c4e8bce_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e35963945e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bb69ec3ff107, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e35963945e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_e as unit_bb69ec3ff107
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e35963945e = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l506_edb8dfdf9f_6 = value_6
        value_8 = local_t2p_l506_edb8dfdf9f_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "$ZodCheck", True)
        local_t2p_l507_974132fc1e_12 = value_12
        value_14 = local_t2p_l507_974132fc1e_12
        value_15 = "init"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l508_c00033ee7a_17 = value_17
        value_19 = local_t2p_l507_974132fc1e_12
        value_20 = local_t2p_l508_c00033ee7a_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l509_30ff9f5cf5_21 = value_21
        value_23 = local_t2p_l509_30ff9f5cf5_21
        value_24 = local_t2p_l507_974132fc1e_12
        value_25 = local_t2p_l508_c00033ee7a_17
        value_26 = local_t2p_l504_6040cb87d3_3
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l505_c54c4e8bce_4
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_27, value_29], 2)
        local_t2p_l510_f728cb540b_30 = _Cell(value_30)
        value_32 = local_t2p_l510_f728cb540b_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_33, True)
        value_35 = value_34
        value_36 = local_t2p_l504_6040cb87d3_3
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "_zod", True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "def", True)
        local_t2p_l511_fda375da5f_38 = value_38
        value_40 = local_t2p_l506_edb8dfdf9f_6
        value_41 = local_t2p_l511_fda375da5f_38
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_40, value_41, True)
        value_43 = local_t2p_l511_fda375da5f_38
        value_44 = value_43
        value_45 = value_44
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "when", True)
        local_t2p_l512_06d1e42187_46 = value_46
        value_48 = local_t2p_l512_06d1e42187_46
        value_49 = value_48.tag
        value_50 = value_49 == 0
        value_51 = value_50
        if not value_50:
            value_52 = local_t2p_l512_06d1e42187_46
            value_53 = value_52.tag
            value_54 = value_53 == 1
            value_51 = value_54
        if value_51:
            value_56 = local_t2p_l506_edb8dfdf9f_6
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            local_t2p_l513_e75f8ec5d5_57 = value_57
            value_59 = "when"
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            local_t2p_l514_a1b60fd3d9_60 = value_60
            value_62 = state.global____npm_cache_packages_e149b34141797f1bdf_9cfa64eddc
            value_62 = value_62._value if not value_62._state else value_62.get()
            value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, "_whenHasSize", True)
            local_t2p_l515_5a7553e71f_63 = value_63
            value_65 = local_t2p_l513_e75f8ec5d5_57
            value_66 = local_t2p_l514_a1b60fd3d9_60
            value_67 = local_t2p_l515_5a7553e71f_63
            value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_65, value_66, value_67, True, True)
            value_69 = local_t2p_l515_5a7553e71f_63
            value_70 = value_69
            value_71 = value_70
            value_55 = value_71
        else:
            value_72 = local_t2p_l512_06d1e42187_46
            value_55 = value_72
        value_73 = value_55
        value_74 = local_t2p_l504_6040cb87d3_3
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "_zod", True)
        local_t2p_l516_ae30b01bc5_75 = value_75
        value_77 = "check"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        local_t2p_l517_0d317d136f_78 = value_78
        value_80 = local_t2p_l504_6040cb87d3_3
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l505_c54c4e8bce_4
        value_83 = _Cell(value_82)
        def value_84(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_dfca931766(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                value_87 = _Cell(value_86)
                value_88 = capture1._value if not capture1._state else capture1.get()
                value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                value_90 = _Cell(value_89)
                return value_84(value_87, value_90)
            return _Function(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_dfca931766, invoke, clone, state._function_code(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_dfca931766), (state, capture0, capture1,))
        value_91 = value_84(value_81, value_83)
        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        const input = payload.value;\n        const size = input.size;\n        if (size >= def.minimum)\n            return;\n        payload.issues.push({\n            origin: util.getSizableOrigin(input),\n            code: \"too_small\",\n            minimum: def.minimum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    }", False, True, value_91, True)
        local_t2p_l518_0660c091ee_92 = value_92
        value_94 = local_t2p_l516_ae30b01bc5_75
        value_95 = local_t2p_l517_0d317d136f_78
        value_96 = local_t2p_l518_0660c091ee_92
        value_97 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_94, value_95, value_96, True, True)
        value_98 = local_t2p_l518_0660c091ee_92
        value_99 = value_98
        value_100 = value_99
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_101
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721(state, local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4, local_t2p_l735_f2e3b34d93_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721"
    if not _by_value:
        local_t2p_l730_a369769739_0 = local_t2p_l730_a369769739_0._value if not local_t2p_l730_a369769739_0._state else local_t2p_l730_a369769739_0.get()
        local_t2p_l731_e461b371ea_1 = local_t2p_l731_e461b371ea_1._value if not local_t2p_l731_e461b371ea_1._state else local_t2p_l731_e461b371ea_1.get()
        local_t2p_l735_f2e3b34d93_5 = local_t2p_l735_f2e3b34d93_5._value if not local_t2p_l735_f2e3b34d93_5._state else local_t2p_l735_f2e3b34d93_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721 = True
    try:
        value_7 = local_t2p_l731_e461b371ea_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "pattern", True)
        local_t2p_l736_ceda6febf0_8 = value_8
        value_10 = "lastIndex"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        local_t2p_l737_ae3796d40f_11 = value_11
        value_13 = 0.0
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
        local_t2p_l738_fd51c84d26_14 = value_14
        value_16 = local_t2p_l736_ceda6febf0_8
        value_17 = local_t2p_l737_ae3796d40f_11
        value_18 = local_t2p_l738_fd51c84d26_14
        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_16, value_17, value_18, True, True)
        value_20 = local_t2p_l738_fd51c84d26_14
        value_21 = value_20
        value_22 = value_21
        value_23 = local_t2p_l731_e461b371ea_1
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "pattern", True)
        local_t2p_l739_4aee615c49_24 = value_24
        value_26 = local_t2p_l739_4aee615c49_24
        value_27 = "test"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
        local_t2p_l740_230f100a43_29 = value_29
        value_31 = local_t2p_l739_4aee615c49_24
        value_32 = local_t2p_l740_230f100a43_29
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
        local_t2p_l741_e8080ec6eb_33 = value_33
        value_35 = local_t2p_l741_e8080ec6eb_33
        value_36 = local_t2p_l739_4aee615c49_24
        value_37 = local_t2p_l740_230f100a43_29
        value_38 = local_t2p_l735_f2e3b34d93_5
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "value", True)
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l742_10aee942ea_41 = _Cell(value_41)
        value_43 = local_t2p_l742_10aee942ea_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_44, True)
        value_46 = value_45
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_48
        else:
            pass
        value_49 = local_t2p_l735_f2e3b34d93_5
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "issues", True)
        local_t2p_l743_aba8945b7f_50 = value_50
        value_52 = local_t2p_l743_aba8945b7f_50
        value_53 = "push"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_52, value_54, True)
        local_t2p_l744_2ee26dfba0_55 = value_55
        value_57 = local_t2p_l743_aba8945b7f_50
        value_58 = local_t2p_l744_2ee26dfba0_55
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_57, value_58, True)
        local_t2p_l745_f8b0d923a9_59 = value_59
        value_61 = local_t2p_l745_f8b0d923a9_59
        value_62 = local_t2p_l743_aba8945b7f_50
        value_63 = local_t2p_l744_2ee26dfba0_55
        value_64 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l746_59fb67cb5d_64 = value_64
        value_66 = local_t2p_l746_59fb67cb5d_64
        value_67 = "string"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_66, "origin", value_68, True)
        value_70 = local_t2p_l746_59fb67cb5d_64
        value_71 = "invalid_format"
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_70, "code", value_72, True)
        value_74 = local_t2p_l746_59fb67cb5d_64
        value_75 = local_t2p_l731_e461b371ea_1
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "format", True)
        value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_74, "format", value_76, True)
        value_78 = local_t2p_l746_59fb67cb5d_64
        value_79 = local_t2p_l735_f2e3b34d93_5
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "value", True)
        value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_78, "input", value_80, True)
        value_82 = local_t2p_l746_59fb67cb5d_64
        value_83 = local_t2p_l731_e461b371ea_1
        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "pattern", True)
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l747_6887dac200_87 = value_87
            value_89 = local_t2p_l747_6887dac200_87
            value_90 = local_t2p_l731_e461b371ea_1
            value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "pattern", True)
            local_t2p_l748_c69dc87999_91 = value_91
            value_93 = local_t2p_l748_c69dc87999_91
            value_94 = "toString"
            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
            value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_93, value_95, True)
            local_t2p_l749_43b5bcfde9_96 = value_96
            value_98 = local_t2p_l748_c69dc87999_91
            value_99 = local_t2p_l749_43b5bcfde9_96
            value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_98, value_99, True)
            local_t2p_l750_a99328a5cb_100 = value_100
            value_102 = local_t2p_l750_a99328a5cb_100
            value_103 = local_t2p_l748_c69dc87999_91
            value_104 = local_t2p_l749_43b5bcfde9_96
            value_105 = _Vector([], 0)
            local_t2p_l751_0ff01b33b6_105 = _Cell(value_105)
            value_107 = local_t2p_l751_0ff01b33b6_105
            value_108 = value_107
            value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_102, value_103, value_104, value_108, True)
            value_110 = value_109
            value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_89, "pattern", value_110, True)
            value_112 = local_t2p_l747_6887dac200_87
            value_113 = value_112
            value_86 = value_113
        else:
            value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l752_f592c34038_114 = value_114
            value_116 = local_t2p_l752_f592c34038_114
            value_117 = value_116
            value_86 = value_117
        value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_82, value_86, True)
        value_119 = local_t2p_l746_59fb67cb5d_64
        value_120 = local_t2p_l730_a369769739_0
        value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_119, "inst", value_120, True)
        value_122 = local_t2p_l746_59fb67cb5d_64
        value_123 = local_t2p_l731_e461b371ea_1
        value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_123, "abort", True)
        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_124, True)
        value_126 = not (value_125)
        value_127 = value_126
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_127,))
        value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_122, "continue", value_128, True)
        value_130 = local_t2p_l746_59fb67cb5d_64
        value_131 = value_130
        value_132 = _Cell(value_131)
        value_133 = _Vector([value_132], 1)
        local_t2p_l753_373fe7cb50_133 = _Cell(value_133)
        value_135 = local_t2p_l753_373fe7cb50_133
        value_136 = value_135
        value_137 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_61, value_62, value_63, value_136, True)
        value_138 = value_137
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_139
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10(state, local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10"
    if not _by_value:
        local_t2p_l849_f06c4e3c00_0 = local_t2p_l849_f06c4e3c00_0._value if not local_t2p_l849_f06c4e3c00_0._state else local_t2p_l849_f06c4e3c00_0.get()
        local_t2p_l850_0b696ecda2_1 = local_t2p_l850_0b696ecda2_1._value if not local_t2p_l850_0b696ecda2_1._state else local_t2p_l850_0b696ecda2_1.get()
        local_t2p_l852_424eb2d74c_3 = local_t2p_l852_424eb2d74c_3._value if not local_t2p_l852_424eb2d74c_3._state else local_t2p_l852_424eb2d74c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10, unit_001fbc40a058, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_1 as unit_001fbc40a058
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10 = True
    try:
        value_5 = local_t2p_l852_424eb2d74c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l849_f06c4e3c00_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l850_0b696ecda2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l852_424eb2d74c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l852_424eb2d74c_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_3bf5484c6d(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d = False
def fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2b50fbc14c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7762d41aaa
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e = False
def fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckMinSize", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckStringFormat", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
