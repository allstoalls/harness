# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d4d7a5a7ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_d4d7a5a7ba(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, local_t2p_l14_1e0578a88a_4, local_t2p_l15_c11a0aeb31_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d4d7a5a7ba"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_3 = local_t2p_l13_7c5e0b83ce_3._value if not local_t2p_l13_7c5e0b83ce_3._state else local_t2p_l13_7c5e0b83ce_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4d7a5a7ba, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4d7a5a7ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4d7a5a7ba = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", True, True)
        local_t2p_l16_0ee134e0ea_7 = value_7
        value_9 = local_t2p_l16_0ee134e0ea_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l17_abcbcd630c_12 = value_12
        value_14 = local_t2p_l17_abcbcd630c_12
        value_15 = False
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "success", value_16, True)
        value_18 = local_t2p_l17_abcbcd630c_12
        value_19 = local_t2p_l13_7c5e0b83ce_3
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l14_1e0578a88a_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l15_c11a0aeb31_5
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l16_0ee134e0ea_7
        value_26 = _Cell(value_25)
        def value_27(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return fn____npm_cache_packages_e149b34141797f1bdf_1f96a981c3(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                value_30 = _Cell(value_29)
                value_31 = capture1._value if not capture1._state else capture1.get()
                value_32 = _Cell(value_31)
                value_33 = capture2._value if not capture2._state else capture2.get()
                value_34 = _Cell(value_33)
                value_35 = capture3._value if not capture3._state else capture3.get()
                value_36 = _Cell(value_35)
                return value_27(value_30, value_32, value_34, value_36)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1f96a981c3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1f96a981c3), (state, capture0, capture1, capture2, capture3,))
        value_37 = value_27(value_20, value_22, value_24, value_26)
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "error", 0.0, "get error() {\n            if (!error) {\n                error = new Err(issues.map((iss) => util.finalizeIssue(iss, ctx, core.config())));\n                // finalizeIssue drops `input`, so the built error holds nothing; keeping the raw issues past this point pins the parsed value for the life of the result\n                issues = undefined;\n                ctx = undefined;\n            }\n            return error;\n        }", False, True, value_37, True)
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_18, "error", value_38, value_39, True, True)
        value_41 = local_t2p_l17_abcbcd630c_12
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_43 = local_t2p_l14_1e0578a88a_4
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l15_c11a0aeb31_5
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l16_0ee134e0ea_7
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn____npm_cache_packages_e149b34141797f1bdf_ca95265227(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                value_52 = capture1._value if not capture1._state else capture1.get()
                value_53 = _Cell(value_52)
                value_54 = capture2._value if not capture2._state else capture2.get()
                value_55 = _Cell(value_54)
                return value_49(value_51, value_53, value_55)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ca95265227, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ca95265227), (state, capture0, capture1, capture2,))
        value_56 = value_49(value_44, value_46, value_48)
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "error", 1.0, "set error(e) {\n            error = e;\n            // a replacement makes the getter's branch unreachable, so the captures have to go here too\n            issues = undefined;\n            ctx = undefined;\n        }", False, True, value_56, True)
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_41, "error", value_42, value_57, True, True)
        value_59 = local_t2p_l17_abcbcd630c_12
        value_60 = value_59
        return value_60
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2045cccf4f = False
def fn____npm_cache_packages_e149b34141797f1bdf_2045cccf4f(state, local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1, local_t2p_l242_b6edf2537f_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2045cccf4f"
    if not _by_value:
        local_t2p_l240_b2de68daa3_0 = local_t2p_l240_b2de68daa3_0._value if not local_t2p_l240_b2de68daa3_0._state else local_t2p_l240_b2de68daa3_0.get()
        local_t2p_l241_ea025e53d8_1 = local_t2p_l241_ea025e53d8_1._value if not local_t2p_l241_ea025e53d8_1._state else local_t2p_l241_ea025e53d8_1.get()
        local_t2p_l242_b6edf2537f_2 = local_t2p_l242_b6edf2537f_2._value if not local_t2p_l242_b6edf2537f_2._state else local_t2p_l242_b6edf2537f_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2045cccf4f, unit_16dadfa55a66, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2045cccf4f:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_f as unit_16dadfa55a66
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2045cccf4f = True
    try:
        value_4 = local_t2p_l242_b6edf2537f_2
        value_5 = local_t2p_l242_b6edf2537f_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:1095:1101:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l242_b6edf2537f_2
        value_9 = local_t2p_l240_b2de68daa3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l241_ea025e53d8_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_4f5cb6feb4(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_4f5cb6feb4, invoke, clone, state._function_code(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_4f5cb6feb4), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5424d2e1f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5424d2e1f6(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5424d2e1f6"
    if not _by_value:
        local_t2p_l258_e93f55970c_0 = local_t2p_l258_e93f55970c_0._value if not local_t2p_l258_e93f55970c_0._state else local_t2p_l258_e93f55970c_0.get()
        local_t2p_l259_a965fa378c_1 = local_t2p_l259_a965fa378c_1._value if not local_t2p_l259_a965fa378c_1._state else local_t2p_l259_a965fa378c_1.get()
        local_t2p_l260_14554628c3_2 = local_t2p_l260_14554628c3_2._value if not local_t2p_l260_14554628c3_2._state else local_t2p_l260_14554628c3_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5424d2e1f6, unit_a28d0c353178, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5424d2e1f6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5424d2e1f6 = True
    try:
        value_4 = local_t2p_l260_14554628c3_2
        value_5 = local_t2p_l260_14554628c3_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:1074:1080:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l260_14554628c3_2
        value_9 = local_t2p_l258_e93f55970c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l259_a965fa378c_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_4d537d458c(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_4d537d458c, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_4d537d458c), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1f96a981c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1f96a981c3(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, local_t2p_l349_5e2d6d5316_2, local_t2p_l350_8dda48208b_3, local_t2p_l351_b2d5fd1391_4, local_t2p_l352_a99d0414e6_5, local_t2p_l353_e7ab0aad91_6, local_t2p_l354_3cc7795cc5_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f96a981c3"
    if not _by_value:
        local_t2p_l347_8684e3be51_0 = local_t2p_l347_8684e3be51_0._value if not local_t2p_l347_8684e3be51_0._state else local_t2p_l347_8684e3be51_0.get()
        local_t2p_l348_5ae7dcd2e8_1 = local_t2p_l348_5ae7dcd2e8_1._value if not local_t2p_l348_5ae7dcd2e8_1._state else local_t2p_l348_5ae7dcd2e8_1.get()
        local_t2p_l349_5e2d6d5316_2 = local_t2p_l349_5e2d6d5316_2._value if not local_t2p_l349_5e2d6d5316_2._state else local_t2p_l349_5e2d6d5316_2.get()
        local_t2p_l350_8dda48208b_3 = local_t2p_l350_8dda48208b_3._value if not local_t2p_l350_8dda48208b_3._state else local_t2p_l350_8dda48208b_3.get()
        local_t2p_l351_b2d5fd1391_4 = local_t2p_l351_b2d5fd1391_4._value if not local_t2p_l351_b2d5fd1391_4._state else local_t2p_l351_b2d5fd1391_4.get()
        local_t2p_l352_a99d0414e6_5 = local_t2p_l352_a99d0414e6_5._value if not local_t2p_l352_a99d0414e6_5._state else local_t2p_l352_a99d0414e6_5.get()
        local_t2p_l353_e7ab0aad91_6 = local_t2p_l353_e7ab0aad91_6._value if not local_t2p_l353_e7ab0aad91_6._state else local_t2p_l353_e7ab0aad91_6.get()
        local_t2p_l354_3cc7795cc5_7 = local_t2p_l354_3cc7795cc5_7._value if not local_t2p_l354_3cc7795cc5_7._state else local_t2p_l354_3cc7795cc5_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f96a981c3, unit_9d4e3b4a2f2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f96a981c3:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f96a981c3 = True
    try:
        value_9 = local_t2p_l347_8684e3be51_0
        value_10 = local_t2p_l348_5ae7dcd2e8_1
        value_11 = local_t2p_l349_5e2d6d5316_2
        value_12 = local_t2p_l350_8dda48208b_3
        value_13 = local_t2p_l354_3cc7795cc5_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l351_b2d5fd1391_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l352_a99d0414e6_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l353_e7ab0aad91_6
        value_20 = _Cell(value_19)
        value_21 = unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_114a808af3(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca95265227 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca95265227(state, local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3, local_t2p_l370_2b87c65c33_4, local_t2p_l371_6ecd3c440e_5, local_t2p_l372_e9c71ca793_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca95265227"
    if not _by_value:
        local_t2p_l366_a68c10f84e_0 = local_t2p_l366_a68c10f84e_0._value if not local_t2p_l366_a68c10f84e_0._state else local_t2p_l366_a68c10f84e_0.get()
        local_t2p_l367_14d9630820_1 = local_t2p_l367_14d9630820_1._value if not local_t2p_l367_14d9630820_1._state else local_t2p_l367_14d9630820_1.get()
        local_t2p_l368_362cc58a57_2 = local_t2p_l368_362cc58a57_2._value if not local_t2p_l368_362cc58a57_2._state else local_t2p_l368_362cc58a57_2.get()
        local_t2p_l369_94f30f14f9_3 = local_t2p_l369_94f30f14f9_3._value if not local_t2p_l369_94f30f14f9_3._state else local_t2p_l369_94f30f14f9_3.get()
        local_t2p_l370_2b87c65c33_4 = local_t2p_l370_2b87c65c33_4._value if not local_t2p_l370_2b87c65c33_4._state else local_t2p_l370_2b87c65c33_4.get()
        local_t2p_l371_6ecd3c440e_5 = local_t2p_l371_6ecd3c440e_5._value if not local_t2p_l371_6ecd3c440e_5._state else local_t2p_l371_6ecd3c440e_5.get()
        local_t2p_l372_e9c71ca793_6 = local_t2p_l372_e9c71ca793_6._value if not local_t2p_l372_e9c71ca793_6._state else local_t2p_l372_e9c71ca793_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca95265227, unit_0c8101eb7a9e, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca95265227:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca95265227 = True
    try:
        value_8 = local_t2p_l366_a68c10f84e_0
        value_9 = local_t2p_l367_14d9630820_1
        value_10 = local_t2p_l368_362cc58a57_2
        value_11 = local_t2p_l372_e9c71ca793_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l369_94f30f14f9_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l370_2b87c65c33_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l371_6ecd3c440e_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l372_e9c71ca793_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_b8f6305fcb(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef(state, local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef"
    if not _by_value:
        local_t2p_l377_3c3776ac74_0 = local_t2p_l377_3c3776ac74_0._value if not local_t2p_l377_3c3776ac74_0._state else local_t2p_l377_3c3776ac74_0.get()
        local_t2p_l378_4cbf8bf8ea_1 = local_t2p_l378_4cbf8bf8ea_1._value if not local_t2p_l378_4cbf8bf8ea_1._state else local_t2p_l378_4cbf8bf8ea_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef, unit_16dadfa55a66, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_89ba89eaf5d5, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_f as unit_16dadfa55a66
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef = True
    try:
        value_3 = local_t2p_l378_4cbf8bf8ea_1
        value_4 = local_t2p_l378_4cbf8bf8ea_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "result_3437", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "issues", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "length", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            def value_10():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_10()
                return _Function(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1, invoke, clone, state._function_code(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1), (state, ))
            value_11 = value_10()
            value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_parse_js:2540", "failure", 3.0, "function failure(Err, issues, ctx) {\n    let error;\n    return {\n        success: false,\n        get error() {\n            if (!error) {\n                error = new Err(issues.map((iss) => util.finalizeIssue(iss, ctx, core.config())));\n                // finalizeIssue drops `input`, so the built error holds nothing; keeping the raw issues past this point pins the parsed value for the life of the result\n                issues = undefined;\n                ctx = undefined;\n            }\n            return error;\n        },\n        set error(e) {\n            error = e;\n            // a replacement makes the getter's branch unreachable, so the captures have to go here too\n            issues = undefined;\n            ctx = undefined;\n        },\n    };\n}", True, True, value_11, True)
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_14 = local_t2p_l377_3c3776ac74_0
            value_15 = _Cell(value_14)
            value_16 = local_t2p_l378_4cbf8bf8ea_1
            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, "result_3437", True)
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "issues", True)
            value_19 = _Cell(value_18)
            value_20 = local_t2p_l378_4cbf8bf8ea_1
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "ctx_3372", True)
            value_22 = _Cell(value_21)
            value_23 = _Vector([value_15, value_19, value_22], 3)
            local_t2p_l379_bc5cb47596_23 = _Cell(value_23)
            value_25 = local_t2p_l379_bc5cb47596_23
            value_26 = value_25
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_26, "failure", True, True)
            value_9 = value_27
        else:
            value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l380_2a14d53fa9_28 = value_28
            value_30 = local_t2p_l380_2a14d53fa9_28
            value_31 = True
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
            value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "success", value_32, True)
            value_34 = local_t2p_l380_2a14d53fa9_28
            value_35 = local_t2p_l378_4cbf8bf8ea_1
            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_35, "result_3437", True)
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "value", True)
            value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "data", value_37, True)
            value_39 = local_t2p_l380_2a14d53fa9_28
            value_40 = value_39
            value_9 = value_40
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_9, True)
        value_42 = local_t2p_l378_4cbf8bf8ea_1
        value_43 = local_t2p_l377_3c3776ac74_0
        value_44 = _Cell(value_43)
        def value_45(capture0):
            def invoke(argument1):
                return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_1d6cfcce42(state, capture0, _Cell(argument1))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _storage._copy_e18b50ad06c684(value_46, True)
                value_48 = _Cell(value_47)
                return value_45(value_48)
            return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_1d6cfcce42, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_1d6cfcce42), (state, capture0,))
        value_49 = value_45(value_44)
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_49, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2ad3e3554d = False
def fn____npm_cache_packages_e149b34141797f1bdf_2ad3e3554d(state, local_t2p_l386_24bcf44e94_0, local_t2p_l387_4172b1a838_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2ad3e3554d"
    if not _by_value:
        local_t2p_l386_24bcf44e94_0 = local_t2p_l386_24bcf44e94_0._value if not local_t2p_l386_24bcf44e94_0._state else local_t2p_l386_24bcf44e94_0.get()
        local_t2p_l387_4172b1a838_1 = local_t2p_l387_4172b1a838_1._value if not local_t2p_l387_4172b1a838_1._state else local_t2p_l387_4172b1a838_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ad3e3554d, unit_02428befb117, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ad3e3554d:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ad3e3554d = True
    try:
        value_3 = local_t2p_l387_4172b1a838_1
        value_4 = local_t2p_l387_4172b1a838_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "result_3437", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l387_4172b1a838_1
        value_8 = local_t2p_l386_24bcf44e94_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_350bb34351(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_350bb34351, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_350bb34351), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1dbd7a2f4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_1dbd7a2f4e(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, local_t2p_l433_9754cc4ce1_2, local_t2p_l434_82ee72bd7a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1dbd7a2f4e"
    if not _by_value:
        local_t2p_l431_a3c7a6ae7b_0 = local_t2p_l431_a3c7a6ae7b_0._value if not local_t2p_l431_a3c7a6ae7b_0._state else local_t2p_l431_a3c7a6ae7b_0.get()
        local_t2p_l432_a407c87dff_1 = local_t2p_l432_a407c87dff_1._value if not local_t2p_l432_a407c87dff_1._state else local_t2p_l432_a407c87dff_1.get()
        local_t2p_l434_82ee72bd7a_3 = local_t2p_l434_82ee72bd7a_3._value if not local_t2p_l434_82ee72bd7a_3._state else local_t2p_l434_82ee72bd7a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dbd7a2f4e, unit_51fda80c043a, unit_e3124f21a6ed
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dbd7a2f4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dbd7a2f4e = True
    try:
        value_5 = local_t2p_l434_82ee72bd7a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l431_a3c7a6ae7b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l432_a407c87dff_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l434_82ee72bd7a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_74c329cc52(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dbaeb561c9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dbaeb561c9(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2, local_t2p_l438_aa2616c465_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dbaeb561c9"
    if not _by_value:
        local_t2p_l435_db9aa165d2_0 = local_t2p_l435_db9aa165d2_0._value if not local_t2p_l435_db9aa165d2_0._state else local_t2p_l435_db9aa165d2_0.get()
        local_t2p_l436_f9299e6a57_1 = local_t2p_l436_f9299e6a57_1._value if not local_t2p_l436_f9299e6a57_1._state else local_t2p_l436_f9299e6a57_1.get()
        local_t2p_l438_aa2616c465_3 = local_t2p_l438_aa2616c465_3._value if not local_t2p_l438_aa2616c465_3._state else local_t2p_l438_aa2616c465_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dbaeb561c9, unit_51fda80c043a, unit_9d4e3b4a2f2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dbaeb561c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dbaeb561c9 = True
    try:
        value_5 = local_t2p_l436_f9299e6a57_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l438_aa2616c465_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l435_db9aa165d2_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l438_aa2616c465_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l438_aa2616c465_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l438_aa2616c465_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_6c37edc49b(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a = False
def fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, local_t2p_l487_b0a398fc1c_2, local_t2p_l488_78b76163f2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a"
    if not _by_value:
        local_t2p_l485_5c45851d91_0 = local_t2p_l485_5c45851d91_0._value if not local_t2p_l485_5c45851d91_0._state else local_t2p_l485_5c45851d91_0.get()
        local_t2p_l486_cac44bebe9_1 = local_t2p_l486_cac44bebe9_1._value if not local_t2p_l486_cac44bebe9_1._state else local_t2p_l486_cac44bebe9_1.get()
        local_t2p_l488_78b76163f2_3 = local_t2p_l488_78b76163f2_3._value if not local_t2p_l488_78b76163f2_3._state else local_t2p_l488_78b76163f2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a, unit_51fda80c043a, unit_aec0e51b2d6e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a = True
    try:
        value_5 = local_t2p_l486_cac44bebe9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l488_78b76163f2_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l485_5c45851d91_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l488_78b76163f2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l488_78b76163f2_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_897511d883(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d63f122b8f = False
def fn____npm_cache_packages_e149b34141797f1bdf_d63f122b8f(state, local_t2p_l565_579a05e406_0, local_t2p_l566_9f1d9cc683_1, local_t2p_l567_87123bd059_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d63f122b8f"
    if not _by_value:
        local_t2p_l565_579a05e406_0 = local_t2p_l565_579a05e406_0._value if not local_t2p_l565_579a05e406_0._state else local_t2p_l565_579a05e406_0.get()
        local_t2p_l566_9f1d9cc683_1 = local_t2p_l566_9f1d9cc683_1._value if not local_t2p_l566_9f1d9cc683_1._state else local_t2p_l566_9f1d9cc683_1.get()
        local_t2p_l567_87123bd059_2 = local_t2p_l567_87123bd059_2._value if not local_t2p_l567_87123bd059_2._state else local_t2p_l567_87123bd059_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d63f122b8f, unit_0c8101eb7a9e, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d63f122b8f:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d63f122b8f = True
    try:
        value_4 = local_t2p_l567_87123bd059_2
        value_5 = local_t2p_l567_87123bd059_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "_ctx_6648", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l568_4d938ee070_9 = value_9
            value_11 = local_t2p_l568_4d938ee070_9
            value_12 = local_t2p_l567_87123bd059_2
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, "_ctx_6648", True)
            value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_11, value_13, True)
            value_15 = local_t2p_l568_4d938ee070_9
            value_16 = "backward"
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "direction", value_17, True)
            value_19 = local_t2p_l568_4d938ee070_9
            value_20 = value_19
            value_8 = value_20
        else:
            value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l569_e4066fede4_21 = value_21
            value_23 = local_t2p_l569_e4066fede4_21
            value_24 = "backward"
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "direction", value_25, True)
            value_27 = local_t2p_l569_e4066fede4_21
            value_28 = value_27
            value_8 = value_28
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_8, True)
        value_30 = local_t2p_l567_87123bd059_2
        value_31 = local_t2p_l565_579a05e406_0
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l566_9f1d9cc683_1
        value_34 = _Cell(value_33)
        def value_35(capture0, capture1):
            def invoke(argument2):
                return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_d4d0cac0be(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                value_38 = capture1._value if not capture1._state else capture1.get()
                value_39 = _Cell(value_38)
                return value_35(value_37, value_39)
            return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_d4d0cac0be, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_d4d0cac0be), (state, capture0, capture1,))
        value_40 = value_35(value_32, value_34)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_33edb1d715 = False
def fn____npm_cache_packages_e149b34141797f1bdf_33edb1d715(state, local_t2p_l652_5894f26a25_0, local_t2p_l653_07b27e793e_1, local_t2p_l654_678a640f03_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_33edb1d715"
    if not _by_value:
        local_t2p_l652_5894f26a25_0 = local_t2p_l652_5894f26a25_0._value if not local_t2p_l652_5894f26a25_0._state else local_t2p_l652_5894f26a25_0.get()
        local_t2p_l653_07b27e793e_1 = local_t2p_l653_07b27e793e_1._value if not local_t2p_l653_07b27e793e_1._state else local_t2p_l653_07b27e793e_1.get()
        local_t2p_l654_678a640f03_2 = local_t2p_l654_678a640f03_2._value if not local_t2p_l654_678a640f03_2._state else local_t2p_l654_678a640f03_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_33edb1d715, unit_64e3f6c26f55, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_33edb1d715:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_33edb1d715 = True
    try:
        value_4 = local_t2p_l654_678a640f03_2
        value_5 = local_t2p_l654_678a640f03_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:7050:7056:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l654_678a640f03_2
        value_9 = local_t2p_l652_5894f26a25_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l653_07b27e793e_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_efd5eaed83(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_efd5eaed83, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_efd5eaed83), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1057c8efb5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1057c8efb5(state, local_t2p_l729_b24802e782_0, local_t2p_l730_a369769739_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1057c8efb5"
    if not _by_value:
        local_t2p_l729_b24802e782_0 = local_t2p_l729_b24802e782_0._value if not local_t2p_l729_b24802e782_0._state else local_t2p_l729_b24802e782_0.get()
        local_t2p_l730_a369769739_1 = local_t2p_l730_a369769739_1._value if not local_t2p_l730_a369769739_1._state else local_t2p_l730_a369769739_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1057c8efb5, unit_232313f05355, unit_36bc92ef753e, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1057c8efb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1057c8efb5 = True
    try:
        value_3 = local_t2p_l730_a369769739_1
        value_4 = local_t2p_l730_a369769739_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "_ctx_7807", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l731_e461b371ea_8 = value_8
            value_10 = local_t2p_l731_e461b371ea_8
            value_11 = local_t2p_l730_a369769739_1
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, "_ctx_7807", True)
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_10, value_12, True)
            value_14 = local_t2p_l731_e461b371ea_8
            value_15 = "backward"
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
            value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "direction", value_16, True)
            value_18 = local_t2p_l731_e461b371ea_8
            value_19 = value_18
            value_7 = value_19
        else:
            value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l732_e28acc78b3_20 = value_20
            value_22 = local_t2p_l732_e28acc78b3_20
            value_23 = "backward"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "direction", value_24, True)
            value_26 = local_t2p_l732_e28acc78b3_20
            value_27 = value_26
            value_7 = value_27
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_7, True)
        value_29 = local_t2p_l730_a369769739_1
        value_30 = local_t2p_l729_b24802e782_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                value_35 = _Cell(value_34)
                return value_32(value_35)
            return _Function(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd, invoke, clone, state._function_code(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd), (state, capture0,))
        value_36 = value_32(value_31)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0da10fcaea = False
def fn____npm_cache_packages_e149b34141797f1bdf_0da10fcaea(state, local_t2p_l747_6887dac200_0, local_t2p_l748_c69dc87999_1, local_t2p_l749_43b5bcfde9_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0da10fcaea"
    if not _by_value:
        local_t2p_l747_6887dac200_0 = local_t2p_l747_6887dac200_0._value if not local_t2p_l747_6887dac200_0._state else local_t2p_l747_6887dac200_0.get()
        local_t2p_l748_c69dc87999_1 = local_t2p_l748_c69dc87999_1._value if not local_t2p_l748_c69dc87999_1._state else local_t2p_l748_c69dc87999_1.get()
        local_t2p_l749_43b5bcfde9_2 = local_t2p_l749_43b5bcfde9_2._value if not local_t2p_l749_43b5bcfde9_2._state else local_t2p_l749_43b5bcfde9_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0da10fcaea, unit_0260a531f05d, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0da10fcaea:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0da10fcaea = True
    try:
        value_4 = local_t2p_l748_c69dc87999_1
        value_5 = local_t2p_l749_43b5bcfde9_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l750_a99328a5cb_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l750_a99328a5cb_6
                value_11 = local_t2p_l749_43b5bcfde9_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:7792:7798:parameterInput", value_12, True)
                value_14 = local_t2p_l750_a99328a5cb_6
                value_15 = local_t2p_l749_43b5bcfde9_2
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, "@t2:async:7800:7805:parameterInput", value_16, True)
                value_18 = local_t2p_l750_a99328a5cb_6
                value_19 = local_t2p_l749_43b5bcfde9_2
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_18, "@t2:async:7807:7811:parameterInput", value_20, True)
                value_22 = local_t2p_l750_a99328a5cb_6
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_22, "schema_7792", "schema", True, True)
                value_24 = local_t2p_l750_a99328a5cb_6
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_24, "value_7800", "value", True, True)
                value_26 = local_t2p_l750_a99328a5cb_6
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, "_ctx_7807", "_ctx", True, True)
                value_28 = local_t2p_l750_a99328a5cb_6
                value_29 = local_t2p_l747_6887dac200_0
                value_30 = _Cell(value_29)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_9bd3b04405(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0._value if not capture0._state else capture0.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        return value_31(value_34)
                    return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_9bd3b04405, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_9bd3b04405), (state, capture0,))
                value_35 = value_31(value_30)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_28, value_35, True)
                raise _Return(value_36)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l751_0ff01b33b6_36 = _Cell(value_9.value)
                    value_38 = local_t2p_l750_a99328a5cb_6
                    value_39 = local_t2p_l751_0ff01b33b6_36._value if not local_t2p_l751_0ff01b33b6_36._state else local_t2p_l751_0ff01b33b6_36.get()
                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_38, value_39, True)
                    value_41 = local_t2p_l750_a99328a5cb_6
                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_41, True)
                    raise _Return(value_42)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_721eb31d00 = False
def fn____npm_cache_packages_e149b34141797f1bdf_721eb31d00(state, local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_721eb31d00"
    if not _by_value:
        local_t2p_l772_01e028b4d2_0 = local_t2p_l772_01e028b4d2_0._value if not local_t2p_l772_01e028b4d2_0._state else local_t2p_l772_01e028b4d2_0.get()
        local_t2p_l773_25a2d54c13_1 = local_t2p_l773_25a2d54c13_1._value if not local_t2p_l773_25a2d54c13_1._state else local_t2p_l773_25a2d54c13_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_721eb31d00, unit_a28d0c353178, unit_ca6ee9c8fcbb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_721eb31d00:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_c as unit_ca6ee9c8fcbb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_721eb31d00 = True
    try:
        value_3 = local_t2p_l773_25a2d54c13_1
        value_4 = local_t2p_l773_25a2d54c13_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:8112:8116:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l773_25a2d54c13_1
        value_8 = local_t2p_l772_01e028b4d2_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_36d9674b42(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_36d9674b42, invoke, clone, state._function_code(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_36d9674b42), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d32bba2c1a = False
def fn____npm_cache_packages_e149b34141797f1bdf_d32bba2c1a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d32bba2c1a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d32bba2c1a, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d32bba2c1a:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d32bba2c1a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_749cf58175
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4857a31ee3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4857a31ee3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4857a31ee3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4857a31ee3, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4857a31ee3:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4857a31ee3 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1f1794ad1a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2f68b2de2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2f68b2de2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2f68b2de2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2f68b2de2, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2f68b2de2:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2f68b2de2 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_723dbf87ac
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_252999602a = False
def fn____npm_cache_packages_e149b34141797f1bdf_252999602a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_252999602a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_252999602a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_252999602a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_252999602a = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_safeEncode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
