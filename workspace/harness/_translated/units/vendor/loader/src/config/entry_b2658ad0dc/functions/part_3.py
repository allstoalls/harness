# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e(state) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e, unit_5f1acd6a945c, unit_74c57addc6ff, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e = True
    try:
        value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc(state, local_t2p_l228_6a7fb1bc94_0, local_t2p_l229_5aaa784563_1, local_t2p_l230_8e22a7c75d_2, local_t2p_l231_a364d5672e_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc"
    if not _by_value:
        local_t2p_l228_6a7fb1bc94_0 = local_t2p_l228_6a7fb1bc94_0._value if not local_t2p_l228_6a7fb1bc94_0._state else local_t2p_l228_6a7fb1bc94_0.get()
        local_t2p_l229_5aaa784563_1 = local_t2p_l229_5aaa784563_1._value if not local_t2p_l229_5aaa784563_1._state else local_t2p_l229_5aaa784563_1.get()
        local_t2p_l230_8e22a7c75d_2 = local_t2p_l230_8e22a7c75d_2._value if not local_t2p_l230_8e22a7c75d_2._state else local_t2p_l230_8e22a7c75d_2.get()
        local_t2p_l231_a364d5672e_3 = local_t2p_l231_a364d5672e_3._value if not local_t2p_l231_a364d5672e_3._state else local_t2p_l231_a364d5672e_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc, unit_5050791fda55, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc = True
    try:
        value_5 = local_t2p_l231_a364d5672e_3
        value_6 = local_t2p_l231_a364d5672e_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "fiber", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "ctx", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "fiber", True)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10, True)
        value_12 = local_t2p_l231_a364d5672e_3
        value_13 = local_t2p_l228_6a7fb1bc94_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l229_5aaa784563_1
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l230_8e22a7c75d_2
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_626123d11b(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _Cell(value_23)
                value_25 = capture2._value if not capture2._state else capture2.get()
                value_26 = _Cell(value_25)
                return value_19(value_22, value_24, value_26)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_626123d11b, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_626123d11b), (state, capture0, capture1, capture2,))
        value_27 = value_19(value_14, value_16, value_18)
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_27, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a5720c5eee = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_a5720c5eee(state, local_t2p_l385_56d5c46ce1_0, local_t2p_l386_24bcf44e94_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_a5720c5eee"
    if not _by_value:
        local_t2p_l385_56d5c46ce1_0 = local_t2p_l385_56d5c46ce1_0._value if not local_t2p_l385_56d5c46ce1_0._state else local_t2p_l385_56d5c46ce1_0.get()
        local_t2p_l386_24bcf44e94_1 = local_t2p_l386_24bcf44e94_1._value if not local_t2p_l386_24bcf44e94_1._state else local_t2p_l386_24bcf44e94_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a5720c5eee, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d7b471c6ca99, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a5720c5eee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a5720c5eee = True
    try:
        value_3 = local_t2p_l386_24bcf44e94_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l387_4172b1a838_4 = value_4
        value_6 = local_t2p_l387_4172b1a838_4
        value_7 = "keys"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l388_6f31287587_9 = value_9
        value_11 = local_t2p_l387_4172b1a838_4
        value_12 = local_t2p_l388_6f31287587_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l389_3da7494dc8_13 = value_13
        value_15 = local_t2p_l389_3da7494dc8_13
        value_16 = local_t2p_l387_4172b1a838_4
        value_17 = local_t2p_l388_6f31287587_9
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l390_a7b6cdc305_18 = value_18
        value_20 = local_t2p_l390_a7b6cdc305_18
        value_21 = local_t2p_l386_24bcf44e94_1
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_21, True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "options", True)
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_20, value_23, True)
        value_25 = local_t2p_l390_a7b6cdc305_18
        value_26 = local_t2p_l386_24bcf44e94_1
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, "legacy_4640", True)
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_27, True)
        value_29 = local_t2p_l390_a7b6cdc305_18
        value_30 = value_29
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l391_0a6d4143c5_32 = _Cell(value_32)
        value_34 = local_t2p_l391_0a6d4143c5_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_35, True)
        value_37 = value_36
        local_t2p_l392_0156687b58_37 = value_37
        value_39 = local_t2p_l392_0156687b58_37
        value_40 = "filter"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l393_684f42a4bb_42 = value_42
        value_44 = local_t2p_l392_0156687b58_37
        value_45 = local_t2p_l393_684f42a4bb_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l394_ee865972b1_46 = value_46
        value_48 = local_t2p_l394_ee865972b1_46
        value_49 = local_t2p_l392_0156687b58_37
        value_50 = local_t2p_l393_684f42a4bb_42
        value_51 = local_t2p_l385_56d5c46ce1_0
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l386_24bcf44e94_1
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_53, True)
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l386_24bcf44e94_1
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_56, "legacy_4640", True)
        value_58 = _Cell(value_57)
        def value_59(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ca_9907d1199a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_60 = capture0._value if not capture0._state else capture0.get()
                value_61 = _Cell(value_60)
                value_62 = capture1._value if not capture1._state else capture1.get()
                value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                value_64 = _Cell(value_63)
                value_65 = capture2._value if not capture2._state else capture2.get()
                value_66 = _Cell(value_65)
                return value_59(value_61, value_64, value_66)
            return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ca_9907d1199a, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ca_9907d1199a), (state, capture0, capture1, capture2,))
        value_67 = value_59(value_52, value_55, value_58)
        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_67, True)
        value_69 = _Cell(value_68)
        value_70 = _Vector([value_69], 1)
        local_t2p_l395_a63f6b0a08_70 = _Cell(value_70)
        value_72 = local_t2p_l395_a63f6b0a08_70
        value_73 = value_72
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_73, True)
        value_75 = value_74
        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_75, True)
        value_77 = local_t2p_l386_24bcf44e94_1
        value_78 = local_t2p_l385_56d5c46ce1_0
        value_79 = _Cell(value_78)
        def value_80(capture0):
            def invoke(argument1):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_f7f51df8f6(state, capture0, _Cell(argument1))
            def clone():
                value_81 = capture0._value if not capture0._state else capture0.get()
                value_82 = _Cell(value_81)
                return value_80(value_82)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_f7f51df8f6, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_f7f51df8f6), (state, capture0,))
        value_83 = value_80(value_79)
        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_77, value_83, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1bb449bc22 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_1bb449bc22(state, local_t2p_l467_77efe3b9a4_0, local_t2p_l468_2160f67ed6_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_1bb449bc22"
    if not _by_value:
        local_t2p_l467_77efe3b9a4_0 = local_t2p_l467_77efe3b9a4_0._value if not local_t2p_l467_77efe3b9a4_0._state else local_t2p_l467_77efe3b9a4_0.get()
        local_t2p_l468_2160f67ed6_1 = local_t2p_l468_2160f67ed6_1._value if not local_t2p_l468_2160f67ed6_1._state else local_t2p_l468_2160f67ed6_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1bb449bc22, unit_2ba5cc3acfc5, unit_5286cd2fb179, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1bb449bc22:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1bb449bc22 = True
    try:
        value_3 = local_t2p_l468_2160f67ed6_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = _storage._equal_e18b50ad06c684(value_4, value_5)
        if value_6:
            value_7 = local_t2p_l468_2160f67ed6_1
            value_8 = local_t2p_l467_77efe3b9a4_0
            value_9 = _Cell(value_8)
            def value_10(capture0):
                def invoke(argument1):
                    return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d(state, capture0, _Cell(argument1))
                def clone():
                    value_11 = capture0._value if not capture0._state else capture0.get()
                    value_12 = _Cell(value_11)
                    return value_10(value_12)
                return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d), (state, capture0,))
            value_13 = value_10(value_9)
            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        else:
            value_15 = local_t2p_l468_2160f67ed6_1
            value_16 = local_t2p_l467_77efe3b9a4_0
            value_17 = _Cell(value_16)
            def value_18(capture0):
                def invoke(argument1):
                    return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467(state, capture0, _Cell(argument1))
                def clone():
                    value_19 = capture0._value if not capture0._state else capture0.get()
                    value_20 = _Cell(value_19)
                    return value_18(value_20)
                return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467), (state, capture0,))
            value_21 = value_18(value_17)
            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_21, True)
        return None
    except _Return as returned:
        return returned.value
