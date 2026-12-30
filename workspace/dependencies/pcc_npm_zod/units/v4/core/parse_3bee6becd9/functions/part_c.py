# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_eeebf57858 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eeebf57858(state, local_t2p_l229_5aaa784563_0, local_t2p_l230_8e22a7c75d_1, local_t2p_l231_a364d5672e_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eeebf57858"
    if not _by_value:
        local_t2p_l229_5aaa784563_0 = local_t2p_l229_5aaa784563_0._value if not local_t2p_l229_5aaa784563_0._state else local_t2p_l229_5aaa784563_0.get()
        local_t2p_l230_8e22a7c75d_1 = local_t2p_l230_8e22a7c75d_1._value if not local_t2p_l230_8e22a7c75d_1._state else local_t2p_l230_8e22a7c75d_1.get()
        local_t2p_l231_a364d5672e_2 = local_t2p_l231_a364d5672e_2._value if not local_t2p_l231_a364d5672e_2._state else local_t2p_l231_a364d5672e_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eeebf57858, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e3124f21a6ed
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eeebf57858:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eeebf57858 = True
    try:
        value_4 = local_t2p_l231_a364d5672e_2
        value_5 = local_t2p_l231_a364d5672e_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "_ctx_1089", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l232_30d45adcf1_9 = value_9
            value_11 = local_t2p_l232_30d45adcf1_9
            value_12 = local_t2p_l231_a364d5672e_2
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, "_ctx_1089", True)
            value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_11, value_13, True)
            value_15 = local_t2p_l232_30d45adcf1_9
            value_16 = True
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "async", value_17, True)
            value_19 = local_t2p_l232_30d45adcf1_9
            value_20 = value_19
            value_8 = value_20
        else:
            value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l233_e0ea624ee3_21 = value_21
            value_23 = local_t2p_l233_e0ea624ee3_21
            value_24 = True
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "async", value_25, True)
            value_27 = local_t2p_l233_e0ea624ee3_21
            value_28 = value_27
            value_8 = value_28
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_8, True)
        value_30 = local_t2p_l231_a364d5672e_2
        value_31 = local_t2p_l229_5aaa784563_0
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l230_8e22a7c75d_1
        value_34 = _Cell(value_33)
        def value_35(capture0, capture1):
            def invoke(argument2):
                return unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_7528c15817(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                value_39 = capture1._value if not capture1._state else capture1.get()
                value_40 = _Cell(value_39)
                return value_35(value_38, value_40)
            return _Function(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_7528c15817, invoke, clone, state._function_code(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_7528c15817), (state, capture0, capture1,))
        value_41 = value_35(value_32, value_34)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_41, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b2e665033 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b2e665033(state, local_t2p_l470_0dc2b312c2_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b2e665033"
    if not _by_value:
        local_t2p_l470_0dc2b312c2_0 = local_t2p_l470_0dc2b312c2_0._value if not local_t2p_l470_0dc2b312c2_0._state else local_t2p_l470_0dc2b312c2_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b2e665033, unit_2bd129bcdd53, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b2e665033:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b2e665033 = True
    try:
        value_2 = local_t2p_l470_0dc2b312c2_0
        value_3 = local_t2p_l470_0dc2b312c2_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "ctx_5594", value_4, True)
        value_6 = local_t2p_l470_0dc2b312c2_0
        def value_7():
            def invoke(argument0):
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_7981696c06(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_7981696c06, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_7981696c06), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44a2b9b441 = False
def fn____npm_cache_packages_e149b34141797f1bdf_44a2b9b441(state, local_t2p_l489_42336b02b8_0, local_t2p_l490_58e23165ad_1, local_t2p_l491_126243e8fb_2, local_t2p_l492_e3178678e3_3, local_t2p_l493_fa8f39ed4f_4, local_t2p_l494_ab787e6efb_5, local_t2p_l495_67f356c5ec_6, local_t2p_l496_5b2a6fdfe1_7, local_t2p_l497_ae6655a79d_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44a2b9b441"
    if not _by_value:
        local_t2p_l489_42336b02b8_0 = local_t2p_l489_42336b02b8_0._value if not local_t2p_l489_42336b02b8_0._state else local_t2p_l489_42336b02b8_0.get()
        local_t2p_l490_58e23165ad_1 = local_t2p_l490_58e23165ad_1._value if not local_t2p_l490_58e23165ad_1._state else local_t2p_l490_58e23165ad_1.get()
        local_t2p_l494_ab787e6efb_5 = local_t2p_l494_ab787e6efb_5._value if not local_t2p_l494_ab787e6efb_5._state else local_t2p_l494_ab787e6efb_5.get()
        local_t2p_l495_67f356c5ec_6 = local_t2p_l495_67f356c5ec_6._value if not local_t2p_l495_67f356c5ec_6._state else local_t2p_l495_67f356c5ec_6.get()
        local_t2p_l496_5b2a6fdfe1_7 = local_t2p_l496_5b2a6fdfe1_7._value if not local_t2p_l496_5b2a6fdfe1_7._state else local_t2p_l496_5b2a6fdfe1_7.get()
        local_t2p_l497_ae6655a79d_8 = local_t2p_l497_ae6655a79d_8._value if not local_t2p_l497_ae6655a79d_8._state else local_t2p_l497_ae6655a79d_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44a2b9b441, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_dbbe94e869d8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44a2b9b441:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44a2b9b441 = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctx", False, True)
        local_t2p_l498_469f77a78e_10 = value_10
        value_12 = local_t2p_l498_469f77a78e_10
        value_13 = local_t2p_l496_5b2a6fdfe1_7
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l499_e1383f4d52_16 = value_16
            value_18 = local_t2p_l499_e1383f4d52_16
            value_19 = local_t2p_l496_5b2a6fdfe1_7
            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_18, value_19, True)
            value_21 = local_t2p_l499_e1383f4d52_16
            value_22 = "backward"
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "direction", value_23, True)
            value_25 = local_t2p_l499_e1383f4d52_16
            value_26 = value_25
            value_15 = value_26
        else:
            value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l500_93817ce5d7_27 = value_27
            value_29 = local_t2p_l500_93817ce5d7_27
            value_30 = "backward"
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
            value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "direction", value_31, True)
            value_33 = local_t2p_l500_93817ce5d7_27
            value_34 = value_33
            value_15 = value_34
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_15, True)
        value_36 = local_t2p_l489_42336b02b8_0
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_39 = local_t2p_l494_ab787e6efb_5
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l495_67f356c5ec_6
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l498_469f77a78e_10
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
        value_45 = _Cell(value_44)
        def value_46():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_46()
            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a), (state, ))
        value_47 = value_46()
        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_parse_js:217", "finalizeParams", 2.0, "function finalizeParams(callee, params) {\n    return { callee: params?.callee ?? callee, Err: params?.Err };\n}", True, True, value_47, True)
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_50 = local_t2p_l490_58e23165ad_1
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l497_ae6655a79d_8
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_52, value_54], 2)
        local_t2p_l501_1fb8749e80_55 = _Cell(value_55)
        value_57 = local_t2p_l501_1fb8749e80_55
        value_58 = value_57
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_48, value_49, value_58, "finalizeParams", True, True)
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_40, value_42, value_45, value_60], 4)
        local_t2p_l502_99e128b1e4_61 = _Cell(value_61)
        value_63 = local_t2p_l502_99e128b1e4_61
        value_64 = value_63
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_37, value_38, value_64, "parse", True, True)
        return value_65
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_66
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bfcd0d16dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_bfcd0d16dd(state, local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1, local_t2p_l511_fda375da5f_2, local_t2p_l512_06d1e42187_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bfcd0d16dd"
    if not _by_value:
        local_t2p_l512_06d1e42187_3 = local_t2p_l512_06d1e42187_3._value if not local_t2p_l512_06d1e42187_3._state else local_t2p_l512_06d1e42187_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfcd0d16dd, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfcd0d16dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfcd0d16dd = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parse", False, True)
        local_t2p_l513_e75f8ec5d5_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fn", False, True)
        local_t2p_l514_a1b60fd3d9_7 = value_7
        value_9 = local_t2p_l513_e75f8ec5d5_5
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_ce482f7658
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "_parse", True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l512_06d1e42187_3
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l515_5a7553e71f_15 = _Cell(value_15)
        value_17 = local_t2p_l515_5a7553e71f_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "_parse", True, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_19, True)
        value_21 = local_t2p_l514_a1b60fd3d9_7
        value_22 = local_t2p_l513_e75f8ec5d5_5
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l514_a1b60fd3d9_7
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_9347e30262(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _Cell(value_29)
                return value_26(value_28, value_30)
            return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_9347e30262, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_9347e30262), (state, capture0, capture1,))
        value_31 = value_26(value_23, value_25)
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "fn", 4.0, "(schema, value, _ctx, _params) => {\n        const ctx = _ctx ? { ..._ctx, direction: \"backward\" } : { direction: \"backward\" };\n        return parse(schema, value, ctx, finalizeParams(fn, _params));\n    }", False, True, value_31, True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_32, True)
        value_34 = local_t2p_l514_a1b60fd3d9_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44b8d7a452 = False
def fn____npm_cache_packages_e149b34141797f1bdf_44b8d7a452(state, local_t2p_l516_ae30b01bc5_0, local_t2p_l517_0d317d136f_1, local_t2p_l518_0660c091ee_2, local_t2p_l519_8cffd8b1b1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44b8d7a452"
    if not _by_value:
        local_t2p_l516_ae30b01bc5_0 = local_t2p_l516_ae30b01bc5_0._value if not local_t2p_l516_ae30b01bc5_0._state else local_t2p_l516_ae30b01bc5_0.get()
        local_t2p_l517_0d317d136f_1 = local_t2p_l517_0d317d136f_1._value if not local_t2p_l517_0d317d136f_1._state else local_t2p_l517_0d317d136f_1.get()
        local_t2p_l519_8cffd8b1b1_3 = local_t2p_l519_8cffd8b1b1_3._value if not local_t2p_l519_8cffd8b1b1_3._state else local_t2p_l519_8cffd8b1b1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44b8d7a452, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44b8d7a452:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44b8d7a452 = True
    try:
        value_5 = local_t2p_l519_8cffd8b1b1_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l516_ae30b01bc5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l517_0d317d136f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l519_8cffd8b1b1_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_bfcd0d16dd(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4a10cf08ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_4a10cf08ef(state, local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4a10cf08ef"
    if not _by_value:
        local_t2p_l582_9d7e92cd4c_0 = local_t2p_l582_9d7e92cd4c_0._value if not local_t2p_l582_9d7e92cd4c_0._state else local_t2p_l582_9d7e92cd4c_0.get()
        local_t2p_l583_86a49d153c_1 = local_t2p_l583_86a49d153c_1._value if not local_t2p_l583_86a49d153c_1._state else local_t2p_l583_86a49d153c_1.get()
        local_t2p_l584_57f02854f9_2 = local_t2p_l584_57f02854f9_2._value if not local_t2p_l584_57f02854f9_2._state else local_t2p_l584_57f02854f9_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a10cf08ef, unit_5c9e608c7107, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a10cf08ef:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a10cf08ef = True
    try:
        value_4 = local_t2p_l584_57f02854f9_2
        value_5 = local_t2p_l584_57f02854f9_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:6648:6652:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l584_57f02854f9_2
        value_9 = local_t2p_l582_9d7e92cd4c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l583_86a49d153c_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_10c9758d9e(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_10c9758d9e, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_10c9758d9e), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7932bfa432 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7932bfa432(state, local_t2p_l661_e945fede9b_0, local_t2p_l662_a458eb8ed8_1, local_t2p_l663_97fcd78a94_2, local_t2p_l664_0e5f0726fa_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7932bfa432"
    if not _by_value:
        local_t2p_l664_0e5f0726fa_3 = local_t2p_l664_0e5f0726fa_3._value if not local_t2p_l664_0e5f0726fa_3._state else local_t2p_l664_0e5f0726fa_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7932bfa432, unit_5c9e608c7107, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7932bfa432:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7932bfa432 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parseAsync", False, True)
        local_t2p_l665_f03452befc_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fn", False, True)
        local_t2p_l666_e16dd55cc3_7 = value_7
        value_9 = local_t2p_l665_f03452befc_5
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_9d485db76c
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "_parseAsync", True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l664_0e5f0726fa_3
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l667_78a377b956_15 = _Cell(value_15)
        value_17 = local_t2p_l667_78a377b956_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "_parseAsync", True, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_19, True)
        value_21 = local_t2p_l666_e16dd55cc3_7
        value_22 = local_t2p_l665_f03452befc_5
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l666_e16dd55cc3_7
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_d447421254(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _Cell(value_29)
                return value_26(value_28, value_30)
            return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_d447421254, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_d447421254), (state, capture0, capture1,))
        value_31 = value_26(value_23, value_25)
        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "fn", 4.0, value_31, True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_32, True)
        value_34 = local_t2p_l666_e16dd55cc3_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c8004dcb73 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c8004dcb73(state, local_t2p_l684_6b13b4dad6_0, local_t2p_l685_bed57af6b0_1, local_t2p_l686_92366ffb5a_2, local_t2p_l687_bc56bf406b_3, local_t2p_l688_493fa9e565_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8004dcb73"
    if not _by_value:
        local_t2p_l684_6b13b4dad6_0 = local_t2p_l684_6b13b4dad6_0._value if not local_t2p_l684_6b13b4dad6_0._state else local_t2p_l684_6b13b4dad6_0.get()
        local_t2p_l685_bed57af6b0_1 = local_t2p_l685_bed57af6b0_1._value if not local_t2p_l685_bed57af6b0_1._state else local_t2p_l685_bed57af6b0_1.get()
        local_t2p_l686_92366ffb5a_2 = local_t2p_l686_92366ffb5a_2._value if not local_t2p_l686_92366ffb5a_2._state else local_t2p_l686_92366ffb5a_2.get()
        local_t2p_l688_493fa9e565_4 = local_t2p_l688_493fa9e565_4._value if not local_t2p_l688_493fa9e565_4._state else local_t2p_l688_493fa9e565_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8004dcb73, unit_0260a531f05d, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8004dcb73:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8004dcb73 = True
    try:
        value_6 = local_t2p_l684_6b13b4dad6_0
        value_7 = local_t2p_l688_493fa9e565_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l685_bed57af6b0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l686_92366ffb5a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l688_493fa9e565_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l688_493fa9e565_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l688_493fa9e565_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_59a644de7f(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_36d9674b42 = False
def fn____npm_cache_packages_e149b34141797f1bdf_36d9674b42(state, local_t2p_l770_844ab64cac_0, local_t2p_l771_ef86241590_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_36d9674b42"
    if not _by_value:
        local_t2p_l770_844ab64cac_0 = local_t2p_l770_844ab64cac_0._value if not local_t2p_l770_844ab64cac_0._state else local_t2p_l770_844ab64cac_0.get()
        local_t2p_l771_ef86241590_1 = local_t2p_l771_ef86241590_1._value if not local_t2p_l771_ef86241590_1._state else local_t2p_l771_ef86241590_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_36d9674b42, unit_a28d0c353178, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_36d9674b42:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_36d9674b42 = True
    try:
        value_3 = local_t2p_l771_ef86241590_1
        value_4 = local_t2p_l771_ef86241590_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "_ctx_8112", value_5, True)
        value_7 = local_t2p_l771_ef86241590_1
        value_8 = local_t2p_l770_844ab64cac_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_cf33001984(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_cf33001984, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_cf33001984), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_343c114b8c = False
def fn____npm_cache_packages_e149b34141797f1bdf_343c114b8c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_343c114b8c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_343c114b8c, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_343c114b8c:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_343c114b8c = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9d485db76c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5cfa3820ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_5cfa3820ac(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5cfa3820ac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cfa3820ac, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cfa3820ac:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cfa3820ac = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_00effc7110
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c2a0d98ad3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c2a0d98ad3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c2a0d98ad3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2a0d98ad3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2a0d98ad3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2a0d98ad3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "decodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
